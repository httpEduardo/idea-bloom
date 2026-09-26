import json
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from .engine import build_chain, generate

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "corpus.json"
WEB_DIR = BASE_DIR / "web"


def load_corpus():
    if not DATA_PATH.exists():
        return []
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def save_corpus(sentences):
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(sentences, indent=2), encoding="utf-8")


def seed_corpus():
    sentences = [
        "Design a customer insight dashboard with daily rituals.",
        "Build a concierge assistant that bridges email and tasks.",
        "Create a calm onboarding journey for new teams.",
        "Map hidden churn signals into a weekly narrative.",
        "Prototype a voice notebook that tags moments automatically.",
    ]
    save_corpus(sentences)
    return sentences


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def log_message(self, format, *args):
        return

    def _send_json(self, payload, status=HTTPStatus.OK):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        if not length:
            return {}
        body = self.rfile.read(length)
        return json.loads(body.decode("utf-8"))

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/generate":
            payload = self._read_json()
            seed = payload.get("seed", "")
            length = int(payload.get("length", 30))
            corpus = load_corpus()
            chain = build_chain(corpus)
            text = generate(chain, seed, length=length)
            self._send_json({"text": text})
            return
        if parsed.path == "/api/seed":
            sentences = seed_corpus()
            self._send_json({"count": len(sentences)})
            return
        self._send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)

    def do_GET(self):
        if self.path.startswith("/api/"):
            self._send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
            return
        super().do_GET()


def run(host="127.0.0.1", port=5173):
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"Markov Text Generator running at http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Run Markov Text Generator")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5173)
    args = parser.parse_args()

    run(host=args.host, port=args.port)
