import http.server
import socketserver
import yaml
import random

PORT = 9510
CONFIG_PATH = "/config.yaml"
COUNTERS = {}

class MetricsHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/metrics':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            try:
                with open(CONFIG_PATH, 'r') as f:
                    config = yaml.safe_load(f)
                output = ""
                for m in config.get('metrics', []):
                    name = m.get('name')
                    type_ = m.get('type')
                    help_ = m.get('help', '')

                    if type_ == 'counter':
                        if name not in COUNTERS:
                            COUNTERS[name] = m.get('initial_value', 0)
                        COUNTERS[name] += m.get('increment', 1)
                        val = COUNTERS[name]
                    else:
                        if 'random_min' in m and 'random_max' in m:
                            val = random.randint(m['random_min'], m['random_max'])
                        else:
                            val = m.get('initial_value', 0)

                    output += f"# HELP {name} {help_}\n"
                    output += f"# TYPE {name} {type_}\n"
                    output += f"{name} {val}\n"
                self.wfile.write(output.encode())
            except Exception as e:
                self.wfile.write(f"Error: {e}".encode())
        else:
            self.send_response(404)
            self.end_headers()

with socketserver.TCPServer(("", PORT), MetricsHandler) as httpd:
    print(f"Serving at port {PORT}")
    httpd.serve_forever()
