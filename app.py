from http.server import HTTPServer, BaseHTTPRequestHandler
import os
import random

ZWIERZETA = [
    ("🦊 Lis", "Ma słuch tak dobry, że słyszy mysz pod metrową warstwą śniegu."),
    ("🐙 Ośmiornica", "Ma trzy serca i niebieską krew."),
    ("🦥 Leniwiec", "Potrafi wstrzymać oddech pod wodą dłużej niż delfin."),
    ("🐧 Pingwin", "Oświadcza się ukochanej, wręczając jej najładniejszy kamyk."),
    ("🦒 Żyrafa", "Jej język ma prawie pół metra i jest ciemnoniebieski."),
]

class MojSerwer(BaseHTTPRequestHandler):
    def do_GET(self):
        nazwa, ciekawostka = random.choice(ZWIERZETA)
        strona = f"""
        <html>
        <body style="font-family: sans-serif; text-align: center; padding-top: 80px;">
            <h1>{nazwa}</h1>
            <p style="font-size: 20px;">{ciekawostka}</p>
            <p style="color: gray; margin-top: 40px;">Odśwież stronę (F5), żeby wylosować inne zwierzę!</p>
        </body>
        </html>
        """
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(strona.encode("utf-8"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), MojSerwer).serve_forever()