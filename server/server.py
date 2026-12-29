#!/usr/bin/env python3
"""AI Call Agent webhook template (Twilio/Exotel style). No secrets in code.
Set environment variables on your server, never commit them:
  AI_GREETING_TA, AI_GREETING_EN, AI_LANGUAGE (ta-IN or en-IN), AUTO_ANSWER (1/0), PORT
Point your purchased virtual number's voice webhook to POST /voice
"""
import os, json, html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

GREETING_TA = os.environ.get("AI_GREETING_TA", "வணக்கம்! நான் உங்கள் AI உதவியாளர். தயவுசெய்து உங்கள் பெயரையும் செய்தியையும் சொல்லுங்கள்.")
GREETING_EN = os.environ.get("AI_GREETING_EN", "Hello! I am your AI assistant. Please say your name and your message.")
LANG = os.environ.get("AI_LANGUAGE", "ta-IN")
AUTO = os.environ.get("AUTO_ANSWER", "1") == "1"
LOG = os.environ.get("CALL_LOG", "call-log.jsonl")

def twiml(body): return f'<?xml version="1.0" encoding="UTF-8"?><Response>{body}</Response>'

class H(BaseHTTPRequestHandler):
    def send_xml(self, x):
        b=x.encode(); self.send_response(200); self.send_header("Content-Type","text/xml"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"AI Call Agent webhook is running. POST /voice")
    def do_POST(self):
        data=parse_qs(self.rfile.read(int(self.headers.get("Content-Length",0))).decode())
        get=lambda k:(data.get(k) or [""])[0]
        if self.path.startswith("/voice"):
            if not AUTO:
                return self.send_xml(twiml('<Say language="en-IN">The AI call agent is currently off. Please call later.</Say><Hangup/>'))
            g = GREETING_TA if LANG.startswith("ta") else GREETING_EN
            # Answer, speak greeting, record caller (provider transcribes if enabled)
            return self.send_xml(twiml(f'<Say language="{LANG}">{html.escape(g)}</Say>'
                '<Record maxLength="120" playBeep="true" transcribe="true" transcribeCallback="/transcription" action="/recorded"/>'))
        if self.path.startswith("/recorded"):
            rec={"from":get("From"),"to":get("To"),"recording":get("RecordingUrl"),"duration":get("RecordingDuration")}
            open(LOG,"a").write(json.dumps(rec,ensure_ascii=False)+"\n")
            return self.send_xml(twiml('<Say language="en-IN">Thank you. Your message has been saved.</Say><Hangup/>'))
        if self.path.startswith("/transcription"):
            rec={"from":get("From"),"transcript":get("TranscriptionText"),"recording":get("RecordingUrl")}
            open(LOG,"a").write(json.dumps(rec,ensure_ascii=False)+"\n")
            self.send_response(200); self.end_headers(); return
        self.send_response(404); self.end_headers()

if __name__=="__main__":
    port=int(os.environ.get("PORT","8080")); print(f"Listening on {port}"); HTTPServer(("0.0.0.0",port),H).serve_forever()
