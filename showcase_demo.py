#!/usr/bin/env python3
"""
ZENCEFIL EFENDI - SHOWCASE DEMO (Automated)
Mock data ile tüm C2 Dashboard özelliklerini otomatik olarak gösteren demo scripti.
"""

import socketio
import time
import sys
import base64
import struct
import zlib

# --- MOCK DATA ---

MOCK_AGENTS = [
    {"ip": "192.168.1.105", "id": "192_168_1_105"},
    {"ip": "10.0.0.42", "id": "10_0_0_42"},
    {"ip": "172.16.5.88", "id": "172_16_5_88"},
]

MOCK_WHOAMI = {
    "192.168.1.105": "DESKTOP-FINANCE\\administrator",
    "10.0.0.42": "root",
    "172.16.5.88": "ceo-user",
}

MOCK_DIR = {
    "192.168.1.105": """ Directory of C:\\Users\\administrator\\Desktop

02/12/2026  07:00 AM    <DIR>          .
02/12/2026  07:00 AM    <DIR>          ..
01/15/2026  09:22 AM         2,048,576  financial_report_Q4.xlsx
01/28/2026  03:14 PM           512,000  employee_salaries.pdf
02/01/2026  11:45 AM         1,024,000  merger_confidential.docx
02/10/2026  08:30 AM            45,056  passwords_backup.txt
               4 File(s)      3,629,632 bytes""",

    "10.0.0.42": """total 156
drwxr-xr-x  8 root root  4096 Feb 12 07:00 .
drwxr-xr-x 24 root root  4096 Jan 20 14:22 ..
-rw-r--r--  1 root root 65536 Feb 11 23:00 database_dump.sql
drwxr-xr-x  2 root root  4096 Feb 10 15:30 ssl_certs/
-rw-------  1 root root  1024 Jan 30 08:45 .ssh/authorized_keys
-rwxr-xr-x  1 root root  8192 Feb 12 04:00 cron_backup.sh""",

    "172.16.5.88": """total 48
drwx------  12 ceo-user  staff   384 Feb 12 07:00 .
drwxr-xr-x   5 root      admin   160 Jan 10 09:00 ..
-rw-r--r--   1 ceo-user  staff  2048 Feb 11 18:30 board_meeting_notes.pdf
-rw-r--r--   1 ceo-user  staff  4096 Feb 10 14:22 strategy_2026.pptx
-rw-------   1 ceo-user  staff   512 Feb 08 16:45 crypto_wallet.key""",
}

MOCK_SYSINFO = """[SYSINFO] OS: Windows 10 Pro 22H2 (Build 19045.3803)
[SYSINFO] Hostname: DESKTOP-FINANCE
[SYSINFO] User: administrator (ADMIN)
[SYSINFO] CPU: Intel Core i7-12700 @ 4.90GHz
[SYSINFO] RAM: 16384 MB (Free: 8192 MB)
[SYSINFO] Network: 192.168.1.105 / FF:AA:22:BB:CC:DD
[SYSINFO] Domain: CORP.FINANCE.LOCAL
[SYSINFO] Antivirus: Windows Defender (DISABLED)"""

MOCK_NETSTAT = """Active Connections:
  Proto  Local Address       Foreign Address     State
  TCP    0.0.0.0:445         0.0.0.0:0           LISTENING
  TCP    0.0.0.0:3389        0.0.0.0:0           LISTENING
  TCP    192.168.1.105:49712  52.178.17.3:443    ESTABLISHED  (outlook)
  TCP    192.168.1.105:50001  10.0.0.42:5432     ESTABLISHED  (postgresql)
  TCP    192.168.1.105:4444   172.16.5.1:8080    ESTABLISHED  (c2-tunnel)"""


