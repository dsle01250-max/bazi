function run(rows){
 const newRows=rows.map(([sign,h,m,s,t])=>{const a=m*60+s,p=a/28,e=t-p;return{sign,h,a,t,p,e,e20:e-20}});
 const rms=a=>Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length);
 const normal=newRows.filter(x=>Math.abs(x.e)<5),abnormal=newRows.filter(x=>Math.abs(x.e)>=5);
 const a=10000/9600,b=2*5230/10000;
 const tau=(x,k)=>k*x*(.5-x);
 const inv=(q,k)=>((1+.5*k)-Math.sqrt((1+.5*k)**2-4*k*q))/(2*k);
 const grid=Array.from({length:5001},(_,i)=>{const x=i/10000;return{x,tau55:tau(x,a),tau57:tau(x,b),deltaMin:1440*(tau(x,b)-tau(x,a)),d55:x+tau(x,a),d57:x+tau(x,b)}});
 const thresholds=[.15,.20,.25].map(q=>({q,old55:inv(q,a),old57:inv(q,b),clockLead55Min:(q-inv(q,a))*1440,clockLead57Min:(q-inv(q,b))*1440}));
 const maxDelta=Math.max(...grid.map(r=>Math.abs(r.deltaMin)));
 const fold=x=>x<=.25?4*x:2-4*x;
 const probe=[.1,.15,.2,.25,.3].map(x=>({x,pre:fold(x),post55:fold(x+tau(x,a)),post57:fold(x+tau(x,b)),Npre:1-x/.25,Npost55:1-(x+tau(x,a))/.25}));
 const checks=[newRows.length===22,normal.length===21,abnormal.length===1,abnormal[0].sign==="Sagittarius",Math.abs(abnormal[0].e20)>1,Math.abs(maxDelta-.39)<1e-9,Math.abs(tau(.25,a)*1440-93.75)<1e-9,Math.abs(tau(.25,b)*1440-94.14)<1e-9,thresholds.every(r=>Math.abs(r.old55+tau(r.old55,a)-r.q)<1e-12),probe[3].Npre===0&&probe[3].Npost55<0,probe[3].post55<probe[3].pre];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,abnormal,normal,maxDelta}));
 return {newRows,normalCount:normal.length,normalRms:rms(normal.map(x=>x.e)),abnormal,constants:{a,b},maxDelta,thresholds,probe,gridSamples:grid.filter((_,i)=>i%250===0),checks,limitations:"same printed 2025 table, residual classification post hoc; rate 11.2 inherited not refit. 55/57 continuous approximation without integer truncation, same normalized input and hypothetical half-day geometry; no claim of full historical eclipse or shared epoch"};
}
const rows=[["Aries",6,30,3,64],["Aries",7,30,5,64],["Aries",8,28,4,60],["Aries",9,22,11,47],["Aries",10,13,13,28],["Aries",11,0,36,1],["Pisces",6,30,13,64],["Pisces",7,30,14,64],["Pisces",8,29,16,62],["Pisces",9,23,22,50],["Pisces",10,12,29,29],["Pisces",11,1,27,3],["Taurus",5,27,33,59],["Taurus",6,28,26,61],["Taurus",7,30,15,66],["Taurus",8,31,9,67],["Taurus",9,27,7,58],["Taurus",10,19,11,41],["Taurus",11,7,13,15],["Sagittarius",9,46,30,100],["Sagittarius",10,40,37,105],["Sagittarius",11,30,43,65]];
console.log(JSON.stringify(run(rows),null,2));
