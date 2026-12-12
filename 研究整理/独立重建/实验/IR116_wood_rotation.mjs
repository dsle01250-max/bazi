// IR116: fixed source-derived wood stages, two different meanings of direction.
// Branch groups are the paired mountains in Xu, not individual compass degrees.
const B='子丑寅卯辰巳午未申酉戌亥';
const stages=['生','沐浴','冠带','临官','旺','衰','病','死','墓','绝','胎','养'];
const pairs=['壬子','癸丑','艮寅','甲卯','乙辰','巽巳','丙午','丁未','坤申','庚酉','辛戌','乾亥'];
const mod=(n,m=12)=>(n%m+m)%m;
const k=(b,start,d)=>mod(d*(B.indexOf(b)-B.indexOf(start)));
const f=b=>stages[k(b,'亥',1)],rev=b=>stages[k(b,'午',-1)];
// Grouped stage "官旺" or "养生" is not split by reference to the target model.
const input=[
 ['阳龙','左','丑','冠带','CADAL2640'],
 ['阳龙','左','寅卯','临官/旺','NA06403 999'],
 ['阳龙','左','辰','衰','NA06403 999'],
 ['阳龙','左','酉','胎','NA06403 999'],
 ['阳龙','右','未午','养/生','NA06403 1001'],
 ['阳龙','右','辰','冠带','NA06403 1001'],
 ['阳龙','右','寅卯','临官/旺','NA06403 1001'],
 ['阳龙','右','丑','衰','NA06403 1001'],
 ['阳龙','右','巳','沐浴','CADAL2661'],
 ['阳龙','右','子','病','CADAL2661'],
 ['阳龙','右','亥','死','CADAL2661'],
 ['阳龙','右','戌','墓','CADAL2661'],
 ['阳龙','右','酉','绝','CADAL2662'],
 ['阴龙','左','丑','冠带','NA06403 1006; CADAL2669 heading'],
 ['阴龙','左','寅卯','临官/旺','NA06403 1006'],
 ['阴龙','左','辰','衰','NA06403 1006'],
 ['阴龙','右','未午','养/生','NA06403 1008'],
 ['阴龙','右','辰','冠带','NA06403 1008']
];
const obs=input.flatMap(([pol,dir,bs,tag,source])=>[...bs].map(b=>({pol,dir,b,mountains:pairs[B.indexOf(b)],allowed:tag.split('/'),source})));
const models={
 forward:r=>f(r.b),
 polarity:r=>r.pol==='阳龙'?f(r.b):rev(r.b),
 rotation:r=>r.dir==='左'?f(r.b):rev(r.b),
 reverseSameOrigin:r=>r.dir==='左'?f(r.b):stages[k(r.b,'亥',-1)]
};
const out={scope:'text rule comparison, not original image or historical site measurement; grouped phase labels retained',pairs,observations:obs,scores:{},ring:[...B].map(b=>({b,mountains:pairs[B.indexOf(b)],forward:f(b),reverse:rev(b),sum:mod(k(b,'亥',1)+k(b,'午',-1)),reflected:B[mod(5-B.indexOf(b))]}))};
for(const [name,fn] of Object.entries(models)){
 const a=obs.map(r=>({...r,prediction:fn(r),match:r.allowed.includes(fn(r))}));
 const sc=rows=>({n:rows.length,match:rows.filter(r=>r.match).length});
 out.scores[name]={all:sc(a),positiveLeft:sc(a.filter(r=>r.pol==='阳龙'&&r.dir==='左')),positiveRight:sc(a.filter(r=>r.pol==='阳龙'&&r.dir==='右')),positiveRightNA:sc(a.filter(r=>r.pol==='阳龙'&&r.dir==='右'&&r.source.startsWith('NA'))),positiveRightCADAL:sc(a.filter(r=>r.pol==='阳龙'&&r.dir==='右'&&r.source.startsWith('CADAL'))),negativeLeft:sc(a.filter(r=>r.pol==='阴龙'&&r.dir==='左')),negativeRight:sc(a.filter(r=>r.pol==='阴龙'&&r.dir==='右')),errors:a.filter(r=>!r.match)};
}
out.invariants={sumSeven:out.ring.filter(r=>r.sum===7).length,exactSame:out.ring.filter(r=>r.forward===r.reverse).length,reflection:out.ring.filter(r=>f(r.reflected)===r.reverse).length};
if(obs.length!==23||out.scores.rotation.all.match!==23||out.invariants.sumSeven!==12||out.invariants.exactSame!==0||out.invariants.reflection!==12)throw Error('regression');
console.log(JSON.stringify(out,null,2));
