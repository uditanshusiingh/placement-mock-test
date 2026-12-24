from http.server import BaseHTTPRequestHandler
import json
from judge0_service import RunnerError, check_rate_limit, create_submissions

class handler(BaseHTTPRequestHandler):
    def _send(self,status,payload):
        body=json.dumps(payload).encode("utf-8")
        self.send_response(status); self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Cache-Control","no-store"); self.send_header("Content-Length",str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_POST(self):
        try:
            host=(self.headers.get("x-forwarded-host") or self.headers.get("host") or "").split(":")[0].lower()
            origin=self.headers.get("origin")
            if origin:
                from urllib.parse import urlsplit
                if urlsplit(origin).hostname != host:
                    self._send(403,{"error":"Origin not allowed."}); return
            length=int(self.headers.get("content-length","0"))
            if length<=0 or length>128_000:
                self._send(413,{"error":"Request too large."}); return
            payload=json.loads(self.rfile.read(length))
            if not isinstance(payload,dict):
                self._send(400,{"error":"Request body must be a JSON object."}); return
            ip=self.headers.get("x-forwarded-for","").split(",")[0].strip() or self.client_address[0]
            check_rate_limit(ip)
            self._send(200,create_submissions(payload))
        except (json.JSONDecodeError,UnicodeDecodeError):
            self._send(400,{"error":"Invalid JSON request."})
        except RunnerError as exc:
            message=str(exc); self._send(429 if "Run limit" in message else 502,{"error":message})
        except Exception:
            self._send(500,{"error":"The coding service could not process this request. Please retry."})
