import os
import requests
from http.server import BaseHTTPRequestHandler, HTTPServer

# Recupera il TOKEN del bot dalle variabili d'ambiente di Vercel
# Non lo mettiamo qui direttamente per sicurezza!
BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', 'IL_TUO_TOKEN_DI_BACKUP')

def send_telegram_message(chat_id, text):
    """Invia un messaggio di testo tramite l'API di Telegram."""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': chat_id,
        'text': text
    }
    requests.post(url, json=payload)

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        """Gestisce le richieste POST inviate da Telegram (i messaggi)."""
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)

        try:
            import json
            update = json.loads(body)
            message = update.get('message', {})
            chat_id = message.get('chat', {}).get('id')
            text = message.get('text', '')

            if chat_id and text:
                response_text = f"Hai detto: '{text}'. Il mio server 'serverless' ha funzionato!"
                if text.lower() == '/start':
                    response_text = "Ciao! Sono il tuo primo bot. Scrivi qualcosa!"

                send_telegram_message(chat_id, response_text)

        except Exception as e:
            print(f"Errore nella gestione del messaggio: {e}")

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'ok')

    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Il bot e' online e in ascolto.")
