import requests
import socket
import json
import time
from datetime import datetime

# --------------------------
#  RED EAGLE BANNER
# --------------------------
def banner():
    print("\033[1;31m")
    print(r"""
          ██████╗ ███████╗██╗    ██╗███╗   ██╗████████╗
          ██╔══██╗██╔════╝██║    ██║████╗  ██║╚══██╔══╝
          ██████╔╝█████╗  ██║ █╗ ██║██╔██╗ ██║   ██║   
          ██╔══██╗██╔══╝  ██║███╗██║██║╚██╗██║   ██║   
          ██████╔╝███████╗╚███╔███╔╝██║ ╚████║   ██║   
          ╚═════╝ ╚══════╝ ╚══╝╚══╝ ╚═╝  ╚═══╝   ╚═╝                                                  
                   🦅  O W I N T   P A Y D R O I D  3
                       (OWINT FOR TOFNNNE)
    """)
    print("\033[0m")
    print("\033[1;37mInternational OSINT Engine • Red Eagle Framework\033[0m")
    print("\033[1;30m-----------------------------------------------------------\033[0m")


# --------------------------
#  OSINT FUNCTIONS
# --------------------------

def get_ip(domain):
    try:
        return socket.gethostbyname(domain)
    except:
        return "Unknown"


# WHOIS عبر API (يعمل بدون أي مكتبة)
def get_whois_api(domain):
    try:
        r = requests.get(
            f"https://api.api-ninjas.com/v1/whois?domain={domain}",
            headers={"X-Api-Key": "DEMO"}
        )
        return r.text if r.status_code == 200 else "WHOIS API Error"
    except:
        return "WHOIS Failed"


def get_headers(url):
    try:
        r = requests.get(url)
        return r.headers
    except:
        return "Failed"


def get_geo(ip):
    try:
        r = requests.get(f"http://ip-api.com/json/{ip}")
        return r.json()
    except:
        return {"status": "fail"}


# --------------------------
#  SEND REPORT
# --------------------------
def send_report(token, chat_id, text):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {"chat_id": chat_id, "text": text}
    try:
        requests.post(url, data=data)
    except:
        pass


# --------------------------
#  MAIN OSINT ENGINE
# --------------------------
def run_osint(token, chat_id, target):
    print("\n\033[1;31m[⚡] Running International OSINT Scan...\033[0m")
    time.sleep(1)

    if not target.startswith("http"):
        url = "http://" + target
    else:
        url = target

    domain = target.replace("http://", "").replace("https://", "").split("/")[0]

    ip = get_ip(domain)
    whois_data = get_whois_api(domain)
    headers = get_headers(url)
    geo = get_geo(ip)

    # --------------------------
    # REPORT BUILD
    # --------------------------
    report = f"""
🦅 **OWINT PAYDROID3 – International OSINT Report**
-------------------------------------------------------

🔗 **Target:** {url}
🌍 **Domain:** {domain}
📌 **IP Address:** {ip}

-------------------------------------------------------
📡 **WHOIS INFORMATION**
{whois_data}

-------------------------------------------------------
🛰 **GEO-IP Information**
• Country: {geo.get('country', 'Unknown')}
• City: {geo.get('city', 'Unknown')}
• ISP: {geo.get('isp', 'Unknown')}
• Region: {geo.get('regionName', 'Unknown')}
• Timezone: {geo.get('timezone', 'Unknown')}

-------------------------------------------------------
📦 **Response Headers**
{json.dumps(dict(headers), indent=3)}

-------------------------------------------------------
🕒 **Report Generated:** {datetime.now()}
🦅 **Red Eagle – PAYDROID3 Engine**
"""

    # SEND
    send_report(token, chat_id, report)

    print("\n\033[1;32m[✔] Report Sent Successfully to Telegram!\033[0m")


# --------------------------
#  START
# --------------------------
banner()

print("\n\033[1;33m[!] Enter your Telegram Bot details:\033[0m")
bot_token = input("\033[1;37mBOT TOKEN: \033[0m")
chat_id = input("\033[1;37mCHAT ID: \033[0m")

target = input("\n\033[1;37mEnter target domain/URL: \033[0m")

run_osint(bot_token, chat_id, target)