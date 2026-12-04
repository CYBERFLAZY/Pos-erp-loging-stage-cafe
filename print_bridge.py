#!/usr/bin/env python3
"""
The Stage Cafe & Cake Bar - LAN thermal printer bridge
Windows: install Python 3, then run START_PRINT_BRIDGE.bat.
Only the two configured printer IPs are accepted. Uses ESC/POS over TCP port 9100.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import socket
import textwrap

HOST = "127.0.0.1"
HTTP_PORT = 8765
ALLOWED_PRINTERS = {"192.168.1.137", "192.168.1.138"}
PRINTER_PORT = 9100
LINE_WIDTH = 42

def escpos_job(text: str) -> bytes:
    # Most thermal printers support ESC/POS. Keep text printable and use CRLF.
    clean_lines = []
    for raw in str(text).replace("\r", "").split("\n"):
        clean_lines.extend(textwrap.wrap(raw, width=LINE_WIDTH, replace_whitespace=False,
                                         drop_whitespace=True) or [""])
    body = "\n".join(clean_lines).encode("cp437", errors="replace")
    return b"\x1b@" + b"\x1ba\x00" + body + b"\n\n\n" + b"\x1dV\x00"

class Handler(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_GET(self):
        if self.path == "/health":
            payload = {"ok": True, "printers": sorted(ALLOWED_PRINTERS), "port": PRINTER_PORT}
            data = json.dumps(payload).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._cors()
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        self.send_error(404)

    def do_POST(self):
        if self.path != "/print":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 100_000:
                raise ValueError("Invalid request size")
            request = json.loads(self.rfile.read(length).decode("utf-8"))
            ip = str(request.get("ip", ""))
            if ip not in ALLOWED_PRINTERS:
                raise ValueError("Printer IP is not in the allowed printer list")
            text = str(request.get("text", ""))
            if not text.strip():
                raise ValueError("Print content is empty")
            with socket.create_connection((ip, PRINTER_PORT), timeout=4) as printer:
                printer.sendall(escpos_job(text))
            payload = {"ok": True, "ip": ip, "bytes": len(escpos_job(text))}
            data = json.dumps(payload).encode()
            self.send_response(200)
        except Exception as exc:
            data = json.dumps({"ok": False, "error": str(exc)}).encode()
            self.send_response(400)
        self.send_header("Content-Type", "application/json")
        self._cors()
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        print("[PrintBridge]", fmt % args)

if __name__ == "__main__":
    print("The Stage Cafe print bridge")
    print("Kitchen KOT : 192.168.1.137:9100")
    print("Bar BOT/Bill: 192.168.1.138:9100")
    print("Listening only on this computer at http://127.0.0.1:8765")
    print("Keep this window open while using the POS. Press Ctrl+C to stop.")
    ThreadingHTTPServer((HOST, HTTP_PORT), Handler).serve_forever()
