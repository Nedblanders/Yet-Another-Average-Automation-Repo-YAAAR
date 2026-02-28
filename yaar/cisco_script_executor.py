import asyncio
import getpass
import logging
from pathlib import Path
import sys
import time

import paramiko

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

logger = logging.getLogger(__name__)


def _build_prompt_endings() -> dict[bytes, str]:
    """
    Generates a mapping of CLI prompts to exec levels. Used to identify the current privilege level and line endings for prompt detection.
    In the futture, this could be used to validate the correct level is entered prior to sending commands.
    """
    config_suffixes: tuple[str, ...] = (
        "-ip-access-list",
        "-ipv6-access-list",
        "-mac-access-list",
        "-control-plane",
        "-policy-map",
        "-class-map",
        "-route-map",
        "-prefix-list",
        "-etherchannel",
        "-port-channel",
        "-mcast-routing",
        "-router-ospfv3",
        "-router-ospf",
        "-router-eigrp",
        "-router-isis",
        "-router-bgp",
        "-router-rip",
        "-router-pim",
        "-router-ldp",
        "-router-msdp",
        "-router-vrf",
        "-router-af",
        "-router",
        "-if-range",
        "-if-ipv6",
        "-if-l2trans",
        "-subif",
        "-if",
        "-line-vty",
        "-line-con",
        "-line-aux",
        "-line",
        "-vtp",
        "-telephony",
        "-spanning-tree",
        "-template",
        "-monitor",
        "-voice",
        "-vlan",
        "-mst",
        "-aaa",
        "-snmp-server",
        "-logging",
        "-keychain",
        "-crypto",
        "-l2vpn",
        "-evpn",
        "-dot1x",
        "-ip",
        "-ipv6",
        "",
    )

    endings: dict[bytes, str] = {}
    for suffix in sorted(config_suffixes, key=len, reverse=True):
        if suffix:
            level = f"{suffix.lstrip('-').replace('-', '_').upper()}_CONFIG"
        else:
            level = "GLOBAL_CONFIG"
        endings[f"(config{suffix})#".encode()] = level

    endings[b">"] = "USER_EXEC"
    endings[b"#"] = "PRIV_EXEC"
    return endings

PROMPT_ENDINGS: dict[bytes, str] = _build_prompt_endings()

def get_prompt_output(shell: paramiko.Channel, timeout: int = 5 ) -> tuple[bytes, str | None]:
    """Read from shell until we see a prompt or timeout.
    
    Args:
        shell: The Paramiko shell object.
        timeout: Time to wait for the prompt. (To give the device time to respond)
    
    Returns:
        The output read from the shell as bytes."""

    end = time.time() + timeout
    data: bytes = b""
    prompt_level: str|None = None

    while time.time() < end:
        while shell.recv_ready():
            data += shell.recv(65535)

        #Detect if the line end is the prompt i.e router# - based on Netmiko
        if data.strip().endswith(tuple(PROMPT_ENDINGS.keys())):
            for ending, level in PROMPT_ENDINGS.items():
                if data.strip().endswith(ending):
                    prompt_level = level

            break
        time.sleep(.1)

    return data, prompt_level

def send_cmd(shell: paramiko.Channel, command: str, print_output: bool = False, timeout: int = 5) -> str | None:
    """Send a command to the shell and optionally wait for the prompt.
    
    Args:
        shell: The Paramiko shell object.
        cmd: The command string to send.
        print_output: If True, read and return the output until the prompt.
        timeout: Time to wait for the prompt after sending the command.
    """
    
    shell.send((command + "\n").encode())
    out, priv_level = get_prompt_output(shell, timeout=timeout)

    out = out.decode(errors="ignore").replace('\r\n', '\n').strip()

    if print_output:
        logger.info(out)
    return out

def get_hostname(prompt_output: str) -> str:
    """
    Get the device hostname from the prompt.
    
    Args:
        prompt_output: The output from the prompt as a string.
    
    Returns:
        The hostname as a string.
    """
    logger.info("Extracting hostname from prompt...")
    for line in prompt_output.splitlines():
        line = line.strip()
        for ending in PROMPT_ENDINGS.keys():
            if line.endswith(ending.decode()):
                
                hostname: str = line[:-len(ending)].strip()
                logger.info("Hostname detected: %s", hostname)
                
                return hostname
    return ""

