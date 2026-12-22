import importlib
import os
import unittest

lab = importlib.import_module(os.environ.get("LAB", "starter"))


def policy(action, resource="*", effect="Allow"):
    return {"Version": "2012-10-17",
            "Statement": [{"Effect": effect, "Action": action, "Resource": resource}]}


class PolicyAuditor(unittest.TestCase):
    def test_admin(self):
        self.assertEqual(lab.audit(policy("*")), ["ADMIN"])

    def test_service_wildcard(self):
        self.assertEqual(lab.audit(policy(["s3:*", "ec2:DescribeInstances"])), ["SERVICE_WILDCARD"])

    def test_escalation_any_case(self):
        self.assertEqual(lab.audit(policy("IAM:passRole")), ["ESCALATION"])

    def test_good_policy(self):
        self.assertEqual(lab.audit(policy("s3:GetObject", "arn:aws:s3:::reports/*")), [])

    def test_deny_is_fine(self):
        self.assertEqual(lab.audit(policy("*", effect="Deny")), [])

    def test_single_statement_and_list_resource(self):
        p = {"Statement": {"Effect": "Allow", "Action": "s3:*", "Resource": ["*"]}}
        self.assertEqual(lab.audit(p), ["SERVICE_WILDCARD"])

    def test_admin_written_the_long_way(self):
        self.assertEqual(lab.audit(policy("*:*")), ["ADMIN"])

    def test_not_action(self):
        p = {"Statement": [{"Effect": "Allow", "NotAction": "s3:*", "Resource": "*"}]}
        self.assertEqual(lab.audit(p), ["NOT_ACTION"])

    def test_wildcard_inside_a_name(self):
        self.assertEqual(lab.audit(policy("iam:Pass*")), ["ESCALATION"])

    def test_several_findings_sorted_without_repeats(self):
        p = {"Statement": policy("s3:*")["Statement"] + policy(["iam:PassRole", "ec2:*"])["Statement"]}
        self.assertEqual(lab.audit(p), ["ESCALATION", "SERVICE_WILDCARD"])

    def test_iam_wildcard_is_both(self):
        self.assertEqual(lab.audit(policy("iam:*")), ["ESCALATION", "SERVICE_WILDCARD"])

    def test_not_resource_counts_as_everything(self):
        p = {"Statement": {"Effect": "Allow", "Action": "*", "NotResource": "arn:aws:s3:::secret/*"}}
        self.assertEqual(lab.audit(p), ["ADMIN"])

    def test_every_listed_action_is_found(self):
        for action in ("PassRole", "CreatePolicyVersion", "AttachUserPolicy", "PutUserPolicy", "CreateAccessKey",
                       "AttachRolePolicy", "PutRolePolicy", "UpdateAssumeRolePolicy", "SetDefaultPolicyVersion",
                       "AddUserToGroup", "UpdateLoginProfile", "CreateLoginProfile"):
            self.assertEqual(lab.audit(policy(f"iam:{action}")), ["ESCALATION"], action)


if __name__ == "__main__":
    unittest.main()
