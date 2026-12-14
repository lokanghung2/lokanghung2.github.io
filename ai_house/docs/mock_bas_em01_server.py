#!/usr/bin/env python3
"""
模擬住宅 BAS TAG API Server（專供測試 DEV_BAS_B2F_EM01）。
監聽 0.0.0.0:18080，提供：
  - GET /tag/get_tag_values
  - GET /tag/health
"""

from __future__ import annotations

import json
import random
import socket
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "0.0.0.0"
PORT = 18080

_energy_kwh = 1234.50


def _detect_lan_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"


def _build_tags_payload() -> dict:
    global _energy_kwh
    voltage = round(220.0 + random.uniform(-2.5, 2.5), 2)
    current = round(18.0 + random.uniform(-1.5, 1.5), 2)
    pf = round(0.97 + random.uniform(-0.02, 0.02), 3)
    power = round((voltage * current * pf) / 1000.0, 2)
    _energy_kwh = round(_energy_kwh + (power * 15.0 / 3600.0), 3)

    return {
        "count": 5,
        "tags": [
            {"name": "bas.b2f.em01.voltage", "value": voltage},
            {"name": "bas.b2f.em01.current", "value": current},
            {"name": "bas.b2f.em01.power", "value": power},
            {"name": "bas.b2f.em01.pf", "value": pf},
            {"name": "bas.b2f.em01.energy", "value": _energy_kwh},
        ],
    }


class MockTagHandler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        now = datetime.now().strftime("%H:%M:%S")
        path = self.path.split("?", 1)[0]

        if path == "/tag/get_tag_values":
            payload = _build_tags_payload()
            print(
                f"[{now}] {self.client_address[0]} -> GET {path} | "
                + ", ".join(f"{t['name'].split('.')[-1]}={t['value']}" for t in payload["tags"]),
                flush=True,
            )
            self._send_json(200, payload)
            return

        if path == "/tag/health":
            print(f"[{now}] {self.client_address[0]} -> GET {path}", flush=True)
            self._send_json(200, {"ok": True, "runtime": "mock-bas-em01", "tagsCached": 5})
            return

        print(f"[{now}] {self.client_address[0]} -> GET {path} (404)", flush=True)
        self._send_json(404, {"ok": False, "error": f"Unknown path: {path}"})

    def log_message(self, format: str, *args) -> None:
        # 停用預設 stderr access log，改由上方自訂中文輸出
        return


def main() -> None:
    lan_ip = _detect_lan_ip()
    server = ThreadingHTTPServer((HOST, PORT), MockTagHandler)
    print("=== Mock BAS TAG API Server (DEV_BAS_B2F_EM01) ===")
    print(f"監聽位址 : http://{HOST}:{PORT}")
    print(f"本機測試 : http://127.0.0.1:{PORT}/tag/get_tag_values")
    print(f"區網測試 : http://{lan_ip}:{PORT}/tag/get_tag_values")
    print("等待 Hub 輪詢中（按 Ctrl+C 停止）...\n", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止。")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
