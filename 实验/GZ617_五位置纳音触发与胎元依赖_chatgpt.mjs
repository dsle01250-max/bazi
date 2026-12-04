import {readFileSync} from 'node:fs';
const read=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(sex,old){
 const byName=new Map(sex.map(x=>[x.pillar,x])), byIndex=new Map(sex.map(x=>[x.i,x]));
 const mod=(x,n)=>((x%n)+n)%n;
 const groups=[
 {e:"木",large:["庚寅","辛卯"],small:["壬午","癸未"],largeGuest:["庚寅","辛卯","戊辰","己巳"],smallGuest:["壬午","癸未","庚申","辛酉"]},
 {e:"火",large:["戊午","己未"],small:["甲辰","乙巳"]},
 {e:"金",large:["壬申","癸酉"],small:["壬寅","癸卯"]},
 {e:"水",large:["壬戌","癸亥"],small:["甲申","乙酉"]},
 {e:"土",large:["戊申","己酉"],small:["丙辰","丁巳"]}];
 const hosts=groups.flatMap(g=>["large","small"].flatMap(k=>g[k].map(p=>({p,e:g.e,k,targets:(k==="large"?g.smallGuest||g.small:g.largeGuest||g.large)}))));
 const summaries=[],witnesses=[],monthPairs=[];
 let total=0,trigger=0,fetalOnly=0,monthFetalBoth=0,allWood=0,allWoodHourZi=0;
 const allMasks=Array(16).fill(0);
 const maskCount=(arr,targets)=>arr.reduce((mask,x,i)=>mask+(targets.includes(x.pillar)?2**i:0),0);
 for(const h of hosts){
  const y=byName.get(h.p);const masks=Array(16).fill(0);let aw=0,awz=0;
  for(let m=0;m<12;m++){
   const month=byIndex.get(mod(12*(y.i%5)+2+m,60)), fetus=byIndex.get(mod(month.i-9,60));
   monthPairs.push({year:y.pillar,month:month.pillar,fetus:fetus.pillar,monthElement:month.element,fetusElement:fetus.element,monthTrigger:h.targets.includes(month.pillar),fetusTrigger:h.targets.includes(fetus.pillar)});
   for(const day of sex)for(let b=0;b<12;b++){
    const hour=byIndex.get(mod(12*(day.i%5)+b,60));
    const arr=[month,day,hour,fetus];const mask=maskCount(arr,h.targets);
    masks[mask]++;total++;allMasks[mask]++;
    if(mask===8&&!witnesses.some(x=>x.year===y.pillar))witnesses.push({year:y.pillar,month:month.pillar,day:day.pillar,hour:hour.pillar,fetus:fetus.pillar,mask});
    if(h.e==="木"&&arr.every(x=>x.element==="木")){aw++;if(b===0)awz++;}
   }
  }
  const n=masks.reduce((a,b)=>a+b,0), t=n-masks[0], f=masks[8], mf=masks.reduce((a,b,i)=>a+((i&9)===9?b:0),0);
  trigger+=t;fetalOnly+=f;monthFetalBoth+=mf;allWood+=aw;allWoodHourZi+=awz;
  summaries.push({...h,n,masks,trigger:t,fetalOnly:f,monthFetalBoth:mf,allWood:aw,allWoodHourZi:awz});
 }
 // exact comparison of five explicit Chou->Xu targets: source L6526.
 const source=byName.get("乙丑"), cycle="木火土金水";
 const relation=x=>{const d=mod(cycle.indexOf(x.element)-cycle.indexOf(source.element),5);return ["同","我生","我克","克我","生我"][d];};
 const punish=["庚戌","丙戌","壬戌","戊戌","甲戌"].map(p=>{const x=byName.get(p);return {source:source.pillar,target:p,sourceNayin:source.element,targetNayin:x.element,relation:relation(x),text:p==="庚戌"?"同":p==="丙戌"||p==="壬戌"?"相生":p==="戊戌"?"刑入":"刑不入",model:p==="庚戌"?"同":relation(x)==="我生"||relation(x)==="生我"?"相生":relation(x)==="我克"?"刑入":"刑不入"}});
 const oldPairs=hosts.filter(h=>h.e==="木").flatMap(h=>h.targets.map(guest=>[h.p,guest].join(":"))).sort(), oldExplicit=old.woodPairs.filter(x=>x.explicit).map(x=>[x.host,x.guest].join(":")).sort();
 const assertions={n:total===20*12*60*12,allMasks:allMasks.reduce((a,b)=>a+b,0)===total,oldWood:JSON.stringify(oldPairs)===JSON.stringify(oldExplicit),allTargetsSame:hosts.every(h=>byName.get(h.p).element===h.e&&h.targets.every(p=>byName.get(p).element===h.e)),fetalIdentity:monthPairs.every(x=>{const m=byName.get(x.month),f=byName.get(x.fetus);return mod(f.i-m.i,60)===51&&mod(f.i-m.i,10)===1&&mod(f.i-m.i,12)===3}),punish5:punish.every(x=>x.model===x.text),fetalOnlyPositive:fetalOnly>0,triggerPartition:trigger===total-allMasks[0]};
 return {scope:"Formal compatibility grid: 20 explicitly named annual hosts, 12 solar-month labels (conditional standard Five Tigers), 60 possible day labels, 12 hour labels (Five Rats), fetal index = month -9 from GZ557; not an astronomical date enumeration, no frequencies or historical predictions. Named subtype targets only, other possible subtypes unspecified; mask bits M,D,H,F. Chou-Xu directional textual test, not fate inference. All-wood hour Zi is conditional branch proxy for mu-yu, not a source-certified variant.",groups,hosts:summaries,monthPairs,allMasks,total,trigger,fetalOnly,monthFetalBoth,allWood,allWoodHourZi,witnesses,punish,assertions};
}
const out=run(read('原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json').sex,read('原始证据/GZ616_生死覆写与纳音主客实际输出_chatgpt.json'));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
