# King of the Road — CDK development environment

Status: scaffold only; AWS authentication and live validation pending. This stack complements ../organization and ../deploy; it does not replace the Java/GWT build or create a second organization. Deploy ONLY to the dedicated workload account, Ohio (us-east-2). Jeffrey retains management administration; Deven is workload administrator; Ihor, Victor and Valentin use the existing read-only / reviewed deployment workflow. Never distribute shared credentials.

## Prerequisites and verification
1. Complete ../organization/README.md with an authenticated management session; inspect existing organization/account/Identity Center first. Create only missing resources. Account eligibility and Identity Center activation may need the AWS console. Verify all five users with MFA. Do not deploy in the management account.
2. Sign in to the workload account with AWS IAM Identity Center (AWS CLI profile kotr-dev). Run aws sts get-caller-identity --profile kotr-dev and verify the account ID against the approved workload ID.
3. Run aws lightsail get-blueprints --region us-east-2 --profile kotr-dev and aws lightsail get-bundles --region us-east-2 --profile kotr-dev; select active Ubuntu 24.04 and $7 Linux dual-stack 1GB plan after verifying price. Import a team lead's public SSH key in Lightsail Ohio. Check existing instance/static IP/budget names before deployment; do not recreate existing infrastructure.
4. Install Node 22, npm, AWS CLI v2. Run npm install, npm run build, npm test, npm run synth. Commit generated package-lock.json once verified. If synthesis fails, resolve before proceeding.
5. Use the existing workload profile and exact account: npx cdk bootstrap aws://WORKLOAD_ID/us-east-2 --profile kotr-dev. Review bootstrap permissions; restrict access to trusted admins only.
6. Review npx cdk diff KotrDev --profile kotr-dev. Then deploy with npx cdk deploy KotrDev --profile kotr-dev --require-approval broadening --parameters AdminSshCidr=YOUR_PUBLIC_IP/32 --parameters BudgetEmail=YOUR_EMAIL --parameters BlueprintId=VERIFIED_ID --parameters BundleId=VERIFIED_ID --parameters SshKeyName=EXISTING_KEY. Do not use unrestricted SSH.
7. Verify stack CREATE_COMPLETE, instance running, static IP attached, SSH restricted, 8081 closed, budget email and actual alerts at $5/$8/$10. Inspect cloud-init logs before upload. Follow ../README.md for build, DNS, artifact upload, systemd/nginx and HTTPS. No live game is installed by CDK.
8. Test /api/health, /api/map, wss://DOMAIN/KOTR and four browsers; use the project README's known multiplayer limitations.

## Cost and operations
Target one $7 host; attached static IP, account-wide $10 budget, no NAT/ALB/database. Prices/credits/other usage must be verified. Budget alerts are not caps. CDK bootstrap and transfer may incur charges. Do not publicly release until authentication, validation, lobby isolation, rate limiting and TLS are verified. Retain previous artifacts for rollback; never destroy a stack containing needed data without a backup and approval.
