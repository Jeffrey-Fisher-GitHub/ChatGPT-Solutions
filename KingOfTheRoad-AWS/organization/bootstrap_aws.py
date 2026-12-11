#!/usr/bin/env python3
"""AWS CLI v2 bootstrap: plan by default; no credentials stored."""
import argparse, json, subprocess, sys, time, re

p = argparse.ArgumentParser()
p.add_argument("phase", choices=["organization", "account", "access"])
p.add_argument("--profile", required=True)
p.add_argument("--region", default="us-east-2", help="Identity Center HOME region")
p.add_argument("--management-id", required=True)
p.add_argument("--workload-id")
p.add_argument("--account-email")
p.add_argument("--roster", help="JSON mapping group names to existing Identity Center usernames")
p.add_argument("--apply", action="store_true")
a = p.parse_args()
def die(s): raise SystemExit(s)
def aws(*args, region=None):
    cmd = ["aws", "--profile", a.profile, "--region", region or a.region, "--no-cli-pager", "--output", "json", *args]
    r = subprocess.run(cmd, text=True, capture_output=True)
    if r.returncode: raise RuntimeError(r.stderr.strip())
    return json.loads(r.stdout) if r.stdout.strip() else {}
def org(*args): return aws("organizations", *args, region="us-east-1")
def sso(*args): return aws("sso-admin", *args)
def ids(*args): return aws("identitystore", *args)
def one(items, label):
    if len(items) != 1: die(f"Expected exactly one {label}; found {len(items)}")
    return items[0]
def wait(fn, label):
    for _ in range(120):
        v = fn()
        if v["Status" if "Status" in v else "State"] == "SUCCEEDED": return v
        if v.get("Status", v.get("State")) == "FAILED": die(f"{label} failed: {v}")
        time.sleep(5)
    die(f"{label} timed out; inspect AWS before retrying")
if not re.fullmatch(r"\d{12}", a.management_id): die("Invalid management account ID")
caller = aws("sts", "get-caller-identity")
if caller["Account"] != a.management_id: die("Wrong AWS management account")
try:
    organization = org("describe-organization")["Organization"]
except RuntimeError as e:
    if "AWSOrganizationsNotInUseException" not in str(e): raise
    organization = None
if organization:
    management = organization.get("ManagementAccountId", organization.get("MasterAccountId"))
    if management != a.management_id: die("Caller is not the organization management account")
if a.phase == "organization":
    if organization: print("Organization already exists:", organization["Id"], organization["FeatureSet"])
    elif not a.apply: print("PLAN: create ALL-features organization; free-plan credits may expire.")
    else: print(org("create-organization", "--feature-set", "ALL"))
    sys.exit(0)
if not organization or organization["FeatureSet"] != "ALL": die("Create/enable ALL-features organization first")
accounts = org("list-accounts")["Accounts"]
if a.phase == "account":
    if not a.account_email or "@" not in a.account_email: die("Supply a unique workload root email")
    existing = [x for x in accounts if x["Email"].lower() == a.account_email.lower()]
    if existing:
        x = one(existing,"account")
        if x["Id"] == a.management_id or x.get("State",x.get("Status")) != "ACTIVE": die("Not an active workload account")
        print("Existing workload account:",x["Id"]); sys.exit(0)
    print("PLAN: create KingOfTheRoad-Development member account:",a.account_email)
    if a.apply:
        pending = org("list-create-account-status", "--states", "IN_PROGRESS")["CreateAccountStatuses"]
        if pending: die("Account creation in progress; inspect before retrying")
        req = org("create-account","--email",a.account_email,"--account-name","KingOfTheRoad-Development")["CreateAccountStatus"]["Id"]
        result = wait(lambda: org("describe-create-account-status","--create-account-request-id",req)["CreateAccountStatus"],"account creation")
        print("Workload account ID:",result["AccountId"])
    sys.exit(0)
