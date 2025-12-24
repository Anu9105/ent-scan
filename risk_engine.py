HIGH_RISK = [
    "vsftpd 2.3.4",
    "telnet",
    "UnrealIRCd",
    "bindshell",
    "ProFTPD"
]

MEDIUM_RISK = [
    "Apache httpd",
    "MySQL",
    "PostgreSQL",
    "Tomcat"
]

def analyze(scan_file):
    findings = []

    with open(scan_file, "r") as f:
        data = f.read()

    for service in HIGH_RISK:
        if service.lower() in data.lower():
            findings.append((service, "HIGH"))

    for service in MEDIUM_RISK:
        if service.lower() in data.lower():
            findings.append((service, "MEDIUM"))

    return findings
