import subprocess

def detect_technologies(target, output):
    print("\n[+] Detecting Technologies (WhatWeb)...")

    out_file = f"{output}/technologies.txt"

    cmd = ["whatweb", target, "--color=never"]

    with open(out_file, "w") as f:
        subprocess.run(cmd, stdout=f)

    print(f"[+] Technologies saved to {out_file}")
