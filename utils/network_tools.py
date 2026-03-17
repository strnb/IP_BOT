import socket
import requests
import uuid

def get_network_info():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        s.connect(('8.8.8.8', 1))
        local_ip = s.getsockname()[0]
    except Exception:
        local_ip = 'Не определен'
    finally:
        s.close()

    try:
        external_ip = requests.get('https://api.ipify.org', timeout= 5).text
    except Exception:
        external_ip = "Не определен"

    mac_raw = hex(uuid.getnode()).replace('0x', '').upper()
    mac = ':'.join(mac_raw[i:i+2] for  i in range(0, 11, 2))

    return local_ip, external_ip, mac