def execute_session(ip_address: str, commands: list, username: str, password: str) -> None:
    """
    Creates a Paramiko SSH session to a device and executes commands.
    
    Args:
        ip_address: The IP address of the device.
        commands: List of commands to execute.
        username: SSH username.
        password: SSH password.
    
    Returns:
        None
    """
    client  = paramiko.SSHClient()
    client.load_system_host_keys()
    client.set_missing_host_key_policy(paramiko.RejectPolicy())
    shell = None

    try:
        logger.info("Connecting to %s@%s...", username, ip_address)
        client.connect(ip_address, 
                       username=username, 
                       password=password, 
                       look_for_keys=False, 
                       allow_agent=False,
                       )

        shell = client.invoke_shell()
        time.sleep(0.5)

        # Clear banner / get Hostname
        output, _ = get_prompt_output(shell, timeout=3)
        output = output.decode(errors="ignore").rstrip()
        
        hostname = get_hostname(output) or ip_address
        logger.info("Connected to %s (%s)", hostname, ip_address)

        command_log = f"\n--- SCRIPT EXECUTED ON {hostname} ({ip_address}) ---"

        send_cmd(shell, "terminal length 0")

        for command in commands:
            output = send_cmd(shell, command, timeout=1)
            if output and command != password:
                command_log += f"\n{hostname}: {output}"
            elif output:
                command_log += f"*********"

        logger.info(command_log)
    except TimeoutError:
        logger.warning("Connection to %s timed out.", ip_address)
    finally:
        if shell:
            shell.close()
        client.close()

async def run_sessions(ip_addresses: list, commands: list, username: str, password: str, max_concurrent: int) -> None:
    """Run sessions concurrently while respecting the maximum concurrency limit."""
    semaphore = asyncio.Semaphore(max_concurrent)

    async def worker(ip):
        async with semaphore:
            await asyncio.to_thread(execute_session, 
                                    ip,
                                    commands,
                                    username,
                                    password,
                                    )

    await asyncio.gather(*(worker(ip) for ip in ip_addresses))

def summarise_config(commands) -> None:
    """Function to print the commands to be executed, masking sensitive info."""
    
    next_is_secret = False
    count = 1

    logger.info("Script will execute the following %s commands:", len(commands))
    summarised = ""
    for command in commands:
        if command == "en" or command == "enable":
            next_is_secret = True
            summarised += f"{count}: {command}\n"
        elif next_is_secret:
            summarised += f"{count}: *********\n"
            next_is_secret = False
        else:
            summarised += f"{count}: {command}\n"

        count += 1
    logger.info("%s", summarised)

def get_max_concurrent_sessions() -> int:
    """Prompt user for maximum concurrent sessions."""
    while True:
        try:
            max_sessions = int(input("Enter maximum concurrent sessions (default 2): ") or "2")
            if max_sessions < 1:
                logger.warning("Please enter a positive integer.")
                continue
            return max_sessions
        except ValueError:
            logger.warning("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    from yaar.app_config import configure_logging, load_config

    config = load_config()
    configure_logging(config)

    ip_addresses = ["192.168.181.10",
                    "192.168.181.20",
                    "192.168.181.30",
                    "192.168.181.40",]
    
    username = input("Enter SSH username: ").strip()
    password = getpass.getpass("Enter SSH password: ")
    enable_password = getpass.getpass("Enter enable password: ")
    # max_concurrent_sessions = get_max_concurrent_sessions()
    max_concurrent_sessions = 4

    if enable_password and password:

        commands = [
            "enable",
            enable_password,
            "configure terminal",
            "interface vlan 10",
            "description Configured by Cisco Script Executor",
            "exit",
            "exit",
            "wr",
            ]
        
        summarise_config(commands)

        asyncio.run(run_sessions(ip_addresses,
                                commands, 
                                username, 
                                password, 
                                max_concurrent_sessions,
                                ))
    else:
        logger.error("SSH password and Enable passwords are required.")
