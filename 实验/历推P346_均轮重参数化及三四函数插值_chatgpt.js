// P346 core executed in V8; saved consolidation not separately run.
// B from P345 provisional scan, B(0) conditional. No new historical table nodes.
const rad=Math.PI/180,tan=Math.tan((5+5/60)*rad), params=[["P345 conditional",tan/Math.sqrt(4+tan*tan)],["Ptolemy",2.75/60]],r=11.5/60;
const rows=[[0,0],[30,4],[60,15],[90,29],[120,45],[150,56],[180,60],[210,56],[240,45],[270,29],[300,15],[330,4]];
const Q=(a,d)=>Math.atan2(r*Math.sin(a*rad),d+r*Math.cos(a*rad))/rad,P=d=>Math.asin(r/d)/rad;
const Dm=(m,e)=>{let a=m*rad,t=-e*Math.cos(a)+Math.sqrt(1-e*e*Math.sin(a)**2);return Math.hypot(t*Math.cos(a)+2*e,t*Math.sin(a))};
const Dt=(m,e)=>{let a=m*rad;return e*Math.cos(a)+Math.sqrt(1-e*e*Math.sin(a)**2)};
const inv=(m,e)=>Math.atan2(Dt(m,e)*Math.sin(m*rad),Dt(m,e)*Math.cos(m*rad)-2*e)/rad;
const stats=f=>{let a=rows.map(([m,b])=>[m,b,f(m)]);return {mae:a.reduce((s,x)=>s+Math.abs(x[2]-x[1]),0)/a.length,max:Math.max(...a.map(x=>Math.abs(x[2]-x[1]))),hit:a.filter(x=>Math.round(x[2])===x[1]).length,rows:a}};
for(const [name,e] of params){
 const far=1+e,near=1-e;let dist=D=>60*(far-D)/(2*e),weight=D=>60*(P(D)-P(far))/(P(near)-P(far)),err=0;
 for(let i=0;i<=3600;i++)err=Math.max(err,Math.abs(Dm(inv(i/10,e),e)-Dt(i/10,e)));
 console.log({name,e,first90:Math.atan2(2*e,Math.sqrt(1-e*e))/rad,rawDist:stats(m=>dist(Dm(m,e))),trueDist:stats(m=>dist(Dt(m,e))),rawTangent:stats(m=>weight(Dm(m,e))),trueTangent:stats(m=>weight(Dt(m,e))),err});
 if(err>1e-12)throw Error('inverse closure');
 let stat={distance:[0,0],tangent:[0,0],ptolemy:[0,0],kushyar:[0,0]},n=0;
 for(let m=0;m<=180;m++) {const D=Dt(m,e);let b=dist(D)/60,w=weight(D)/60,g=P(D)-P(1);
 for(let a=0;a<=180;a++){const q=Q(a,D),f=Q(a,far),c=Q(a,1),h=Q(a,near);
 const est={distance:f+b*(h-f),tangent:f+w*(h-f),ptolemy:D>=1?c+(P(D)-P(1))/(P(far)-P(1))*(f-c):c+(P(D)-P(1))/(P(near)-P(1))*(h-c),kushyar:c+g*c/P(1)};
 for(const [k,v] of Object.entries(est)){let z=Math.abs(v-q)*60;stat[k][0]+=z;stat[k][1]=Math.max(stat[k][1],z)} n++;}}
 for(const k of Object.keys(stat))stat[k][0]/=n;
 console.log({name,n,stat,far,near,farRatio:r/far,nearRatio:r/near,ratio:[30,60,90,120,150].map(a=>[a,Q(a,far)*60,(Q(a,near)-Q(a,far))*60,(Q(a,near)-Q(a,far))/Q(a,far)])});
}
