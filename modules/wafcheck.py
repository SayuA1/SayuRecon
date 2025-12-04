import subprocess

def check_waf(target, output):
    print("\n[+] Checking WAF...")

    out_file = f"{output}/waf.txt"

    cmd = ["wafw00f", target]

    with open(out_file, "w") as f:
        subprocess.run(cmd, stdout=f)

    print(f"[+] WAF info saved to {out_file}")
