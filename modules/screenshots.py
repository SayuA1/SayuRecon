import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

def take_screenshots(target, output_folder):
    """
    Takes a screenshot of the target URL and saves it to the output folder.
    Works in WSL with headless Chromium.
    """
    print(f"[+] Taking screenshot for {target} ...")

    # Chromium options
    options = Options()
    options.headless = True
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    # Chromedriver path (WSL’de chromedriver yüklü olmalı)
    driver_path = "/usr/bin/chromedriver"  # Gerekirse kendi path’ini ayarla
    service = Service(driver_path)

    try:
        driver = webdriver.Chrome(service=service, options=options)

        # Hedef siteye git
        if not target.startswith("http"):
            url = f"https://{target}"
        else:
            url = target
        driver.get(url)

        # Screenshot kaydet
        screenshot_file = os.path.join(output_folder, "screenshot.png")
        driver.save_screenshot(screenshot_file)
        print(f"[+] Screenshot saved: {screenshot_file}")

        driver.quit()

    except Exception as e:
        print(f"[!] Screenshot failed for {target}: {e}")
