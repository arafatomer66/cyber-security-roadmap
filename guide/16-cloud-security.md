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

## Do this

1. [Lab 6: Policy auditor](../labs/06-policy-auditor/README.md)
2. Secure your own account with the list above and write it as Terraform. Set the budget alert **first** and destroy resources when you're done
3. Work through flaws.cloud

## You're ready when

- You can read an IAM policy and say exactly what it allows
- Given a leaked key, you know your first five moves
