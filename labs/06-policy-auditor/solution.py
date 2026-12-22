from fnmatch import fnmatchcase

ESCALATION_ACTIONS = {
    "iam:passrole",
    "iam:createpolicyversion",
    "iam:attachuserpolicy",
    "iam:putuserpolicy",
    "iam:createaccesskey",
    "iam:attachrolepolicy",
    "iam:putrolepolicy",
    "iam:updateassumerolepolicy",
}


def as_list(value):
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def audit(policy):
    findings = set()
    for statement in as_list(policy.get("Statement")):
        if statement.get("Effect") != "Allow" or "*" not in as_list(statement.get("Resource")):
            continue
        if "NotAction" in statement:
            findings.add("NOT_ACTION")
        for action in (a.lower() for a in as_list(statement.get("Action"))):
            if action in ("*", "*:*"):
                findings.add("ADMIN")
                continue
            if action.endswith(":*"):
                findings.add("SERVICE_WILDCARD")
            if any(fnmatchcase(risky, action) for risky in ESCALATION_ACTIONS):
                findings.add("ESCALATION")
    return sorted(findings)
