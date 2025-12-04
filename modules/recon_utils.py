import os
from datetime import datetime

# ==========================
# 🌌 SAYURECON BANNER (Your version)
# ==========================
def banner():
    print("""
                                                                                                           
  ___   _____  _     _  _   _  ___    ___    ___    _____  _   _ 
 (  _ \(  _  )( )   ( )( ) ( )|  _ \ (  _ \ (  _ \ (  _  )( ) ( )
 | (_(_) (_) | \ \_/ / | | | || (_) )| (_(_)| ( (_)| ( ) ||  \| |
  \__ \(  _  )   \ /   | | | ||    / |  _)_ | |  _ | | | ||     |
 ( )_) | | | |   | |   | (_) || |\ \ | (_( )| (_( )| (_) || | \ |
  \(___)_) (_)   (_)   (_____)(_) (_)(____/ (____/ (_____)(() (_)
  (_)                                                     (_)    
                                                                 

                        SayuRecon v1.2
    """)

# ==========================
# 🔧 LOGGING UTILITIES
# ==========================

def timestamp():
    return datetime.now().strftime("%H:%M:%S")

def print_status(msg):
    print(f"[{timestamp()}] [*] {msg}")

def print_success(msg):
    print(f"[{timestamp()}] [+] {msg}")

def print_error(msg):
    print(f"[{timestamp()}] [!] {msg}")
