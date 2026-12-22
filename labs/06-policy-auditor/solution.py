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
    "iam:setdefaultpolicyversion",
    "iam:addusertogroup",
    "iam:updateloginprofile",
    "iam:createloginprofile",
}


def as_list(value):
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def audit(policy):
    findings = set()
    for statement in as_list(policy.get("Statement")):
        # NotResource means "everything except these", which is nearly everything
        wide = "NotResource" in statement or "*" in as_list(statement.get("Resource"))
        if statement.get("Effect") != "Allow" or not wide:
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
