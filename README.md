# AI Call Agent

An installable app + webhook template for an AI agent that answers calls on a **separate AI call number**, speaks a Tamil/English greeting, and records/transcribes the caller's message.

> Important: This app does not create a phone number by itself, and it cannot answer calls made to your personal SIM number. You need a purchased virtual number from a telephony provider.

## What is included
- `index.html` — installable PWA (English UI): number setup status, auto-answer ON/OFF, Tamil/English greeting settings, caller message log, test AI voice.
- `AiCallAgent.apk` — Android APK (debug-signed) of the same app.
- `server/server.py` — webhook server template (Twilio/Exotel style TwiML), no secrets in code.

## Steps to make real calls work
1. Buy a virtual phone number from a telephony provider such as **Twilio** or **Exotel** (India numbers may need KYC/documents).
2. Deploy `server/server.py` on a public HTTPS server (any small cloud/VPS). Set environment variables there — never commit secrets:
   - `AI_LANGUAGE=ta-IN` (or `en-IN`)
   - `AI_GREETING_TA=...` / `AI_GREETING_EN=...`
   - `AUTO_ANSWER=1`
3. In the provider dashboard, set the number's **voice webhook** to `POST https://your-server.example/voice`.
4. Call your new AI number to test: it should answer, speak the greeting, beep, and record your message. Transcription is saved if your provider enables it.
5. Open the app and paste the purchased number into **AI Call Number** so the app shows it as connected. Settings and the message log are saved on your device.

## Run the webhook locally (test only)
```bash
python3 server/server.py
# POST http://localhost:8080/voice
```

## Privacy
Do not put provider API keys, passwords, or tokens in this repository. Use server environment variables / provider secret settings.
