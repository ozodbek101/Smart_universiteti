"""Lokal veb-server: web/index.html ni brauzerda ochadi (faqat standart kutubxona)."""
import http.server
import os
import socketserver
import threading
import webbrowser

PAPKA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")
BOSHLANG_PORT = 8000


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=PAPKA, **kwargs)

    def log_message(self, fmt, *args):
        pass  # terminal toza tursin


def _port_band_qilish(boshlang):
    """Bo'sh portni topadi (8000 band bo'lsa 8001, 8002, ...)."""
    socketserver.TCPServer.allow_reuse_address = True
    for p in range(boshlang, boshlang + 20):
        try:
            return socketserver.TCPServer(("127.0.0.1", p), Handler), p
        except OSError:
            continue
    raise RuntimeError("Bo'sh port topilmadi")


def run():
    httpd, port = _port_band_qilish(BOSHLANG_PORT)
    url = f"http://127.0.0.1:{port}/"
    print("\n  🎓 Smart Universitet veb-sayti ishga tushdi")
    print(f"  Manzil: {url}")
    print("  Brauzer avtomatik ochiladi. To'xtatish: Ctrl+C\n")
    threading.Timer(0.8, webbrowser.open, args=[url]).start()
    try:
        with httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  Server to'xtatildi. Xayr! 🎓\n")
    finally:
        httpd.server_close()
