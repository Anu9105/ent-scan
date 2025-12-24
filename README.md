KEY FEATURES
-> Automated host reconaissance
-> Risk classification 
-> modular architecture
-> SOC-style logging
-> CLean CLI interface


ARCHITECTURE OVERVIEW

User → CLI (cli.py)
        ↓
     Recon Engine (recon.py)
        ↓
     Scan Engine (scanner.py)
        ↓
     Vulnerability Mapping (vuln_map.py)
        ↓
     Risk Engine (risk_engine.py)
        ↓
     Reports + Logs

INSTALLATION 

python3 -m venv venv
source venv/bin/activate
pip install .

