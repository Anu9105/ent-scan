def generate(target, findings):
    filename = f"reports/pentest_{target}.txt"

    with open(filename, "w") as f:
        f.write("PENETRATION TEST REPORT\n")
        f.write("="*50 + "\n")
        f.write(f"Target: {target}\n\n")

        if not findings:
            f.write("No exploitable services detected.\n")
        else:
            for v in findings:
                f.write(f"[{v['risk']}] {v['service']}\n")
                f.write(f"Issue: {v['issue']}\n")
                f.write(f"Impact: {v['impact']}\n")
                f.write("-"*40 + "\n")

    print(f"[+] Pentest report saved: {filename}")
