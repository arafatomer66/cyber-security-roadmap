DETECTIONS = {
    "password_spray": """
        SELECT DISTINCT a.ip
        FROM signins a JOIN signins b
          ON b.ip = a.ip AND b.ts BETWEEN a.ts AND a.ts + 3600
        WHERE a.result = 'failure' AND b.result = 'failure'
        GROUP BY a.rowid
        HAVING COUNT(DISTINCT b.user) >= 5
    """,
    "mfa_fatigue": """
        SELECT DISTINCT ok.user
        FROM signins ok JOIN signins no
          ON no.user = ok.user AND no.ts BETWEEN ok.ts - 600 AND ok.ts
        WHERE ok.result = 'success' AND no.result = 'mfa_denied'
        GROUP BY ok.rowid
        HAVING COUNT(*) >= 5
    """,
    "office_child": """
        SELECT DISTINCT host FROM process
        WHERE lower(parent) IN ('winword.exe', 'excel.exe')
          AND lower(image) IN ('powershell.exe', 'cmd.exe', 'wscript.exe')
    """,
    "rare_upload": """
        SELECT DISTINCT host FROM proxy
        WHERE domain IN (SELECT domain FROM proxy GROUP BY domain HAVING COUNT(DISTINCT host) = 1)
        GROUP BY host, domain
        HAVING SUM(bytes_out) > 100000000
    """,
    "internal_scan": """
        SELECT DISTINCT a.src
        FROM firewall a JOIN firewall b
          ON b.src = a.src AND b.dport = a.dport AND b.ts BETWEEN a.ts AND a.ts + 300
        GROUP BY a.rowid
        HAVING COUNT(DISTINCT b.dst) >= 20
    """,
}

VERDICTS = {
    "A01": "incident",  # six people tried, and then imran's password worked from the same address
    "A02": "close",     # the scanner, right machine, right time
    "A03": "incident",  # a support laptop has no reason to try port 445 on 25 machines
    "A04": "close",     # Nadia is in Singapore, one clean sign in, no failures
    "A05": "incident",  # seven denials, then a success from an address that isn't the office
    "A06": "close",     # same command at the same time every weekday, and nothing after it
    "A07": "incident",  # hidden, encoded PowerShell from Word
    "A08": "close",     # the nightly backup, to the usual place, the usual size
    "A09": "incident",  # 640 MB to a domain nobody else has ever used
    "A10": "close",     # the monitoring agent, every 6 hours
}

CHAIN = ["A07", "A03", "A09"]


if __name__ == "__main__":
    import siem
    db = siem.load()
    for name, query in DETECTIONS.items():
        print(f"{name:15}", [row[0] for row in db.execute(query)])
