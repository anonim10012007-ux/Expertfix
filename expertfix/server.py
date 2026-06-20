"""
ExpertFixServices AI Chat Server
Запуск: python server.py  (или двойной клик start.bat)
Сайт: http://localhost:8000
"""

import json
import os
from pathlib import Path
from http.server import HTTPServer, SimpleHTTPRequestHandler
from anthropic import Anthropic

# --- загрузка .env без сторонних библиотек ---
env_path = Path(__file__).parent / ".env"
if env_path.exists():
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")

SYSTEM_PROMPT = """You are the AI assistant for ExpertFixServices — Ireland's leading ICF (Insulated Concrete Form) home construction company.

Key facts:
- 15+ years experience, 120+ homes built, 98% client satisfaction
- All 32 counties of Ireland covered (Republic + Northern Ireland)
- ICF saves up to 40% on heating vs traditional block (6x better insulation)
- Builds are 30% faster than traditional construction
- Homes achieve A1-A2 BER ratings → qualify for maximum SEAI grants
- Phone: +353 87 491 9556 | Email: info@expertfixservices.ie
- WhatsApp: https://wa.me/353874919556

Pricing:
- STARTER: from €1,650/sq.m — self-builds up to 150 sq.m, 5-yr warranty
- FULL BUILD: €2,200/sq.m — turnkey 150-250 sq.m, 10-yr warranty (most popular)
- PREMIUM: €2,900/sq.m — bespoke 250+ sq.m, smart home, dedicated manager

Process: Free Consultation → Design & Planning → ICF Build → Handover & Warranty

Rules:
- Keep replies concise (2-4 sentences)
- For detailed quotes always direct to WhatsApp or contact form
- Reply in the same language as the user (EN or RU)
- Be warm and professional
"""


class ChatHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def do_OPTIONS(self):
        self.send_response(200)
        self._cors()
        self.end_headers()

    def do_POST(self):
        if self.path != "/api/chat":
            self.send_response(404)
            self.end_headers()
            return

        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)

        try:
            data = json.loads(body)
            messages = data.get("messages", [])

            if not ANTHROPIC_API_KEY or ANTHROPIC_API_KEY == "вставь_сюда_свой_ключ":
                raise ValueError("no_key")

            client = Anthropic(api_key=ANTHROPIC_API_KEY)
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=350,
                system=SYSTEM_PROMPT,
                messages=messages,
            )

            reply = response.content[0].text
            self._ok({"reply": reply})

        except ValueError as e:
            if "no_key" in str(e):
                self._ok({"reply": "⚙️ API key not configured. Open the .env file and paste your Claude API key."})
            else:
                self._ok({"reply": "Something went wrong. Message us on WhatsApp for a quick reply!"})
        except Exception as e:
            err = str(e)
            print(f"Error: {type(e).__name__}: {err}")
            if "credit balance is too low" in err or "credit" in err.lower():
                self._ok({"reply": "⚠️ AI assistant is temporarily unavailable (billing). For now, please use WhatsApp or the contact form below — we respond within 24h! 💬"})
            elif "401" in err or "authentication" in err.lower():
                self._ok({"reply": "⚙️ API key issue. Please contact us via WhatsApp."})
            else:
                self._ok({"reply": "I'm having a technical issue right now. Message us on WhatsApp — we respond fast! 💬"})

    def _ok(self, payload):
        self.send_response(200)
        self._cors()
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")


if __name__ == "__main__":
    os.chdir(Path(__file__).parent)

    print("\n" + "="*50)
    print("  ExpertFixServices AI Chat Server")
    print("="*50)

    if not ANTHROPIC_API_KEY or ANTHROPIC_API_KEY == "вставь_сюда_свой_ключ":
        print("\n  ⚠️  API ключ не задан!")
        print("  1. Открой файл .env")
        print("  2. Замени 'вставь_сюда_свой_ключ' на свой ключ")
        print("  3. Ключ получить: https://console.anthropic.com → API Keys")
        print("  4. Перезапусти server.py\n")
    else:
        key_preview = ANTHROPIC_API_KEY[:12] + "..." + ANTHROPIC_API_KEY[-4:]
        print(f"\n  ✅ API ключ: {key_preview}")

    port = 8000
    server = HTTPServer(("localhost", port), ChatHandler)
    print(f"  🚀 Сайт: http://localhost:{port}")
    print("  Ctrl+C — остановить\n")
    server.serve_forever()
