from ent_scan.recon import host_discovery
from ent_scan.scanner import run_scan
from ent_scan.vuln_map import map_vulnerabilities
from ent_scan.risk_engine import prioritize
from ent_scan.report import generate

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Pentesting Automation Tool")
    parser.add_argument("target", help="Target IP")
    args = parser.parse_args()

    if not host_discovery(args.target):
        print("[-] Host unreachable")
        return

    scan_file = run_scan(args.target)
    scan_data = open(scan_file).read()
    vulns = map_vulnerabilities(scan_data)
    prioritized = prioritize(vulns)
    generate(args.target, prioritized)
