from __future__ import annotations

from pathlib import Path
import tempfile
from typing import Iterable


class MibCompileError(RuntimeError):
    """Raised when MIB compilation fails."""

    def __init__(self, message: str, processed: dict[str, str] | None = None):
        super().__init__(message)
        self.processed = processed or {}


_MIB_SOURCE_EXTS = {".mib", ".my", ".txt"}


def _discover_mib_names(input_dir: Path) -> list[str]:
    names: list[str] = []
    for entry in input_dir.iterdir():
        if not entry.is_file():
            continue
        if entry.suffix.lower() not in _MIB_SOURCE_EXTS:
            continue
        names.append(entry.stem)
    return sorted(set(names))


def _normalize_mib_names(
    mib_names: Iterable[str] | None, input_dir: Path
) -> list[str]:
    if mib_names is None:
        return _discover_mib_names(input_dir)
    names: list[str] = []
    for name in mib_names:
        if not name:
            continue
        normalized = Path(str(name)).stem
        if normalized:
            names.append(normalized)
    return sorted(set(names))


def _remove_existing_outputs(output_dir: Path, mib_names: Iterable[str]) -> None:
    cache_dir = output_dir / "__pycache__"
    for name in mib_names:
        target = output_dir / f"{name}.py"
        if target.exists():
            target.unlink()
        if cache_dir.exists():
            for cache_file in cache_dir.glob(f"{name}*.pyc"):
                cache_file.unlink()


def compile_mibs(
    input_dir: Path | str,
    output_dir: Path | str,
    mib_names: Iterable[str] | None = None,
    *,
    gen_texts: bool = True,
    rebuild: bool = False,
    progress_callback=None,
    progress_every: int = 1,
) -> dict[str, str]:
    """Compile MIB sources into pysnmp-compatible Python modules.

    Args:
        input_dir: Directory containing source MIB files.
        output_dir: Destination for compiled MIB Python files.
        mib_names: Optional list of MIB module names to compile.
        gen_texts: Whether to include DESCRIPTION/REFERENCE text blocks.
        rebuild: Force recompilation even if modules appear up-to-date.
        progress_callback: Optional callback for per-MIB progress updates.
        progress_every: Emit progress every N MIBs when a callback is set.

    Returns:
        Mapping of MIB name to compilation status.

    Raises:
        MibCompileError: If pysmi is unavailable or compilation fails.
    """
    try:
        from pysmi.compiler import MibCompiler
        from pysmi.codegen import PySnmpCodeGen
        from pysmi.parser import SmiV1CompatParser
        from pysmi.reader import get_readers_from_urls
        from pysmi.searcher import PyFileSearcher, PyPackageSearcher, StubSearcher
        from pysmi.writer import PyFileWriter
        from pysmi import error as pysmi_error
    except ImportError as exc:
        raise MibCompileError("pysmi is not installed.") from exc

    input_path = Path(input_dir)
    output_path = Path(output_dir)
    mib_list = _normalize_mib_names(mib_names, input_path)
    if not mib_list:
        raise MibCompileError(f"No MIB modules found in {input_path}.")

    output_path.mkdir(parents=True, exist_ok=True)
    _remove_existing_outputs(output_path, mib_list)

    with tempfile.TemporaryDirectory(prefix="pysmi-cache-") as cache_dir:
        compiler = MibCompiler(
            SmiV1CompatParser(tempdir=cache_dir),
            PySnmpCodeGen(),
            PyFileWriter(str(output_path)).set_options(
                pyCompile=True,
                pyOptimizationLevel=0,
            ),
        )

        source_uri = input_path.resolve().as_uri()
        compiler.add_sources(
            *get_readers_from_urls(source_uri, **dict(fuzzyMatching=True))
        )

        searchers = [PyFileSearcher(str(output_path))]
        for package in PySnmpCodeGen.defaultMibPackages:
            searchers.append(PyPackageSearcher(package))
        searchers.append(StubSearcher(*PySnmpCodeGen.baseMibs))
        compiler.add_searchers(*searchers)

        compile_options = dict(
            noDeps=False,
            rebuild=rebuild,
            dryRun=False,
            genTexts=gen_texts,
            writeMibs=True,
            ignoreErrors=False,
        )
        try:
            if progress_callback:
                processed = {}
                total = len(mib_list)
                progress_every = max(1, progress_every)
                for index, mib_name in enumerate(mib_list, start=1):
                    emit = (
                        index == total or (index - 1) % progress_every == 0
                    )
                    if emit:
                        progress_callback("start", index, total, mib_name, None)
                    result = compiler.compile(mib_name, **compile_options)
                    processed.update(result)
                    status = result.get(mib_name)
                    if emit:
                        progress_callback("done", index, total, mib_name, status)
            else:
                processed = compiler.compile(*mib_list, **compile_options)
        except pysmi_error.PySmiError as exc:
            raise MibCompileError(str(exc)) from exc

    failures = {
        name: status
        for name, status in processed.items()
        if status in {"failed", "missing", "unprocessed"}
    }
    if failures:
        details = ", ".join(
            f"{name}={status}" for name, status in sorted(failures.items())
        )
        raise MibCompileError(
            f"MIB compilation failed: {details}",
            processed=processed,
        )

    return processed


def compile_mibs_subprocess(
    input_dir: Path | str,
    output_dir: Path | str,
    mib_names: Iterable[str] | None = None,
    *,
    timeout_seconds: int = 60,
    gen_texts: bool = True,
    rebuild: bool = False,
) -> tuple[bool, str]:
    """Compile MIBs in a separate process for isolation.

    Args:
        input_dir: Directory containing source MIB files.
        output_dir: Destination for compiled MIB Python files.
        mib_names: Optional list of MIB module names to compile.
        timeout_seconds: Max runtime for the compiler subprocess.
        gen_texts: Whether to include DESCRIPTION/REFERENCE text blocks.
        rebuild: Force recompilation even if modules appear up-to-date.

    Returns:
        Tuple of (success, output_message).
    """
    import os
    import subprocess
    import sys

    script_path = Path(__file__).resolve().parents[1] / "compile_mibs.py"
    if not script_path.exists():
        return False, f"Compiler script not found: {script_path}"

    args = [
        sys.executable,
        str(script_path),
        "--input-dir",
        str(input_dir),
        "--output-dir",
        str(output_dir),
    ]
    if mib_names:
        normalized = [str(name) for name in mib_names]
        args += ["--mibs", ",".join(sorted(set(normalized)))]
    if not gen_texts:
        args.append("--no-texts")
    if rebuild:
        args.append("--rebuild")

    env = os.environ.copy()
    env["PYTHONNOUSERSITE"] = "1"

    try:
        result = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            env=env,
        )
    except subprocess.TimeoutExpired:
        return False, "MIB compilation timed out."

    if result.returncode != 0:
        output = (result.stderr or result.stdout or "").strip()
        return False, output or "MIB compilation failed."

    output = (result.stdout or "").strip()
    return True, output or "MIB compilation completed."
