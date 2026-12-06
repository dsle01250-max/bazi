function experiment(){
const names=[..."角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫"],br=[..."子丑寅卯辰巳午未申酉戌亥"],a=[13,9,16,5,5,17,10,24,7,11.5,10.255,18,17,10,17.5,13,14.5,11,16,1,9,30,3,14,7,19,19,18.5],sum=x=>x.reduce((p,q)=>p+q,0),mod=(x,n)=>((x%n)+n)%n;
const totals=[sum(a.slice(12,20)),sum(a.slice(12,27)),sum(a.slice(12))+sum(a.slice(0,10)),sum(a)];
const make=(width,base=0)=>{let starts=width.map((_,i)=>sum(width.slice(0,i))),P=sum(width),pos=(n,d)=>starts[names.indexOf(n)]+d-base,decode=x=>{let z=mod(x,P),i=starts.findLastIndex(s=>s<=z+1e-9);return {mansion:names[i],degree:z-starts[i]+base}},dist=(x,y)=>mod(y-x,P);return {P,pos,decode,dist,starts}};
const t=make(a);
const opposite=[0,1].map(base=>{let s=make(a,base),x=s.pos("斗",19),y=s.pos("張",1),dist=s.dist(x,y);return {base,from:x,to:y,distance:dist,half:s.P/2,residual:dist-s.P/2,modernResidual:(dist-s.P/2)*360/s.P,geometric:s.decode(x+s.P/2)}});
const variants=[8,10,15].flatMap(wall=>[9,10].map(xu=>{let w=a.slice();w[12]=18;w[13]=wall;w[19]=.5;w[10]=xu;w[11]=16;let s=make(w);let dist=s.dist(s.pos("斗",19),s.pos("張",1));return {wall,xu,period:s.P,delta:dist-s.P/2,opposite:s.decode(s.pos("斗",19)+s.P/2)}}));
const gates=[["子","女",1],["丑","斗",3],["寅","尾",3],["卯","氐",1],["辰","軫",9],["巳","張",14],["午","柳",3],["未","井",8],["申","畢",6],["酉","胃",3],["戌","奎",1],["亥","危",12]];
const positions=gates.map(([b,n,d])=>t.pos(n,d));const gwidth=positions.map((p,i)=>mod(positions[mod(i-1,12)]-p,t.P));
const v2=[31.5,27.75,28.5,29.5,30.75,30,30,27.5,28,27.5,32,32.5];
const comparison=gates.map(([b,n,d],i)=>({b,n,d,start:positions[i],approxWidth:gwidth[i],v2:v2[i],diff:gwidth[i]-v2[i]}));
const palaceRaw=2*30.438+10*30.4979,repair=(365.255-2*30.438)/10;
const sourceRefs=[["戌","婁",8,19],["酉","胃",9,3],["辰","亢",6,21],["丑","斗",18,4],["丑","斗",21,7],["巳","翼",8,3],["巳","翼",10,5]];
const examples=sourceRefs.map(([b,n,d,p])=>{let x=t.pos(n,d),idx=br.indexOf(b),implied=mod(x-p,t.P),g=positions[idx];return {b,n,d,p,implied,approxGate:g,fromGate:mod(x-g,t.P),error:mod(x-g,t.P)-p}});
const count=Array.from({length:365255},(_,k)=>k/1000).reduce((acc,x)=>{let y=t.decode(x),back=t.pos(y.mansion,y.degree);if(Math.abs(back-x)>1e-7)acc.fail++;let double=mod(mod(x+t.P/2,t.P)+t.P/2,t.P);if(Math.min(Math.abs(double-x),t.P-Math.abs(double-x))>1e-7)acc.oppFail++;return acc},{fail:0,oppFail:0});
const checks=[totals.slice(0,3).every((x,i)=>x===[100,201,337][i]),Math.abs(t.P-365.255)<1e-8,Math.abs(sum(gwidth)-t.P)<1e-8,Math.abs(palaceRaw-365.855)<1e-8,Math.abs(repair-30.4379)<1e-8,opposite.every(x=>Math.abs(x.residual)>30),variants.every(x=>Math.abs(x.delta)>25),count.fail===0,count.oppFail===0,examples[3].implied===examples[4].implied,examples[5].implied===examples[6].implied];
if(!checks.every(Boolean))throw Error(JSON.stringify(checks));return {scope:"Conditional reconstruction of Sanchen transcribed Huangdao widths via internal subtotal constraints, not original image; degree origin at Jiao; six ambiguity candidates; no ephemeris recalculation, no claim literal duidu equals geometric opposition. Mixed-source palace widths are explicit negative control; no historical correction without image.",totals,names,a,opposite,variants,comparison,v2sum:sum(v2),palaceRaw,repair,examples,count,checks};
}
console.log(JSON.stringify(experiment(),null,2));
