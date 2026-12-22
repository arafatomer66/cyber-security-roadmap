DETECTIONS = {
    "password_spray": """
        -- TODO
    """,
    "mfa_fatigue": """
        -- TODO
    """,
    "office_child": """
        -- TODO
    """,
    "rare_upload": """
        -- TODO
    """,
    "internal_scan": """
        -- TODO
    """,
}

# "incident" or "close"
VERDICTS = {
    "A01": "", "A02": "", "A03": "", "A04": "", "A05": "",
    "A06": "", "A07": "", "A08": "", "A09": "", "A10": "",
}

# Three alert IDs that belong to one attack, first event first
CHAIN = []


if __name__ == "__main__":
    import siem
    db = siem.load()
    for name, query in DETECTIONS.items():
        try:
            print(f"{name:15}", [row[0] for row in db.execute(query)])
        except Exception as error:
            print(f"{name:15} doesn't run yet: {error}")
