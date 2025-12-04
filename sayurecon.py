import argparse
import os
import requests
from bs4 import BeautifulSoup

# MODULE IMPORTS
from modules.recon_utils import banner, print_status, print_error, print_success
from modules.live_hosts import find_live_hosts
from modules.subdomains import run_subfinder
from modules.techdetect import detect_technologies
from modules.wafcheck import check_waf
from modules.screenshots import take_screenshots
from modules.port_scan import run_nmap


# ============================================================
# 🔍 REVERSE IP LOOKUP (ViewDNS Scraper)
# ============================================================
def reverse_ip_lookup(target, output_folder):
    print_status(f"🌍 Reverse IP lookup başlatılıyor: {target}")

    url = f"https://viewdns.info/reverseip/?host={target}&t=1"
    output_file = os.path.join(output_folder, "reverse_ip.txt")

    try:
        response = requests.get(url, timeout=15)
        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table', border="1")

        domains = []
        if table:
            rows = table.find_all('tr')[1:]
            domains = [row.find_all('td')[0].text.strip() for row in rows]

        with open(output_file, "w") as f:
            if domains:
                for d in domains:
                    f.write(f"{d}\n")
                print_success(f"🌍 Reverse IP sonuçları kaydedildi → {output_file}")
                print_status(f"🔢 Toplam domain: {len(domains)}")
            else:
                f.write("No results found or scraping blocked.\n")
                print_error("⚠️ Sonuç bulunamadı veya ViewDNS scraping engelledi.")

    except Exception as e:
        with open(output_file, "w") as f:
            f.write(f"Error during Reverse IP lookup: {e}\n")
        print_error(f"❌ Reverse IP error: {e}")


# ============================================================
# 📄 REPORT GENERATOR (TXT + HTML)
# ============================================================
def generate_report(target, output_folder):
    txt_file = os.path.join(output_folder, "report.txt")
    html_file = os.path.join(output_folder, "report.html")

    print_status("📄 Rapor oluşturuluyor (TXT + HTML)...")

    # TXT RAPOR
    with open(txt_file, "w", encoding="utf-8") as f_txt:
        f_txt.write("=================================\n")
        f_txt.write(f"        SayuRecon v1.2\n")
        f_txt.write(f"          Target: {target}\n")
        f_txt.write("=================================\n\n")

        # Subdomains
        f_txt.write("[ Subdomains ]\n")
        sub_file = os.path.join(output_folder, "subdomains.txt")
        f_txt.write(open(sub_file).read() if os.path.exists(sub_file) else "None\n")
        f_txt.write("\n")

        # Live Hosts
        f_txt.write("[ Live Hosts ]\n")
        live_file = os.path.join(output_folder, "live_hosts.txt")
        f_txt.write(open(live_file).read() if os.path.exists(live_file) else "None\n")
        f_txt.write("\n")

        # Technologies
        f_txt.write("[ Technologies ]\n")
        tech_file = os.path.join(output_folder, "technologies.txt")
        f_txt.write(open(tech_file).read() if os.path.exists(tech_file) else "None\n")
        f_txt.write("\n")

        # WAF
        f_txt.write("[ WAF ]\n")
        waf_file = os.path.join(output_folder, "waf.txt")
        f_txt.write(open(waf_file).read() if os.path.exists(waf_file) else "None\n")
        f_txt.write("\n")

        # Reverse IP
        f_txt.write("[ Reverse IP ]\n")
        reverse_file = os.path.join(output_folder, "reverse_ip.txt")
        f_txt.write(open(reverse_file).read() if os.path.exists(reverse_file) else "None\n")
        f_txt.write("\n")

        # Port Scan
        f_txt.write("[ Port Scan ]\n")
        port_file = os.path.join(output_folder, "ports", "nmap_ports.txt")
        f_txt.write(open(port_file).read() if os.path.exists(port_file) else "None\n")
        f_txt.write("\n")

        # Screenshot
        f_txt.write("[ Screenshot ]\n")
        screenshot_file = os.path.join(output_folder, "screenshot.png")
        f_txt.write("saved: screenshot.png\n" if os.path.exists(screenshot_file) else "None\n")

    # HTML RAPOR
    with open(html_file, "w", encoding="utf-8") as f_html:
        f_html.write(f"<html><head><title>SayuRecon Report - {target}</title></head><body>")
        f_html.write(f"<h1>SayuRecon v1.2 - Target: {target}</h1>")

        # Subdomains
        f_html.write("<h2>Subdomains</h2><ul>")
        if os.path.exists(sub_file):
            for line in open(sub_file):
                f_html.write(f"<li>{line.strip()}</li>")
        else:
            f_html.write("<li>None</li>")
        f_html.write("</ul>")

        # Live Hosts
        f_html.write("<h2>Live Hosts</h2><ul>")
        if os.path.exists(live_file):
            for line in open(live_file):
                f_html.write(f"<li>{line.strip()}</li>")
        else:
            f_html.write("<li>None</li>")
        f_html.write("</ul>")

        # Technologies
        f_html.write("<h2>Technologies</h2><pre>")
        f_html.write(open(tech_file).read() if os.path.exists(tech_file) else "None")
        f_html.write("</pre>")

        # WAF
        f_html.write("<h2>WAF</h2><pre>")
        f_html.write(open(waf_file).read() if os.path.exists(waf_file) else "None")
        f_html.write("</pre>")

        # Reverse IP
        f_html.write("<h2>Reverse IP</h2><pre>")
        f_html.write(open(reverse_file).read() if os.path.exists(reverse_file) else "None")
        f_html.write("</pre>")

        # Port Scan
        f_html.write("<h2>Port Scan</h2><pre>")
        f_html.write(open(port_file).read() if os.path.exists(port_file) else "None")
        f_html.write("</pre>")

        # Screenshot
        f_html.write("<h2>Screenshot</h2>")
        if os.path.exists(screenshot_file):
            f_html.write(f'<img src="screenshot.png" alt="Screenshot" width="600">')
        else:
            f_html.write("None")

        f_html.write("</body></html>")

    print_success(f"📄 TXT rapor → {txt_file}")
    print_success(f"📄 HTML rapor → {html_file}")

# ============================================================
# 🎯 MAIN
# ============================================================
def main():
    banner()

    parser = argparse.ArgumentParser(description="SayuRecon - Modern Recon Framework")
    parser.add_argument("-u", "--url", required=True, help="Target domain")
    parser.add_argument("-o", "--output", default="output", help="Output folder")
    args = parser.parse_args()

    target = args.url
    output_folder = os.path.join(args.output, target)
    os.makedirs(output_folder, exist_ok=True)

    print_status(f"🎯 Hedef: {target}")
    print_status(f"📁 Çıktılar: {output_folder}")

   # 1) SUBDOMAINS
    run_subfinder(target, output_folder)

    # 2) LIVE HOSTS
    find_live_hosts(target, output_folder)

    # 3) REVERSE IP
    reverse_ip_lookup(target, output_folder)

    # 4) TECHNOLOGIES
    detect_technologies(target, output_folder)

    # 5) WAF CHECK
    check_waf(target, output_folder)

    # 6) PORT SCAN
    run_nmap(target, output_folder, mode="top")

    # 7) SCREENSHOT
    take_screenshots(target, output_folder)

    # 8) REPORT
    generate_report(target, output_folder)


    print("\n=========================================")
    print("   ✔ Recon Successfully Finished!        ")
    print("=========================================\n")


if __name__ == "__main__":
    main()
