import subprocess
import os

def run_subfinder(target, output):
    print("\n[+] Running Subfinder...")

    out_file = f"{output}/subdomains.txt"

    cmd = ["subfinder", "-d", target, "-silent"]

    with open(out_file, "w") as f:
        subprocess.run(cmd, stdout=f)

    print(f"[+] Subdomains saved to {out_file}")

    with open(out_file, "r") as f:
        return [line.strip() for line in f.readlines()]