def generate_mock_screenshot():
    """Generate a mock screenshot PNG as base64."""
    width, height = 320, 200
    raw_data = b''
    for y in range(height):
        raw_data += b'\x00'
        for x in range(width):
            r = int(20 + (x / width) * 60)
            g = int(30 + (y / height) * 50) 
            b = int(60 + (x / width) * 100 + (y / height) * 40)
            raw_data += bytes([min(r, 255), min(g, 255), min(b, 255)])

    def chunk(chunk_type, data):
        c = chunk_type + data
        crc = struct.pack('>I', zlib.crc32(c) & 0xffffffff)
        return struct.pack('>I', len(data)) + c + crc

    sig = b'\x89PNG\r\n\x1a\n'
    ihdr = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    compressed = zlib.compress(raw_data)
    png = sig + chunk(b'IHDR', ihdr) + chunk(b'IDAT', compressed) + chunk(b'IEND', b'')
    return base64.b64encode(png).decode()


def run():
    print("=" * 50)
    print("  ZENCEFIL EFENDI - AUTOMATED SHOWCASE")
    print("=" * 50)
    
    sio = socketio.Client()
    
    try:
        sio.connect('http://localhost:5000')
        print("[✓] Dashboard'a bağlandı")
    except Exception as e:
        print(f"[✗] Hata: {e}")
        sys.exit(1)
    
    time.sleep(1)
    
    # PHASE 1: Connect 3 agents
    print("\n▶ PHASE 1: Agent bağlantıları...")
    for agent in MOCK_AGENTS:
        sio.emit('mock_agent_connect', agent)
        print(f"  [+] {agent['ip']} bağlandı")
        time.sleep(1.5)
    
    time.sleep(2)
    print("  ✓ 3 node sidebar'da görünüyor")
    
    # PHASE 2: Run commands on first target
    print("\n▶ PHASE 2: Komutlar çalıştırılıyor...")
    t1 = MOCK_AGENTS[0]["ip"]
    
    sio.emit('mock_agent_output', {'ip': t1, 'data': f"$ whoami\n{MOCK_WHOAMI[t1]}"})
    print(f"  [CMD] whoami -> {t1}")
    time.sleep(2)
    
    sio.emit('mock_agent_output', {'ip': t1, 'data': f"$ dir Desktop\n{MOCK_DIR[t1]}"})
    print(f"  [CMD] dir -> {t1}")
    time.sleep(2)
    
    sio.emit('mock_agent_output', {'ip': t1, 'data': MOCK_SYSINFO})
    print(f"  [CMD] sysinfo -> {t1}")
    time.sleep(2)
    
    sio.emit('mock_agent_output', {'ip': t1, 'data': MOCK_NETSTAT})
    print(f"  [CMD] netstat -> {t1}")
    time.sleep(2)
    
    # PHASE 3: Commands on other agents
    print("\n▶ PHASE 3: Çoklu agent çıktıları...")
    for agent in MOCK_AGENTS[1:]:
        ip = agent["ip"]
        sio.emit('mock_agent_output', {'ip': ip, 'data': f"$ whoami\n{MOCK_WHOAMI[ip]}"})
        time.sleep(1)
        sio.emit('mock_agent_output', {'ip': ip, 'data': f"$ ls -la\n{MOCK_DIR[ip]}"})
        time.sleep(1.5)
        print(f"  [CMD] whoami + ls -> {ip}")
    
    time.sleep(2)
    
    # PHASE 4: Ghost Protocol Screenshot
    print("\n▶ PHASE 4: Ghost Protocol - SPY (Screenshot)...")
    mock_img = generate_mock_screenshot()
    sio.emit('mock_screenshot', {'ip': t1, 'data': mock_img})
    print(f"  [GHOST] Screenshot intercepted from {t1}")
    time.sleep(3)
    
    print("\n" + "=" * 50)
    print("  ✅ SHOWCASE TAMAMLANDI!")
    print("  Dashboard tüm verileri gösteriyor.")
    print("  http://localhost:5000")
    print("=" * 50)
    
    # Keep alive briefly for screenshots
    time.sleep(60)
    sio.disconnect()


if __name__ == '__main__':
    run()
