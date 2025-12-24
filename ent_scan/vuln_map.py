VULNERABLE_SERVICES = {
    "vsftpd 2.3.4": {
        "risk": "CRITICAL",
        "issue": "Backdoored FTP service",
        "impact": "Remote root access possible"
    },
    "telnet": {
        "risk": "HIGH",
        "issue": "Unencrypted remote access",
        "impact": "Credential interception"
    },
    "UnrealIRCd": {
        "risk": "CRITICAL",
        "issue": "Known backdoored IRC daemon",
        "impact": "Remote code execution"
    },
    "bindshell": {
        "risk": "CRITICAL",
        "issue": "Exposed root shell",
        "impact": "Immediate system compromise"
    }
}

def map_vulnerabilities(scan_data):
    findings = []
    for service, details in VULNERABLE_SERVICES.items():
        if service.lower() in scan_data.lower():
            findings.append({
                "service": service,
                "risk": details["risk"],
                "issue": details["issue"],
                "impact": details["impact"]
            })
    return findings
