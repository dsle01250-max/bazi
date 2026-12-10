function run(){
  const arc=(m,s)=>60*m+s;
  const examples=[
    ["solar far",arc(31,20),arc(23,30),arc(20,43)],
    ["solar near",arc(33,20),arc(25,30),arc(21,28)],
    ["lunar far",arc(56,24),arc(48,34),arc(28,41)],
    ["lunar near",arc(63,36),arc(54,46),arc(32,20)],
    ["total lunar far outer",arc(56,24),arc(17,14),arc(53,42)],
    ["total lunar far inner",arc(25,4),arc(17,14),arc(18,12)],
    ["total lunar near outer",arc(63,36),arc(19,26),arc(60,34)],
    ["total lunar near inner",arc(28,16),arc(19,26),arc(20,32)]
  ].map(([name,R,b,printed])=>{const calc=Math.sqrt(R*R-b*b);return{name,R,b,printed,calc,error:calc-printed}});
  const eq= m=>Math.sqrt(m*(20-m));
  const unequal=(m,q)=>Math.sqrt(m*(10*(1+q)-m));
  const qNear=1060/940;
  const radii=[1,qNear,245/96].map(q=>({q,rows:[.1,1,2.5,5,7.5,10].map(m=>({m,geometry:unequal(m,q)/unequal(10,q),equal: eq(m)/10,delta:unequal(m,q)/unequal(10,q)-eq(m)/10}))}));
  const moon=1/49, shadow=5/96, radiusDifference=shadow-moon;
  const inner=[0,.25,.5,.75,.9,1].map(x=>({x,linear:1-x,chord:Math.sqrt(1-x*x),delta:Math.sqrt(1-x*x)-(1-x)}));
  // Illustrative linear cross-track motion. Fixed longitude-relative velocity. Solve the contact quadratic, then imitate iterative latitude update.
  const R=32,b0=20,v=.5,c=.05,A=v*v+c*c,B=2*b0*c,C=b0*b0-R*R;
  const roots=[(-B-Math.sqrt(B*B-4*A*C))/(2*A),(-B+Math.sqrt(B*B-4*A*C))/(2*A)];
  const initial=Math.sqrt(R*R-b0*b0)/v;
  const iteration=[-1,1].map((sign,i)=>{let t=sign*initial;const trace=[t];for(let j=0;j<12;j++){t=sign*Math.sqrt(R*R-(b0+c*t)**2)/v;trace.push(t)}return{sign,trace,exact:roots[i],error:t-roots[i]}});
  const maxError=Math.max(...examples.map(x=>Math.abs(x.error)));
  const checks=[examples.length===8,maxError<2,Math.abs(radii[0].rows[2].delta)<1e-12,radii[1].rows[2].delta<-.001,inner[2].chord>inner[2].linear,Math.abs(shadow/moon-245/96)<1e-12,iteration.every(x=>Math.abs(x.error)<1e-8),Math.abs(roots[0])>roots[1],Math.abs(initial+roots[0])>1];
  if(!checks.every(Boolean))throw Error(JSON.stringify({checks,examples,iteration,radii}));
  return {examples,maxError,radii,moon,shadow,radiusDifference,inner,initial,roots,iteration,checks,scope:"Ptolemy printed example regression, not historical eclipse observations. Unequal radii and contact iteration are synthetic geometric diagnostics; Nine-Exec ambiguous outer subtraction and day-domain unit not adjudicated."};
}
console.log(JSON.stringify(run(),null,2));
