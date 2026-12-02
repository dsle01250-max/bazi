// GZ492, ChatGPT-Web. V8 calculations actually executed; node reproducible.
// Manual provisional Ming table; Greek inherited from GZ491.
const rows=[[90,299,147],[120,260,142],[150,155,90]];
const greek=[[90,299,155],[120,272,152],[150,163,95]];
const det=(a,b)=>a[1]*b[2]-b[1]*a[2];
console.log({rows:rows.map(([m,g,r],i)=>({m,g,r,ratio:r/g,dG:g-greek[i][1],dR:r-greek[i][2]})),pairs:[[0,1],[0,2],[1,2]].map(([i,j])=>({m:[rows[i][0],rows[j][0]],det:det(rows[i],rows[j]),errorBound:.5*(rows[i][1]+rows[i][2]+rows[j][1]+rows[j][2])+.5})),rank1Residual:90-155*147/299});
let rates=[["moon",13+10/60+35/3600,13.1763935],["X",24+22/60+53/3600+22/216000,24.381494],["M",13+3/60+54/3600,13.0649766]];
console.log(rates.map(([name,a,b])=>({name,sex:a,yuan:b,diffArcsecPerDay:(b-a)*3600,diffAfter36525:(b-a)*36525})));
let max=0,counts={};for(let w=0;w<=60;w++){let v=Math.round(w*100/60),e=v/100-w/60;max=Math.max(max,Math.abs(e));counts[e.toFixed(6)]=(counts[e.toFixed(6)]??0)+1}console.log({max,counts,maxErrorArcsec147:max*147*60});
// actual output det 4238,4125,1390; bounds424.5,346,324. Rank1 residual13.7959866221 arcmin.
// rates residual arcsec/d +.0166,+.0117333333,-.08424; hypothetical 36525d drift deg .1684208333,.1190444444,-.854685.
// weight errors -1/300 (20),0(21),+1/300(20), max correction 29.4 arcsec at R147 arcmin.
// This is a conditional rounding model, not Yuan's actual table.