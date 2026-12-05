# Local verification checks

Run `python3 lab/check-cash.py` with Python 3. The script reads the repository’s [synthetic records](../data/README.md) only. It checks the valid case, the wrong date basis, the overextended period, the missing transfer leg and the offsetting duplicate, with no network calls or changes to input files. A passing test is not an approval or a real-world reconciliation.
