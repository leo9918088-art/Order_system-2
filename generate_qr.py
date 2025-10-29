# generate_qr.py
# Usage: run this script on the same machine where you'll run app.py.
# It will detect the machine's local IP (e.g. 192.168.1.55) and create qr.png
# that points to http://<your-local-ip>:5000. Make sure your phone is on
# the same Wi-Fi network so scanning will open the app's page.
#
# Requires: pip install qrcode[sockets] netifaces pillow
import socket, qrcode, netifaces, os

def get_local_ip():
    # try common interfaces via netifaces
    for iface in netifaces.interfaces():
        addrs = netifaces.ifaddresses(iface)
        if netifaces.AF_INET in addrs:
            for a in addrs[netifaces.AF_INET]:
                ip = a.get('addr')
                if ip and not ip.startswith('127.') and not ip.startswith('169.254'):
                    return ip
    # fallback
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

if __name__ == '__main__':
    ip = get_local_ip()
    url = f'http://{ip}:5000/'
    print('Generating QR for:', url)
    img = qrcode.make(url)
    out = 'qr.png'
    img.save(out)
    print('Saved', out)