import subprocess
import os
from modules.recon_utils import print_status, print_error, print_success

def run_nmap(target, output_dir, mode="top"):
    """
    Nmap Port Scan Module
    mode = "top"  -> nmap --top-ports 1000 (hızlı tarama)
    mode = "full" -> nmap -p- (tüm portlar)
    """

    print_status("🔎 Nmap port taraması başlatılıyor...")

    # ---- OUTPUT PATH ----
    port_dir = os.path.join(output_dir, "ports")
    os.makedirs(port_dir, exist_ok=True)

    txt_output = os.path.join(port_dir, "nmap_ports.txt")
    xml_output = os.path.join(port_dir, "nmap_ports.xml")

    # ---- MODE SELECTION ----
    if mode == "top":
        print_status("⚡ Mod: Top 1000 hızlı tarama")
        nmap_cmd = [
            "nmap",
            "--top-ports", "1000",
            "-sV",
            "-T4",
            "-oN", txt_output,
            "-oX", xml_output,
            target
        ]

    elif mode == "full":
        print_status("🛸 Mod: Full Scan (1–65535)")
        nmap_cmd = [
            "nmap",
            "-p-",
            "-sV",
            "-T4",
            "-oN", txt_output,
            "-oX", xml_output,
            target
        ]

    else:
        print_error(f"❌ Geçersiz Nmap modu: {mode}")
        return []

    # ---- EXECUTE ----
    try:
        subprocess.run(nmap_cmd, check=True)
        print_success(f"✅ Nmap port taraması tamamlandı → {txt_output}")

        # ---- PORTLARI OKU ----
        return parse_nmap_results(txt_output)

    except subprocess.CalledProcessError:
        print_error("❌ Nmap çalıştırılırken hata oluştu! Nmap'in kurulu olduğundan emin ol.")
        return []
    except Exception as e:
        print_error(f"⚠️ Beklenmeyen hata: {e}")
        return []


def parse_nmap_results(file_path):
    """
    Nmap TXT çıktısından açık portları parse eder.
    Örnek dönen format:
    [
        "80/tcp   open  http",
        "443/tcp  open  https"
    ]
    """
    open_ports = []

    if not os.path.exists(file_path):
        return open_ports

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if "/tcp" in line or "/udp" in line:
                if "open" in line:
                    clean = " ".join(line.split())
                    open_ports.append(clean)

    return open_ports
