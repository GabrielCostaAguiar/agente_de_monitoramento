"""
Servidor HTTP para o index.html com API para listar e servir planilhas.
Execute: python src/server.py
Acesse:  http://localhost:8080
"""
import http.server
import json
import os
import urllib.parse
import webbrowser

PORT = 8080
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SRC_DIR, "..", "data", "relatorios")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=SRC_DIR, **kwargs)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)

        # API: lista planilhas disponíveis
        if parsed.path == "/api/planilhas":
            self._json_response(self._listar_planilhas())
            return

        # API: serve conteúdo de uma planilha como JSON
        if parsed.path == "/api/planilha":
            params = urllib.parse.parse_qs(parsed.query)
            nome = params.get("nome", [None])[0]
            self._servir_planilha(nome)
            return

        super().do_GET()

    def _listar_planilhas(self) -> list:
        if not os.path.isdir(DATA_DIR):
            return []
        return sorted(
            f for f in os.listdir(DATA_DIR)
            if f.endswith((".xlsx", ".xls"))
        )

    def _servir_planilha(self, nome: str):
        if not nome:
            self._json_response({"erro": "Parâmetro 'nome' obrigatório"}, 400)
            return
        caminho = os.path.realpath(os.path.join(DATA_DIR, nome))
        if not caminho.startswith(os.path.realpath(DATA_DIR)):
            self._json_response({"erro": "Acesso negado"}, 403)
            return
        if not os.path.isfile(caminho):
            self._json_response({"erro": "Arquivo não encontrado"}, 404)
            return
        try:
            import openpyxl
            wb = openpyxl.load_workbook(caminho, data_only=True)
            ws = wb.active
            rows = list(ws.iter_rows(values_only=True))
            if not rows:
                self._json_response([])
                return
            headers = [str(h) if h is not None else "" for h in rows[0]]
            data = []
            for row in rows[1:]:
                record = {}
                for h, v in zip(headers, row):
                    if isinstance(v, __import__("datetime").datetime):
                        v = v.isoformat()
                    record[h] = v
                data.append(record)
            self._json_response(data)
        except Exception as e:
            self._json_response({"erro": str(e)}, 500)

    def _json_response(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False, default=str).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    with http.server.HTTPServer(("localhost", PORT), Handler) as httpd:
        url = f"http://localhost:{PORT}/index.html"
        print(f"Servidor rodando em {url}")
        print("Planilhas disponíveis em:", os.path.abspath(DATA_DIR))
        print("Pressione Ctrl+C para parar.")
        webbrowser.open(url)
        httpd.serve_forever()
