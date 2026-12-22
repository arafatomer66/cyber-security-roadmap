# Contributing

Fixes, clearer explanations and better labs are welcome.

- Plain words, short sentences. Explain a term the first time
- Every attack comes with its fix and, where it makes sense, its detection
- Labs run offline, on the learner's own machine, with tests
- No real targets, stolen data, live malware or exam dumps
- For exam codes, prices and versions, link the official page in the pull request

Run `python3 labs/run_tests.py` and `python3 labs/check_tests.py`. If you change a lab, add the wrong answer you're worried about to `check_tests.py`.

The website is built from these Markdown files: `pip install -r site/requirements.txt`, then `python3 site/build.py`, and commit `docs/`.
