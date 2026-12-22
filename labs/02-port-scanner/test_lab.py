import importlib
import os
import socket
import time
import unittest
from unittest import mock

lab = importlib.import_module(os.environ.get("LAB", "starter"))


class PortScanner(unittest.TestCase):
    def setUp(self):
        self.server = socket.socket()
        self.server.bind(("127.0.0.1", 0))
        self.server.listen(5)
        self.open_port = self.server.getsockname()[1]
        # Bound but not listening, so connections are refused
        self.quiet = socket.socket()
        self.quiet.bind(("127.0.0.1", 0))
        self.closed_port = self.quiet.getsockname()[1]

    def tearDown(self):
        self.server.close()
        self.quiet.close()

    def test_open(self):
        self.assertTrue(lab.is_open("127.0.0.1", self.open_port))

    def test_closed(self):
        self.assertFalse(lab.is_open("127.0.0.1", self.closed_port))

    def test_scan(self):
        found = lab.scan("127.0.0.1", [self.closed_port, self.open_port])
        self.assertEqual(found, [self.open_port])

    def test_scan_is_sorted(self):
        with socket.socket() as other:
            other.bind(("127.0.0.1", 0))
            other.listen(5)
            ports = sorted([other.getsockname()[1], self.open_port])
            self.assertEqual(lab.scan("127.0.0.1", ports[::-1]), ports)

    def test_refuses_other_machines(self):
        with self.assertRaises(ValueError):
            lab.scan("192.0.2.1", [80])

    def test_scan_runs_in_parallel(self):
        def slow(host, port, timeout=0.5):
            time.sleep(0.1)
            return False
        start = time.perf_counter()
        with mock.patch.object(lab, "is_open", slow):
            lab.scan("127.0.0.1", range(1, 31))
        self.assertLess(time.perf_counter() - start, 1.5, "30 slow ports, one after another, take 3 seconds")


if __name__ == "__main__":
    unittest.main()
