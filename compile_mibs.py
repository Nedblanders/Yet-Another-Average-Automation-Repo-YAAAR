"""
This script compiles MIB files into pysnmp modules.
It supports command-line arguments for customization.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
INPUT_DIR = ROOT_DIR / "yaar" / "mibs_source"
OUTPUT_DIR = ROOT_DIR / "yaar" / "mibs"
MIB_NAMES: list[str] = []
GEN_TEXTS = True
DELETE_SOURCE = False
SOURCE_EXTS = {".mib", ".my", ".txt"}
SHOW_PROGRESS = True
PROGRESS_EVERY = 1


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compile MIBs into pysnmp modules.")
    parser.add_argument("--input-dir", default=str(INPUT_DIR))
    parser.add_argument("--output-dir", default=str(OUTPUT_DIR))
    parser.add_argument(
        "--mibs",
        default="",
        help="Comma-separated list of MIB module names to compile.",
    )
    parser.add_argument(
        "--no-texts",
        action="store_true",
        help="Disable DESCRIPTION/REFERENCE text generation.",
    )
    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="Recompile even if modules appear up-to-date.",
    )
    parser.add_argument(
        "--delete-source",
        action="store_true",
        help="Delete source .mib/.my/.txt files after compiling.",
    )
    parser.add_argument(
        "--no-progress",
        action="store_true",
        help="Disable per-MIB progress output.",
    )
    parser.add_argument(
        "--progress-every",
        type=int,
        default=PROGRESS_EVERY,
        help="Emit progress every N MIBs.",
    )
    return parser.parse_args()


def _delete_sources(input_dir: Path, mib_names: list[str] | None) -> None:
    if mib_names:
        for name in mib_names:
            for ext in SOURCE_EXTS:
                candidate = input_dir / f"{name}{ext}"
                if candidate.exists():
                    candidate.unlink()
    else:
        for entry in input_dir.iterdir():
            if entry.is_file() and entry.suffix.lower() in SOURCE_EXTS:
                entry.unlink()


def _discover_mib_names(input_dir: Path) -> list[str]:
    if not input_dir.exists() or not input_dir.is_dir():
        return []
    names: list[str] = []
    for entry in input_dir.iterdir():
        if not entry.is_file():
            continue
        if entry.suffix.lower() not in SOURCE_EXTS:
            continue
        names.append(entry.stem)
    return sorted(set(names))


def main() -> int:
    args = _parse_args()

    sys.path.insert(0, str(ROOT_DIR))
    from yaar.mib_compiler import MibCompileError, compile_mibs

    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    names = MIB_NAMES
    if args.mibs:
        names = [name.strip() for name in args.mibs.split(",") if name.strip()]

    gen_texts = GEN_TEXTS and not args.no_texts
    progress_enabled = SHOW_PROGRESS and not args.no_progress
    progress_every = max(1, args.progress_every)
    sys.stdout.write("MIB compiler starting.\n")
    sys.stdout.write(f"Input dir: {input_dir}\n")
    sys.stdout.write(f"Output dir: {output_dir}\n")
    sys.stdout.write(f"Rebuild: {'yes' if args.rebuild else 'no'}\n")
    sys.stdout.write(f"Generate texts: {'yes' if gen_texts else 'no'}\n")
    sys.stdout.write(
        "Progress: "
        f"{'yes' if progress_enabled else 'no'} (every {progress_every})\n"
    )
    if names:
        sys.stdout.write(f"MIB list: {', '.join(names)}\n")
    else:
        sys.stdout.write("MIB list: (discover from input dir)\n")
    if not input_dir.exists() or not input_dir.is_dir():
        sys.stderr.write(
            "Input directory does not exist or is not a directory.\n"
        )
        return 1
    if not names:
        discovered = _discover_mib_names(input_dir)
        sys.stdout.write(f"Discovered MIBs: {len(discovered)}\n")
        if discovered:
            preview = ", ".join(discovered[:20])
            sys.stdout.write(f"First {min(20, len(discovered))}: {preview}\n")
        else:
            files = [
                entry.name
                for entry in sorted(input_dir.iterdir())
                if entry.is_file()
            ]
            if files:
                preview = ", ".join(files[:20])
                sys.stdout.write(
                    "No .mib/.my/.txt files found. Files in dir: "
                    f"{preview}\n"
                )
            else:
                sys.stdout.write("Input dir has no files.\n")
        names = discovered
    sys.stdout.flush()

    def _progress(event: str, index: int, total: int, mib_name: str, status):
        if event == "start":
            sys.stdout.write(f"[{index}/{total}] Compiling {mib_name}...\n")
        else:
            label = status or "unknown"
            sys.stdout.write(f"[{index}/{total}] {mib_name}: {label}\n")
        sys.stdout.flush()

    progress_callback = _progress if progress_enabled else None

    try:
        processed = compile_mibs(
            input_dir,
            output_dir,
            names or None,
            gen_texts=gen_texts,
            rebuild=args.rebuild,
            progress_callback=progress_callback,
            progress_every=progress_every,
        )
    except MibCompileError as exc:
        sys.stderr.write(f"{exc}\n")
        if exc.processed:
            details = ", ".join(
                f"{name}={status}"
                for name, status in sorted(exc.processed.items())
            )
            sys.stderr.write(f"Statuses: {details}\n")
        return 1

    if args.delete_source or DELETE_SOURCE:
        _delete_sources(input_dir, names or None)

    summary = ", ".join(
        f"{name}={status}" for name, status in sorted(processed.items())
    )
    sys.stdout.write(f"Compilation results: {summary}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
