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
    """AWS allows one value or a list. Make it always a list."""
    # TODO
    raise NotImplementedError


def audit(policy):
    """Return a sorted list of finding codes."""
    # TODO
    raise NotImplementedError
