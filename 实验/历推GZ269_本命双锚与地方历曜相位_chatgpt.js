function experiment(){
 const mod=(x,n)=>((x%n)+n)%n;
 function j(y,m,d){let a=Math.floor((14-m)/12);return d+Math.floor((153*(m+12*a-3)+2)/5)+365*(y+4800-a)+Math.floor((y+4800-a)/4)-32083}
 const gz=J=>mod(J+49,60),w=J=>mod(J+1,7);
 const anchors=[[829,2024213,4],[834,j(834,2,13)-1,3],[986,2081237,5],[986,2081386,0]].map(([y,J,obs])=>({y,J,g:gz(J),computed:w(J),obs,delta:mod(obs-w(J),7)}));
 const offsets=Array.from({length:7},(_,k)=>anchors.filter(r=>mod(r.computed+k,7)===r.obs).length);
 const targets={year:22,birthday:23},same=[],deltas=new Set(),counts={};
 for(let Y=0;Y<60;Y++)for(let D=0;D<60;D++){if(Y===D)same.push([Y,D]);let k=mod(D-Y,4);counts[k]=(counts[k]||0)+1;}
 for(let k=0;k<7;k++)deltas.add(mod(targets.birthday-targets.year+60*k,28));
 const ret={anchors,offsets,official834:{J:j(834,2,13),g:gz(j(834,2,13)),w:w(j(834,2,13)),localJ:j(834,2,13)-1,localG:gz(j(834,2,13)-1),localW:w(j(834,2,13)-1),labelW:3},checks922:{central:2057849,centralG:gz(2057849),centralW:w(2057849),predictedLocal:2057848,predictedG:gz(2057848)},checks956:{central:2070282,centralG:gz(2070282),centralW:w(2070282),predictedLocal:2070281,predictedG:gz(2070281),eclipseJ:2070295,eclipseG:gz(2070295),eclipseDay:2070295-2070282+1},targets,mod28Differences:[...deltas].sort((a,b)=>a-b),targetSetIntersection:0,allPairs:3600,sameDayResidue:same.length,mod4Counts:counts};
 if(ret.official834.g!==49||ret.official834.localG!==48||ret.official834.localW!==4||ret.official834.w!==5||Math.max(...offsets)!==2||ret.checks956.eclipseDay!==14||ret.mod28Differences.includes(0)||same.length!==60)throw Error("regression");return ret;
}
console.log(JSON.stringify(experiment(),null,2));
