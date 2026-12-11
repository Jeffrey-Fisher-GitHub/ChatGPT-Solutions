import { Stack, StackProps, CfnParameter, CfnOutput, Tags, aws_lightsail as ls, aws_budgets as budgets } from 'aws-cdk-lib';
import { Construct } from 'constructs';
export class GameStack extends Stack {
  constructor(scope: Construct, id: string, props?: StackProps) {
    super(scope,id,props);
    Tags.of(this).add('Project','KingOfTheRoad');
    Tags.of(this).add('Environment','dev');
    const ssh = new CfnParameter(this,'AdminSshCidr',{type:'String',allowedPattern:'^(?:[0-9]{1,3}\\.){3}[0-9]{1,3}/32$',description:'Trusted administrator public IPv4 /32'});
    const email = new CfnParameter(this,'BudgetEmail',{type:'String',allowedPattern:'[^@\\s]+@[^@\\s]+\\.[^@\\s]+',description:'Billing alert recipient'});
    const blueprint = new CfnParameter(this,'BlueprintId',{type:'String',description:'Verified Ubuntu 24.04 Lightsail blueprint ID'});
    const bundle = new CfnParameter(this,'BundleId',{type:'String',description:'Verified $7/month dual-stack Linux 1GB Lightsail bundle ID'});
    const key = new CfnParameter(this,'SshKeyName',{type:'String',description:'Existing Lightsail public SSH key pair name'});
    const server = new ls.CfnInstance(this,'GameHost',{
      instanceName:'kotr-dev',blueprintId:blueprint.valueAsString,bundleId:bundle.valueAsString,
      keyPairName:key.valueAsString,
      networking:{ports:[
        {fromPort:22,toPort:22,protocol:'tcp',cidrs:[ssh.valueAsString]},
        {fromPort:80,toPort:80,protocol:'tcp',cidrs:['0.0.0.0/0']},
        {fromPort:443,toPort:443,protocol:'tcp',cidrs:['0.0.0.0/0']}
      ]},
      userData: '#!/bin/bash\nset -eu\napt-get update\nDEBIAN_FRONTEND=noninteractive apt-get install -y openjdk-21-jre-headless nginx certbot python3-certbot-nginx\nid kotr || useradd --system --home /opt/kotr --shell /usr/sbin/nologin kotr\ninstall -d -m 755 /opt/kotr /var/www/kotr\n'
    });
    const ip = new ls.CfnStaticIp(this,'GameIp',{staticIpName:'kotr-dev-ip',attachedTo:server.ref});
    ip.addDependency(server);
    new budgets.CfnBudget(this,'AccountBudget',{
      budget:{budgetName:'kotr-dev-monthly',budgetType:'COST',timeUnit:'MONTHLY',budgetLimit:{amount:10,unit:'USD'}},
      notificationsWithSubscribers:[50,80,100].map(threshold=>({notification:{notificationType:'ACTUAL',comparisonOperator:'GREATER_THAN',threshold,thresholdType:'PERCENTAGE'},subscribers:[{subscriptionType:'EMAIL',address:email.valueAsString}]}))
    });
    new CfnOutput(this,'HostName',{value:server.ref});
    new CfnOutput(this,'PublicIp',{value:ip.attrIpAddress});
  }
}
