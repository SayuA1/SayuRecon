#!/bin/bash

echo "🚀 SayuRecon Kurulumu Başlatılıyor..."
sleep 1

sudo apt update -y

sudo apt install -y subfinder httpx wafw00f whatweb jq golang nmap python3-pip

echo "🖼️ Aquatone kuruluyor..."
go install github.com/michenriksen/aquatone@latest
sudo cp ~/go/bin/aquatone /usr/local/bin/

echo "🐍 Python bağımlılıkları yükleniyor..."
pip install -r requirements.txt

echo ""
echo "======================================"
echo "🎉 SayuRecon başarıyla kuruldu!"
echo "✨ Çalıştırmak için:"
echo "python3 sayurecon.py -u hedef.com"
echo "======================================"
