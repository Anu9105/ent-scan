
#!/bin/bash

if [ -z "$1" ]; then
  echo "Usage: ./run.sh <target_ip>"
  exit 1
fi

python3 scanner.py $1 > /dev/null
SCAN_FILE=$(ls -t scans | head -n 1)
python3 - << EOF
from risk_engine import analyze
from report import generate

target="$1"
scan_file="scans/$SCAN_FILE"
findings=analyze(scan_file)
generate(target, findings)
EOF
