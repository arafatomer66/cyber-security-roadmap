# 16. Cloud security

> **Track:** cloud · **Time:** 50 hours · **Before this:** modules 02, 06 and 09 · **You'll be able to:** secure a cloud account and investigate one

Learn one provider properly, then the others are translation. AWS examples here, but the ideas carry over.

## Shared responsibility

The provider secures the cloud. You secure what you put in it. Your permissions, your data, your configuration. Most cloud incidents people read about are on the customer's side of that line.

## The first day on a new account

1. MFA on the root user, no root access keys, then stop using root
2. Single sign on for people, roles for machines. Avoid long lived keys
3. Turn on audit logs in every region, stored in a separate account
4. Block public access to storage at account level
5. Turn on threat detection
6. Set a budget alert. It protects your wallet and catches crypto miners
7. Separate accounts for production and everything else

| Need | AWS | Azure | Google Cloud |
|---|---|---|---|
| Permissions | IAM | Entra ID and Azure RBAC | Cloud IAM |
| Audit log | CloudTrail | Activity Log | Cloud Audit Logs |
| Threat detection | GuardDuty | Defender for Cloud | Security Command Center |
| Keys | KMS | Key Vault | Cloud KMS |
| Private network | VPC | Virtual Network | VPC |

## IAM is the whole game

```json
{
  "Effect": "Allow",
  "Action": "*",
  "Resource": "*"
}
```

That's admin. You'll find it on things that only needed to read one bucket. The quieter danger is permissions that let someone **give themselves** more, such as creating policy versions or passing a powerful role to a new server. [Lab 6](../labs/06-policy-auditor/README.md) has you write a checker for this.

## Classic failures

- Public storage buckets
- Access keys in git
- SSRF in a web app used to steal the server's role credentials. On AWS, require IMDSv2
- Security groups open to `0.0.0.0/0` on 22, 3389 or a database port
- Forgotten test environments with real data

## Containers and Kubernetes

Small base images, no root user, no secrets baked into images, scan before deploy. In Kubernetes: tight RBAC, network policies, the restricted pod security standard, and never expose the API server or dashboard without strong authentication.

## Infrastructure as code

If it's in Terraform, it can be reviewed, scanned and rebuilt. If someone clicked it together at midnight, it can't. Policy as code turns your rules into automatic checks.

## Runbook: a leaked AWS key

Someone pushed a key to a public repo. Bots find these within minutes, so assume it's been used.

**1. Turn it off.** Don't delete it yet, you may need the details:

```bash
aws iam update-access-key --user-name deploy-bot \
  --access-key-id AKIAIOSFODNN7EXAMPLE --status Inactive
```

**2. See what it did.** Repeat for **every enabled region**, not only the ones you use, because attackers like the quiet ones. Always include `us-east-1`: that's where IAM events such as new users show up.

```bash
aws cloudtrail lookup-events --region us-east-1 \
  --lookup-attributes AttributeKey=AccessKeyId,AttributeValue=AKIAIOSFODNN7EXAMPLE
```

That covers the last 90 days of management events. Reading objects from a bucket only shows up if you turned on data events beforehand. Know this before you tell anyone "no data was accessed".

**3. Look for ways back in.** New users, new access keys, new roles or changed trust policies, new functions, and servers in regions you never use.

**4. Deal with temporary credentials too.** If the key was used to assume a role, those sessions keep working after you turn the key off. Look for `AssumeRole` events, note the temporary key IDs they handed out (they start with `ASIA`), and search for those as well. Revoke the role's active sessions, which adds a policy denying anything issued before now.

The key can also make temporary credentials **for the user itself**, with `GetSessionToken` or `GetFederationToken`. Search for both. Revoking a role does nothing to these, so block the user:

```bash
aws iam attach-user-policy --user-name deploy-bot \
  --policy-arn arn:aws:iam::aws:policy/AWSDenyAll
```

Leave it there until the longest possible session has run out (36 hours for these two), or delete the user once you've replaced it.

**5. Replace and prevent.** Give the workload a role instead of a key. Turn on secret scanning with push protection. Remove the key from git history if you like, but treat it as burned forever.

## Reading a policy like an attacker

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:ListBucket"],
      "Resource": ["arn:aws:s3:::quillmere-reports", "arn:aws:s3:::quillmere-reports/*"]
    },
    {
      "Effect": "Allow",
      "Action": ["iam:PassRole", "lambda:CreateFunction", "lambda:InvokeFunction"],
      "Resource": "*"
    }
  ]
}
```

The first half is good: two actions, one bucket. The second half looks like "can deploy functions". Read it again. Whoever holds it can create a function, hand it **any role that Lambda is allowed to use**, including an admin one, and run it. That's a path to admin with no `iam:*` in sight.

**Fix:** limit `iam:PassRole` to the one role that's needed, and add a condition on `iam:PassedToService`.

Remember how AWS decides: everything is denied by default, an allow opens it, and an explicit deny always wins.

## Guardrails as code

```hcl
resource "aws_s3_account_public_access_block" "this" {
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_ebs_encryption_by_default" "this" {
  enabled = true
}
```

With several accounts, add organisation wide rules (service control policies) such as "nobody can turn off CloudTrail" and "only these regions". They bind even an account's admins, though not the management account, so keep that one nearly empty.

## What to alert on first

1. Any use of the root user
2. CloudTrail stopped or changed
3. A new access key or a new admin
4. A bucket or snapshot made public
5. Login without MFA
6. Activity in a region you don't use
7. Spending that jumps

## Containers, a quick example

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
USER 10001
CMD ["python", "app.py"]
```

A small base image, only the files you need, not root. Add a `.dockerignore` so `.env` and `.git` never end up inside. For stricter setups, pin the base image to a digest.

## Study this

The page above is the map. This is where the learning happens.

| Resource | Which part | Hours |
|---|---|---|
| AWS, [IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) | All of it, then how policies are evaluated | 5 |
| AWS, [Well-Architected security pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html) | Identity, detection, incident response | 6 |
| [Terraform for AWS](https://developer.hashicorp.com/terraform/tutorials/aws-get-started) | The whole get started series, **before** exercise 2 | 8 |
| [flaws.cloud](http://flaws.cloud/) and [flaws2.cloud](http://flaws2.cloud/) | The first, then both paths of the second | 10 |
| [Kubernetes security](https://kubernetes.io/docs/concepts/security/) | The overview and pod security | 3 |
| Lab 6, your account as code, the leaked key drill |  | 18 |

## Do this

1. [Lab 6: Policy auditor](../labs/06-policy-auditor/README.md)
2. Secure your own account with the list above. Then do the Terraform tutorial and rebuild it as code. Set the budget alert **first** and destroy resources when you're done
3. Work through flaws.cloud

## You're ready when

- You can read an IAM policy and say exactly what it allows
- Given a leaked key, you know your first five moves
