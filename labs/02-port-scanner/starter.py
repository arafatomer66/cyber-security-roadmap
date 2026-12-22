import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor


def check_allowed(host):
    """Only this computer. Leave this in."""
    if not ipaddress.ip_address(host).is_loopback:
        raise ValueError("This lab only scans your own machine (127.0.0.1)")


def is_open(host, port, timeout=0.5):
    # TODO: socket.create_connection raises OSError when it can't connect
    raise NotImplementedError


def scan(host, ports):
    check_allowed(host)
    # TODO: use ThreadPoolExecutor to call is_open for many ports at once
    raise NotImplementedError


if __name__ == "__main__":
    print("Open:", scan("127.0.0.1", range(1, 10001)))
