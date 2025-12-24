
import subprocess

def host_discovery(target):
    print("[*] Performing host discovery...")
    result = subprocess.run(
        ["nmap", "-sn", target],
        capture_output=True,
        text=True
    )
    return "Host is up" in result.stdout
