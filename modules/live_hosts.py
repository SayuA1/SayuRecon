import os
import subprocess
from modules.recon_utils import print_status, print_success, print_error

def find_live_hosts(target, output_folder):
    print_status("🌐 Live Hosts kontrolü yapılıyor...")

    input_file = os.path.join(output_folder, "subdomains.txt")
    output_file = os.path.join(output_folder, "live_hosts.txt")

    if not os.path.exists(input_file):
        print_error("❌ Subdomain listesi bulunamadı, Live Hosts yapılamıyor!")
        with open(output_file, "w") as f:
            f.write("No subdomains found.\n")
        return

    with open(output_file, "w") as out:
        try:
            # ping yerine httprobe / httpx tarzı hızlı kontrol
            cmd = ["httpx", "-l", input_file, "-silent"]
            result = subprocess.run(cmd, capture_output=True, text=True)

            live = result.stdout.strip().split("\n") if result.stdout else []

            if live:
                for host in live:
                    out.write(host + "\n")
                print_success(f"🌐 {len(live)} canlı host bulundu → {output_file}")
            else:
                out.write("No live hosts detected.\n")
                print_error("⚠️ Hiç canlı host bulunamadı.")

        except Exception as e:
            print_error(f"❌ Live host error: {e}")
