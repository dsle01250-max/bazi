import fs from "node:fs";
function experiment(prior,gates){
 const checks=[],check=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(n,m)=>(n%m+m)%m;
 const b=[3,2,5,4,1],adult=b.map(n=>n+5),old=[9,3,1,7,5],teeth=[9,3,12,7,5];
 const data=prior.data.map((r,i)=>({element:r.element,birth:b[i],adult:adult[i],old:old[i],teeth:teeth[i],verse:r.verse,gods:r.gods,delta:teeth[i]-old[i],scale:r.verse/teeth[i]}));
 const sum=k=>data.reduce((s,r)=>s+r[k],0);
 check("frozen old matches text",data.every((r,i)=>prior.data[i].n===r.old));
 check("five birth adult difference five",data.every(r=>r.adult-r.birth===5));
 check("five teeth vector central only plus eleven",data.map(r=>r.delta).join()==="0,0,11,0,0");
 check("tenfold from attested intermediate to verses all five",data.every(r=>r.scale===10)&&sum("teeth")===36&&sum("verse")===360);
 const source=[{i:0,src:3,stage:"adult",relation:"controller"},{i:1,src:0,stage:"birth",relation:"mother"},{i:2,src:null,stage:"unity",relation:"central"},{i:3,src:1,stage:"adult",relation:"controller"},{i:4,src:2,stage:"birth",relation:"controller"}].map(r=>({...r,computed:r.src===null?1:r.stage==="adult"?adult[r.src]:b[r.src],observed:old[r.i]}));
 check("Wuxing Dayi explanatory cross-layer selection reproduces all five",source.every(r=>r.computed===r.observed));
 check("controller and mother distinctions",source.filter(r=>r.relation==="controller").every(r=>mod(r.src+2,5)===r.i)&&source.filter(r=>r.relation==="mother").every(r=>mod(r.src+1,5)===r.i));
 const simple=[];for(let k=0;k<5;k++)for(const stage of ["birth","adult"]){const vec=stage==="birth"?b:adult;simple.push({k,stage,matches:old.filter((v,i)=>v===vec[mod(i+k,5)]).length})}
 check("no single rotated source stage reproduces old",simple.every(r=>r.matches<5));
 const rows=[];for(const gate of gates)for(let x=0;x<12;x++){let physical=0,plate=0,both=0;const pairs=[];for(let m=0;m<12;m++)for(let h=0;h<12;h++){const T=mod(m-h+x,12),A=h===gate.b,B=T===gate.b;physical+=A;plate+=B;both+=A&&B;if(A&&B)pairs.push({m,h,T})}rows.push({season:gate.season,b:gate.b,x,physical,plate,both,pairs})}
 check("all fixed terrestrial sites have 12 vs12 vs1 common",rows.every(r=>r.physical===12&&r.plate===12&&r.both===1));
 check("joint solution month general 2b-x",rows.every(r=>r.pairs[0].m===mod(2*r.b-r.x,12)));
 const moving=gates.map(g=>({season:g.season,b:g.b,physical:12,plate:12,both:1,condition:"T(h)=m; requires m=b, independent of h"}));
 check("8640 conditional states, 60 common",rows.length*144===8640&&rows.reduce((s,r)=>s+r.both,0)===60);
 return {scope:"Textual numeric layers and hypothetical rotational coordinate discriminator only; not actual historical plate reconstruction, medical practice or proof of lineage. Five-bud intermediate attested in received gloss, not dated original.",checks,data,totals:{birth:sum("birth"),adult:sum("adult"),old:sum("old"),teeth:sum("teeth"),verse:sum("verse"),gods:sum("gods")},source,simple,rows,moving};
}
const prior=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ795_三厨经言数倍率与五方功能换位及六戊旬址实际输出_chatgpt.json","utf8"));
const gates=JSON.parse(fs.readFileSync(process.argv[3]||"原始证据/GZ796_六戊旬址可逆编码与五藏日时门控及1080反证实际输出_chatgpt.json","utf8")).gates;
console.log(JSON.stringify(experiment(prior,gates),null,2));
