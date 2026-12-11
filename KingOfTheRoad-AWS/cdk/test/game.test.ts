import {test} from 'node:test';
import {App} from 'aws-cdk-lib';
import {Template, Match} from 'aws-cdk-lib/assertions';
import {GameStack} from '../lib/game-stack';
test('one host, one IP, budget and restricted SSH',()=>{
 const t=Template.fromStack(new GameStack(new App(),'Test'));
 t.resourceCountIs('AWS::Lightsail::Instance',1);
 t.resourceCountIs('AWS::Lightsail::StaticIp',1);
 t.hasResourceProperties('AWS::Budgets::Budget',{Budget:{BudgetLimit:{Amount:10,Unit:'USD'}}});
 t.hasResourceProperties('AWS::Lightsail::Instance',{Networking:{Ports:Match.arrayWith([{FromPort:22,ToPort:22,Protocol:'tcp',Cidrs:[{Ref:'AdminSshCidr'}]}])}});
});
