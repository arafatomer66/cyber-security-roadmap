import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor


def check_allowed(host):
    """Only this computer. Leave this in."""
    if not ipaddress.ip_address(host).is_loopback:
        raise ValueError("This lab only scans your own machine (127.0.0.1)")


def is_open(host, port, timeout=0.5):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def scan(host, ports):
    check_allowed(host)
    ports = list(ports)
    with ThreadPoolExecutor(max_workers=50) as pool:
        results = pool.map(lambda p: is_open(host, p), ports)
        return sorted(p for p, is_up in zip(ports, results) if is_up)


if __name__ == "__main__":
    print("Open:", scan("127.0.0.1", range(1, 10001)))
