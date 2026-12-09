function run(){
 const rows=[
 ["L:Cancer:4","arcsec",2353,1753,2353,2353,2353],["L:Cancer:11","arcsec",1118,1111,1118,1118,1111],["L:Leo:8","arcsec",2787,2787,2776,2787,2787],["L:Leo:14","arcsec",1642,1642,1642,1633,1642],["L:Libra:8","arcsec",2987,2987,2987,287,2987],["L:Aquarius:6","arcsec",2100,0,0,0,0],["B:Taurus:9","arcsec",2010,1950,2010,2010,2010],["B:Cancer:6","arcsec",1675,1675,1675,1655,1675],["B:Libra:8","arcsec",414,414,414,4014,414],["T:Leo:13","time_min",29,29,29,59,29]];
 const names=["CJOP","Arabe6040","MSC2460","HHLF"];
 const errors=rows.map(([key,unit,expected,...values])=>({key,unit,expected,values,residuals:values.map(v=>v-expected),carriers:names.filter((_,i)=>values[i]!==expected)}));
 const distances=names.map((_,i)=>names.map((__,j)=>rows.filter(r=>r[i+3]!==r[j+3]).length));
 const t=[104,107,109,91,92,85,68,40],b=[1600,1635,1675,1602,1308,1065,825,532],left=[1753,2420,2487,2549,2605,2369,1897,1111],right=[2353,2420,2487,2549,2605,2369,1897,1118];
 const pairs=left.map((l,i)=>({h:4+i,reflectedH:20-i,left:[l,b[i],t[i]],right:[right[i],b[i],t[i]],residual:[l-right[i],0,0]}));
 const matches=pairs.reduce((s,p)=>s+p.residual.filter(v=>v===0).length,0);
 const checks=[rows.length===10,errors.filter(e=>e.carriers.length===4).length===1,errors.filter(e=>e.carriers.length===2).length===1,errors.filter(e=>e.carriers.length===1).length===8,distances[0][3]===2,matches===22,pairs[0].residual[0]===-600,pairs[7].residual[0]===-7,errors[5].unit==="arcsec"&&errors[9].unit==="time_min"];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,distances,matches,errors}));
 return {scope:"Lee2025 pp468,471 printed tables; selected anomalies, not independent historical transcription",names,rows,errors,distances,pairs,matches,checks,limitations:["Cancer time and latitude pairs transcribed as equal magnitudes; no sign inference","table4 Aquarius pλ vs prose time difference conflict; figure table3 confirms Long label","HHLF Leo 8 highlighted but numerical match","no probabilistic phylogeny from selected rows","no primary raw numerical double collation"]};
}
console.log(JSON.stringify(run(),null,2));
