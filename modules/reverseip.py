import requests
from bs4 import BeautifulSoup

def get_ip(domain):
    """Domain -> IP adresi"""
    try:
        r = requests.get(f"https://ipinfo.io/{domain}/json", timeout=5)
        data = r.json()
        return data.get("ip", None)
    except:
        return None


def reverse_ip_lookup(domain, output_folder):
    output_file = f"{output_folder}/reverse_ip.txt"

    ip = get_ip(domain)
    if not ip:
        with open(output_file, "w") as f:
            f.write("IP alınamadı.\n")
        return

    results = []

    # --- 1. ViewDNS Reverse IP ---
    try:
        html = requests.get(f"https://viewdns.info/reverseip/?host={ip}&t=1", timeout=8).text
        soup = BeautifulSoup(html, "html.parser")
        table = soup.find("table", {"border": "1"})
        if table:
            rows = table.find_all("tr")[1:]
            for row in rows:
                col = row.find_all("td")
                if len(col) > 0:
                    results.append(col[0].text.strip())
    except:
        pass

    # --- 2. Hackertarget API ---
    if not results:
        try: