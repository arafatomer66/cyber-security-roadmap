# Code for example 6

The [write up](../06-attack-fix-detect.md) explains it. Python 3.8 or newer, nothing to install, and it only listens on your own computer.

```bash
cd examples/capstone
python3 attack.py vulnerable && python3 detect.py access.log
python3 attack.py fixed && python3 detect.py access.log
python3 detect.py sample.log
python3 test_capstone.py
```

| File | What it is |
|---|---|
| `app.py` | The API, with the vulnerable and the fixed lookup next to each other |
| `attack.py` | Starts the API, asks for twelve invoices as Sadia, saves the server's log |
| `detect.py` | Reads the access log and raises alerts |
| `sample.log` | Made up traffic: the same attack mixed with two normal customers |
| `test_capstone.py` | Proves the attack, the fix and the detection |
