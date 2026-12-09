function experiment(){
 const checks=[],check=(n,x)=>{if(!x)throw Error(n);checks.push(n)};
 const names=["日","月","木","火","土","金","水"],cn=[15,12,9,9,9,7,7],ar=[15,12,9,8,9,7,7],pairs=[];
 for(let i=0;i<7;i++)for(let j=i+1;j<7;j++){const a=cn[i],b=cn[j],c=ar[i],d=ar[j];pairs.push({pair:names[i]+names[j],same:a===b,cn:[Math.min(a,b),(a+b)/2,Math.max(a,b)],ar:[Math.min(c,d),(c+d)/2,Math.max(c,d)]});}
 check("六曜参数相同",cn.filter((x,i)=>x===ar[i]).length===6);
 check("21对中6对均值差0.5",pairs.filter(p=>p.cn[1]!==p.ar[1]).length===6&&pairs.every(p=>[0,.5].includes(p.cn[1]-p.ar[1])));
 let grids={n:0,cnVsArMean:0,cnMinVsMean:0,cnMeanVsMax:0,cnAsymVsArAsym:0};
 const classify=(a,b,e)=>e<=Math.min(a,b)?2:e<=Math.max(a,b)?1:0;
 for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)for(let k=0;k<=120;k++){let e=k/4,a=cn[i],b=cn[j],c=ar[i],d=ar[j];grids.n++;grids.cnVsArMean+=+((e<=(a+b)/2)!==(e<=(c+d)/2));grids.cnMinVsMean+=+((e<=Math.min(a,b))!==(e<=(a+b)/2));grids.cnMeanVsMax+=+((e<=(a+b)/2)!==(e<=Math.max(a,b)));grids.cnAsymVsArAsym+=+(classify(a,b,e)!==classify(c,d,e));}
 check("21对121误差点",grids.n===2541);check("均值跨版本12格",grids.cnVsArMean===12);
 check("火土7度不排除均值或单曜阈值",7<=pairs.find(x=>x.pair==="火土").cn[1]&&7<=pairs.find(x=>x.pair==="火土").ar[1]);
 // Tropical sign proxy: Aries=戌, Gemini=申, Virgo=巳. Residuals relative to 60/90 deg aspects, not an ephemeris.
 const cases=[{name:"移光",pos:[5,66,158],vel:[.5,1.2,.1]},{name:"同址不同速度",pos:[5,66,158],vel:[1.5,.2,.1]},{name:"聚光",pos:[4,65,153],vel:[.8,.1,.6]}].map(o=>{const [a,m,z]=o.pos,[va,vm,vz]=o.vel;let e1=m-a-60,e2=z-m-90,d1=vm-va,d2=vz-vm;const phase=(e,d)=>e===0?"exact":e*d<0?"applying":e*d>0?"separating":"stationary";return {...o,e1,e2,d1,d2,phase1:phase(e1,d1),phase2:phase(e2,d2),endpointsDistance:z-a,transfer:phase(e1,d1)==="separating"&&phase(e2,d2)==="applying",collection:phase(e1,d1)==="applying"&&phase(e2,d2)==="applying"}});
 check("移光与聚光可区分",cases[0].transfer&&!cases[1].transfer&&cases[2].collection);
 check("位置相同速度不同可变输出",JSON.stringify(cases[0].pos)===JSON.stringify(cases[1].pos)&&cases[0].phase1!==cases[1].phase1);
 // equipollent / equal ascension candidates in original examples, using equal 30 degree signs.
 // 亥 Pisces=330, 戌 Aries=0 ; 申 Gemini=60, 未 Cancer=90
 const natural=[{p:355,q:5,axis:0},{p:85,q:95,axis:90}].map(z=>({...z,sum:(z.p+z.q)%360,expected:2*z.axis%360}));
 check("两相遇示例反射轴不同",natural.every(z=>z.sum===z.expected)&&natural[0].axis!==natural[1].axis);
 return {scope:"Textual parameter comparison; degree units not historically harmonized. Mean/min/max and directional min/max states are sensitivity models, not claimed unique Qianyuan threshold. Inclusive quarter-degree grid, unordered distinct planet pairs. Synthetic signed relative speeds, not physical sky or predictive validation. Native examples specify signs but not within-sign longitudes or actual velocities; examples here supply arbitrary coordinates only to discriminate event order. Natural conjunction uses equal tropical sign proxy.",names,cn,ar,pairs,grids,cases,natural,checks};
}
console.log(JSON.stringify(experiment(),null,2));
