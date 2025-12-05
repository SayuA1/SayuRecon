<div align="center">

<img src="https://i.imgur.com/d2qT0eG.png" width="140" alt="SayuRecon Logo"/>

# 🛰️ **SayuRecon**
### <sub>Modern · Hızlı · Otomasyonlu Recon Framework</sub>

<br>

<img src="https://img.shields.io/badge/Language-Python%203-blue?style=for-the-badge">
<img src="https://img.shields.io/badge/Platform-Linux%20%7C%20WSL-green?style=for-the-badge">
<img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge">
<img src="https://img.shields.io/badge/Version-1.2.1-orange?style=for-the-badge">

<br><br>

<img src="https://img.shields.io/badge/Made_For-Red%20Teamers-critical?style=flat-square">
<img src="https://img.shields.io/badge/Skill-Level-Intermediate%20%7C%20Advanced-blueviolet?style=flat-square">

</div>

---

<div align="center">

### 🔥 **Siber güvenlik için modern bir keşif frameworkü.**  
Tek komutla hedef domain hakkında **alt alan adları, teknolojiler, WAF, reverse IP, screenshot ve rapor** oluşturur.

</div>

---

# 🌈 **Öne Çıkan Özellikler**

<div align="center">

| 🚀 Özellik | Açıklama |
|-----------|----------|
| 🔍 **Subdomain Discovery** | subfinder ile alt alan adı tespiti |
| 📰 **Tech Fingerprinting** | whatweb ile teknoloji analizi |
| 🧱 **WAF Detection** | Basit firewall algılama |
| 🌍 **Reverse IP Lookup** | IP üzerindeki diğer domainler |
| 📸 **Screenshot Capture** | Chromium + Selenium ile ekran görüntüsü |
| 📄 **Automatic Report** | Tüm çıktıları raporda birleştirir |
| 📁 **Automatic Folder Structure** | Her hedef için ayrı klasör |

</div>

---

# 🧩 **Klasör Yapısı**

SayuRecon/
├── sayurecon.py
├── modules/
│ ├── subdomains.py
│ ├── livehosts.py
│ ├── techdetect.py
│ ├── wafcheck.py
│ ├── reverseip.py
│ ├── port_scan.py
│ ├── screenshots.py
│ └── recon_utils.py
├── requirements.txt
└── output/

---

# 1️⃣ Depoyu klonla
git clone https://github.com/SayuA1/SayuRecon
cd SayuRecon

# 2️⃣ Sanal ortam oluştur (opsiyonel ama tavsiye edilir)
python3 -m venv venv
source venv/bin/activate   # Linux / WSL

# 3️⃣ Gerekli paketleri yükle
pip install -r requirements.txt

# 4️⃣ Gerekli araçları yükle (Linux / WSL)
  ✔ subfinder
  sudo apt install subfinder

  ✔ whatweb
  sudo apt install whatweb

  ✔ wafw00f
  pip install wafw00f

  ✔ nmap
  sudo apt install nmap

  ✔ Chromium + ChromeDriver
  sudo apt update
  sudo apt install -y chromium-browser chromium-chromedriver

# 5️⃣ SayuRecon'u çalıştır
python3 sayurecon.py -u example.com -o output