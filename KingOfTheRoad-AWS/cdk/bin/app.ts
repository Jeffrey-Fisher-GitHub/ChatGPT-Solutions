import { App } from 'aws-cdk-lib';
import { GameStack } from '../lib/game-stack';
const app = new App();
new GameStack(app, 'KotrDev', { env: { account: process.env.CDK_DEFAULT_ACCOUNT, region: 'us-east-2' } });
