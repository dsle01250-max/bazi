function experiment(){
const rad=Math.PI/180,eps=(23+29/60+30/3600)*rad,m=(x,n)=>((x%n)+n)%n,wrap=x=>m(x+180,360)-180;
const angles=[45,135,225,315],rate=1976.4592157;
const geometry=angles.map(l=>{let a=m(Math.atan2(Math.sin(l*rad)*Math.cos(eps),Math.cos(l*rad))/rad,360),d=wrap(l-a);return {l,a,d,seconds:240*d,sourceSeconds:Math.sign(d)*(2*60+29)*4}});
const scenarios=[];for(const g of geometry)for(const c of [-300,300])for(const lon of [-15,0,15]){const E=c+g.sourceSeconds,offset=lon*240,utc=3600,mean=utc+offset,apparent=mean+E,lunar=-E*rate/3600;scenarios.push({l:g.l,c,lon,E,utc,mean,apparent,inverse:apparent-offset-E,lunar,wrongSignLunar:lunar*-1,wrongSignError:Math.abs(lunar*2),doubleCorrectionError:E})}
const lewis={radix:54*3600+4*60+47,next:55*3600+4*60+33,meanIncrement:3600};lewis.diff=lewis.radix+lewis.meanIncrement-lewis.next;lewis.seconds=lewis.diff/15;
const max=Math.max(...scenarios.map(x=>Math.abs(x.E))),min=Math.min(...scenarios.map(x=>Math.abs(x.E)));
return {geometry,rate,scenarios,lewis,max,min,checks:{sourceSigns:geometry.every(x=>Math.sign(x.seconds)===Math.sign(x.sourceSeconds)),rounding:geometry.every(x=>Math.abs(x.seconds-x.sourceSeconds)<3),inverse:scenarios.every(x=>x.inverse===x.utc),lunar:scenarios.every(x=>Math.sign(x.lunar)===-Math.sign(x.E)),offsetIndependence:scenarios.every(x=>x.apparent-x.mean===x.E),cancellation:min===296,reinforce:max===896,lewis:lewis.diff===14,lewisUnit:Math.abs(lewis.seconds-14/15)<1e-10}};
}
console.log(JSON.stringify(experiment(),null,2));
