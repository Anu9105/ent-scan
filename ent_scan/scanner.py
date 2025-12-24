import subprocess
import sys
from datetime import datetime
from ent_scan.logger import setup_logger

logger = setup_logger()
def run_scan(target):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"scans/scan_{target}_{timestamp}.txt"

    command = [
        "nmap",
        "-sC",
        "-sV",
        "-T4",
        target
    ]

    with open(output_file, "w") as f:
        subprocess.run(command, stdout=f)

    print(f"[+] starting port service and enumeration")
    print(f"[+] enumeration completed")
    return output_file

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 scanner.py <target_ip>")
        sys.exit(1)

    run_scan(sys.argv[1])
