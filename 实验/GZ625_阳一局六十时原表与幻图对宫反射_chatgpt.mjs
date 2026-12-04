import {readFileSync} from 'node:fs';
function run(old){
 const W=x=>1+((x-1)%9+9)%9,R=n=>Array.from({length:n},(_,i)=>i),gz=t=>"甲乙丙丁戊己庚辛壬癸"[t%10]+"子丑寅卯辰巳午未申酉戌亥"[t%12];
 const src=["蓬1休1 芮1死4 衝3傷7 輔6杜1 禽9開4","蓬9休2 芮8死6 衝4傷8 輔7杜2 禽1開6","蓬8休3 芮2死6 衝5傷9 輔8杜3 心6開6","蓬7休4 芮3死7 衝6傷1 輔9杜4 心5開7","蓬1休6 芮4死8 衝7傷2 禽5開6 心4開8","蓬2休6 芮5死9 衝8傷3 禽4開6 心3開9","蓬3休7 芮6死1 輔4杜4 禽3開7 心6開1","蓬4休8 芮7死2 輔3杜6 禽2開8 心7開2","蓬5休9 衝3傷3 輔2杜6 禽5開9 心8開3","蓬6休1 衝2傷4 輔1杜7 禽6開1 心9開4","芮2死2 衝1傷6 輔4杜8 禽7開2 心1開6","芮1死3 衝9傷6 輔5杜9 禽8開3 心2開6"].map(x=>x.split(" "));
 const star="蓬芮衝輔禽心柱任英",gate="休死傷杜?開驚生景",offs=[0,-1,-2,-3,0,1,2,3,4,5];
 const state=(K,e,t)=>{const x=Math.floor(t/10),z=t%10,o=W(K+e*x),v0=W(K+e*(z===0?x:offs[z])),v1=W(o+e*offs[z]),d=W(o+e*z);return {x,z,o,v0,v1,d,star:star[o-1],gate:gate[(o===5?6:o)-1],display:d===5?6:d}};
 const rows=R(60).map(t=>{const v=state(1,1,t),s=src[t%12][Math.floor(t/12)];return {t,pillar:gz(t),...v,source:s,old:v.star+v.v0+v.gate+v.display,relative:v.star+v.v1+v.gate+v.display}});
 const score=k=>rows.filter(x=>x[k]===x.source).length;
 const competitors=[2,6,8].flatMap(a=>[2,5,6,8].map(d=>({home:a,target:d,gate:rows.filter(x=>gate[(x.o===5?a:x.o)-1]===x.source[2]).length,display:rows.filter(x=>String(x.d===5?d:x.d)===x.source[3]).length})));
 const F=p=>[p,p+36,55-p,p+54,73-p,37-p,p+18,19-p];
 const D=old.sections.flatMap(s=>s.rows.filter(x=>x.phase5===0).map(x=>({s:s.s,q:x.q,K:x.K,e:s.eps,n:F(s.eps===1?x.K:10-x.K)[(s.s+5)%8]})));
 const pairs=D.filter(x=>x.s<4).flatMap(x=>{const y=D.find(y=>y.s===x.s+4&&y.q===x.q);return R(60).map(t=>{const a=state(x.K,x.e,t),b=state(y.K,y.e,t);return {s:x.s,q:x.q,t,n:[x.n,y.n],o:[a.o,b.o],v0:[a.v0,b.v0],v1:[a.v1,b.v1],d:[a.d,b.d],display:[a.display,b.display],reflected:[a.display,b.d===5?4:b.d]}})});
 const cnt=k=>pairs.filter(x=>x[k][0]+x[k][1]===10).length;
 const result={old:score("old"),relative:score("relative"),starName:rows.filter(x=>x.star===x.source[0]).length,gate:rows.filter(x=>x.gate===x.source[2]).length,display:rows.filter(x=>String(x.display)===x.source[3]).length,exceptions:rows.filter(x=>x.relative!==x.source),pairCount:pairs.length,numberComplements:pairs.filter(x=>x.n[0]+x.n[1]===73).length,rawHome:cnt("o"),rawOldStar:cnt("v0"),rawRelativeStar:cnt("v1"),rawDoor:cnt("d"),sameCenter6:cnt("display"),reflectedCenter4:cnt("reflected")};
 const assertions={source60:rows.length===60,oldNegative:result.old===15,relative59:result.relative===59,oneException:result.exceptions.length===1&&result.exceptions[0].t===12,gateAndDisplay:result.gate===60&&result.display===60,uniqueCenter:competitors.filter(x=>x.gate===60&&x.display===60).length===1,placement72:D.length===72&&new Set(D.map(x=>x.n)).size===72,static18:new Set(D.map(x=>`${x.e},${x.K}`)).size===18,rawReflection:result.numberComplements===2160&&["rawHome","rawOldStar","rawRelativeStar","rawDoor"].every(k=>result[k]===2160),centerBreak:result.sameCenter6===1920&&result.reflectedCenter4===2160};
 return {scope:"Late Korean electronic source Yang 1 table only. GZ293 old star rule retained as negative, relative-star candidate learned from first ten and tested remaining fifty. Yin center4 is algebra diagnostic not historical rule. Ding array reused GZ290/318; no new original image. Formal addresses only.",src,rows,competitors,D,pairs,result,assertions};
}
const out=run(JSON.parse(readFileSync(new URL('../原始证据/GZ624_太一奇门45日共同地址实际输出_chatgpt.json',import.meta.url),'utf8')));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
