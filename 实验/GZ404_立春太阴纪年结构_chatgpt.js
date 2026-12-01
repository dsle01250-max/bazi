// GZ404 structural reproduction; 366-day schematic epoch is not a historical ephemeris.
const mod=(x,n)=>((x%n)+n)%n, name=n=>"甲乙丙丁戊己庚辛壬癸"[mod(n,10)]+"子丑寅卯辰巳午未申酉戌亥"[mod(n,12)];
const anchors=[[-245,"乙卯","秦皇帝元"],[-208,"壬辰","张楚"],[-195,"乙巳","今皇帝十一"],[-193,"丁未","孝惠元"]].map(([y,obs,label])=>({y,label,obs,G:name(y-4),T:name(12+Math.floor((143127+y+103)*145/144)-144120)}));
const boundaries=[[-205,"午"],[-163,"丙子"],[-103,"子"]].map(([y,obs])=>({y,obs,G:name(y-4),previous:name(y-5)}));
const form=[];for(let n=0;n<60;n++)for(let j=0;j<6;j++)form.push({n,j,spring:mod(366*n,60),shangshuo:mod(366*n+61*j-1,60),realFloor:mod(Math.floor(365.25*n+365.25*j/6)-1,60)});
console.log(JSON.stringify({anchors,boundaries,ideal:{rows:form.length,uniqueSpring:new Set(form.map(r=>r.spring)).size,uniqueShangshuo:new Set(form.map(r=>r.shangshuo)).size,idealRealSame:form.filter(r=>r.shangshuo===r.realFloor).length,idealUniquePair:new Set(form.map(r=>[r.n%12,r.shangshuo].join(","))).size},phase:Array.from({length:61},(_,n)=>({n,drift:.75*n,ideal:mod(366*n,60),fourth:mod(Math.floor(365.25*n),60)}))},null,2));
