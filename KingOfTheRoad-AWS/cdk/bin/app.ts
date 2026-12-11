import { App } from 'aws-cdk-lib';
import { GameStack } from '../lib/game-stack';
const account = '192216147898';
// Fail closed if an authenticated CDK CLI session resolves to another account.
if (process.env.CDK_DEFAULT_ACCOUNT && process.env.CDK_DEFAULT_ACCOUNT !== account) {
  throw new Error('King of the Road must deploy only to workload account ' + account);
}
const app = new App();
new GameStack(app, 'KotrDev', { env: { account, region: 'us-east-2' } });
