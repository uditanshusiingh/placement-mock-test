from http.server import BaseHTTPRequestHandler
from urllib.parse import urlsplit,parse_qs
import json
from judge0_service import RunnerError,fetch_submissions

class handler(BaseHTTPRequestHandler):
    def _send(self,status,payload):
        body=json.dumps(payload).encode("utf-8")
        self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Cache-Control","no-store"); self.send_header("Content-Length",str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        try:
            query=parse_qs(urlsplit(self.path).query)
            tokens=query.get("tokens",[""])[0].split(",")
            self._send(200,fetch_submissions(tokens))
        except RunnerError as exc: self._send(400,{"error":str(exc)})
        except Exception: self._send(502,{"error":"Could not retrieve coding results. Please retry."})