if not a.workload_id or not re.fullmatch(r"\d{12}",a.workload_id) or a.workload_id == a.management_id: die("Supply a distinct workload account ID")
one([x for x in accounts if x["Id"] == a.workload_id and x.get("State",x.get("Status")) == "ACTIVE"],"active workload account")
if not a.roster: die("Supply --roster")
with open(a.roster) as f: roster=json.load(f)
roles = {
 "KOTR-OrgAdmins": ("AdministratorAccess", a.management_id),
 "KOTR-CloudAdmins": ("AdministratorAccess", a.workload_id),
 "KOTR-Developers": ("ReadOnlyAccess", a.workload_id),
 "KOTR-QA": ("ReadOnlyAccess", a.workload_id),
}
if set(roster) != set(roles) or len(roster["KOTR-OrgAdmins"]) != 1 or any(not v or not isinstance(v,list) or len(set(v))!=len(v) for v in roster.values()): die("Invalid roster; exactly one org admin and nonempty distinct usernames per group required")
instance = one(sso("list-instances")["Instances"],"Identity Center instance in home region")
if instance.get("OwnerAccountId") and instance["OwnerAccountId"] != a.management_id: die("Wrong Identity Center owner")
arn, store = instance["InstanceArn"], instance["IdentityStoreId"]
users = ids("list-users","--identity-store-id",store)["Users"]
resolved = {g: [one([u for u in users if u["UserName"]==n],f"user {n}")["UserId"] for n in names] for g,names in roster.items()}
groups = ids("list-groups","--identity-store-id",store)["Groups"]
sets = [sso("describe-permission-set","--instance-arn",arn,"--permission-set-arn",x)["PermissionSet"] for x in sso("list-permission-sets","--instance-arn",arn)["PermissionSets"]]
# Preflight all existing groups and sets; do not silently widen existing grants.
for g,(policy,target) in roles.items():
    group = [x for x in groups if x["DisplayName"]==g]
    if group:
        gid=one(group,g)["GroupId"]
        members=ids("list-group-memberships","--identity-store-id",store,"--group-id",gid)["GroupMemberships"]
        if set(x["MemberId"]["UserId"] for x in members)-set(resolved[g]): die(f"Unexpected members in {g}; review manually")
    ps=[x for x in sets if x["Name"]==g]
    if ps:
        parn=one(ps,g)["PermissionSetArn"]
        managed=sso("list-managed-policies-in-permission-set","--instance-arn",arn,"--permission-set-arn",parn)["AttachedManagedPolicies"]
        if {x["Arn"] for x in managed} != {"arn:aws:iam::aws:policy/"+policy}: die(f"Policy drift in {g}; review manually")
        if sso("get-inline-policy-for-permission-set","--instance-arn",arn,"--permission-set-arn",parn).get("InlinePolicy"): die(f"Inline policy on {g}; review manually")
        if sso("list-customer-managed-policy-references-in-permission-set","--instance-arn",arn,"--permission-set-arn",parn)["CustomerManagedPolicyReferences"]: die(f"Customer policy on {g}; review manually")
        targets=sso("list-accounts-for-provisioned-permission-set","--instance-arn",arn,"--permission-set-arn",parn)["AccountIds"]
        if set(targets)-{target}: die(f"{g} provisioned to unexpected accounts")
    print(f"PLAN {g}: {roster[g]} -> {policy} -> {target}")
if not a.apply: sys.exit(0)
for g,(policy,target) in roles.items():
    group=[x for x in groups if x["DisplayName"]==g]
    gid=group[0]["GroupId"] if group else ids("create-group","--identity-store-id",store,"--display-name",g)["GroupId"]
    members=ids("list-group-memberships","--identity-store-id",store,"--group-id",gid)["GroupMemberships"]
    current={x["MemberId"]["UserId"] for x in members}
    ps=[x for x in sets if x["Name"]==g]
    if ps: parn=ps[0]["PermissionSetArn"]
    else:
        parn=sso("create-permission-set","--instance-arn",arn,"--name",g,"--session-duration","PT1H")["PermissionSet"]["PermissionSetArn"]
        sso("attach-managed-policy-to-permission-set","--instance-arn",arn,"--permission-set-arn",parn,"--managed-policy-arn","arn:aws:iam::aws:policy/"+policy)
    assignments=sso("list-account-assignments","--instance-arn",arn,"--account-id",target,"--permission-set-arn",parn)["AccountAssignments"]
    if not any(x["PrincipalType"]=="GROUP" and x["PrincipalId"]==gid for x in assignments):
        req=sso("create-account-assignment","--instance-arn",arn,"--target-id",target,"--target-type","AWS_ACCOUNT","--permission-set-arn",parn,"--principal-type","GROUP","--principal-id",gid)["AccountAssignmentCreationStatus"]["RequestId"]
        wait(lambda: sso("describe-account-assignment-creation-status","--instance-arn",arn,"--account-assignment-creation-request-id",req)["AccountAssignmentCreationStatus"],g)
    for uid in resolved[g]:
        if uid not in current: ids("create-group-membership","--identity-store-id",store,"--group-id",gid,"--member-id",json.dumps({"UserId":uid}))
    print("Assigned and populated",g)
print("Completed. Verify each user in the AWS access portal; review existing grants separately.")
