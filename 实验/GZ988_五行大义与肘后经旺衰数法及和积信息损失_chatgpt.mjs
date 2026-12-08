function experiment(){
 const a=[4,5,6,7,8,9],g=[5,6,7,8,9];
 const pairs=a.flatMap(x=>a.map(y=>({x,y,p:x*y,s:x+y,w10:20*x*y,w100:200*x*y,xiang:4*x*y,rest:2*(x+y),half:x+y,single:x})));
 const mix=a.flatMap(x=>g.map(y=>({x,y,p:x*y,s:x+y,half:x+y,single:x})));
 const keys=["w10","w100","xiang","rest","half","single"],sets=Object.fromEntries(keys.map(k=>[k,[...new Set(pairs.map(z=>z[k]))].sort((a,b)=>a-b)]));
 const intersections=[];for(let i=0;i<keys.length;i++)for(let j=i+1;j<keys.length;j++){let x=keys[i],y=keys[j];intersections.push({x,y,values2:sets[x].filter(v=>sets[y].includes(v))});}
 const productToSum={};for(const z of pairs)(productToSum[z.p]??=[]).push(z.s);
 const productAmb=Object.entries(productToSum).filter(([p,s])=>new Set(s).size>1).map(([p,s])=>({p:+p,s:[...new Set(s)].sort((a,b)=>a-b)}));
 const sumToProduct={};for(const z of pairs)(sumToProduct[z.s]??=[]).push(z.p);
 const sumAmb=Object.entries(sumToProduct).filter(([s,p])=>new Set(p).size>1).map(([s,p])=>({s:+s,p:[...new Set(p)].sort((a,b)=>a-b)}));
 const named=[{name:"功曹临辰",x:7,y:5,state:"旺",observed2:[700,7000]},{name:"太乙临申",x:4,y:7,state:"相",observed2:[112]},{name:"神后临戌",x:9,y:5,state:"休",observed2:[28]},{name:"从魁临丙",x:6,y:7,state:"囚死",observed2:[13,6]}].map(z=>({...z,p:z.x*z.y,s:z.x+z.y}));
 const tests={counts:pairs.length===36&&mix.length===30,productCount:sets.xiang.length===20,productCollision:JSON.stringify(productAmb)==='[{"p":36,"s":[12,13]}]',sumCollision:sumAmb.some(z=>z.s===13&&z.p.join(",")==="36,40,42"),wang:named[0].observed2.join(",")===[20*named[0].p,200*named[0].p].join(","),xiang:named[1].observed2[0]===4*named[1].p,rest:named[2].observed2[0]===2*named[2].s,death:named[3].observed2.join(",")===[named[3].s,named[3].x].join(","),noSharedBase:named[2].p!==named[2].s&&named[3].p!==named[3].s,scaleNotIdentical:20*35!==10*35&&100*35!==20*35,halfOverlap:intersections.find(z=>z.x==="rest"&&z.y==="half").values2.join(",")==="16,18"};
 if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify({tests,productAmb,intersections}));return {encoding:"all output values stored doubled except p,s",pairs,mix,sets,intersections,productAmb,sumAmb,named,tests};
}
console.log(JSON.stringify(experiment(),null,2));
