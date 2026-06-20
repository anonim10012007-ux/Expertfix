from http.server import BaseHTTPRequestHandler
import json
import os
from anthropic import Anthropic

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


class handler(BaseHTTPRequestHandler):

    def do_OPTIONS(self):
        self.send_response(200)
        self._cors()
        self.end_headers()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)

        try:
            data = json.loads(body)
            messages = data.get("messages", [])

            api_key = os.environ.get("ANTHROPIC_API_KEY", "")
            if not api_key:
                self._ok({"reply": "⚙️ AI not configured yet. Please contact us via WhatsApp!"})
                return

            client = Anthropic(api_key=api_key)
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=350,
                system=SYSTEM_PROMPT,
                messages=messages,
            )
            self._ok({"reply": response.content[0].text})

        except Exception as e:
            err = str(e)
            if "credit" in err.lower():
                self._ok({"reply": "AI is temporarily unavailable. Please use WhatsApp or the contact form — we reply within 24h! 💬"})
            else:
                self._ok({"reply": "Having a small issue. Message us on WhatsApp — we respond fast! 💬"})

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

    def log_message(self, format, *args):
        pass
