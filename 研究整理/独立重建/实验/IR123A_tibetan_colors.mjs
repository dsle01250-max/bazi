// IR123A. Modern Tibetan year formula Janson eq.93, standard Lo Shu, historical color-only readout.
// No fit to manuscript colors. ? = withheld pale/ambiguous color.
const mod=(x,n)=>(x%n+n)%n,wrap=x=>mod(x-1,9)+1;
const base=[4,9,2,3,5,7,8,1,6];
const color=' 白黑蓝绿黄白红白红';
const observed=[
 {y:1696,fig:'18.12 left',colors:'白黑绿黄红红白蓝白'},
 {y:1697,fig:'18.12 right',colors:'黄白蓝绿白白红黑红'},
 {y:1782,fig:'18.13 left',colors:'白白白红黑?黄红蓝'},
 {y:1783,fig:'18.13 right',colors:'?黄红白白蓝?白黑'}
];
const lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
const center=y=>wrap(2-y);
const predict=(y,model)=>base.map(v=>model==='static'?v:wrap(v+(model==='oppositeDirection'?center(1696)+y-1696:center(y))-5));
const rows=observed.map(r=>{
 const models={};
 for(const k of ['yearDescending','static','oppositeDirection']){
  const grid=predict(r.y,k),pred=grid.map(x=>color[x]).join('');
  const checked=[...r.colors].map((c,i)=>c==='?'?null:c===pred[i]);
  models[k]={grid,pred,checked:checked.filter(x=>x!==null).length,match:checked.filter(x=>x===true).length,lineSums:lines.map(a=>a.reduce((t,i)=>t+grid[i],0))};
 }
 return {...r,center:center(r.y),models};
});
const score={};for(const k of ['yearDescending','static','oppositeDirection'])score[k]={checked:rows.reduce((t,r)=>t+r.models[k].checked,0),match:rows.reduce((t,r)=>t+r.models[k].match,0)};
const out={scope:'Historical manuscript reproductions in Kapstein figs18.12/13; color read only, assumed caption order left earlier right later; modern Janson year formula; no digit claim or source transmission proof',base,rows,score};
if(score.yearDescending.checked!==33||score.yearDescending.match!==33)throw Error('regression');
console.log(JSON.stringify(out,null,2));
