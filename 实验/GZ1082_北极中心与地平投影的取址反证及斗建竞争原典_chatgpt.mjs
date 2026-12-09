function run(){
 const rad=Math.PI/180,deg=180/Math.PI,wrap=x=>((x%360)+360)%360,dist=(a,b)=>Math.abs(wrap(a-b+180)-180),bin=x=>Math.floor(wrap(x+15)/30);
 const lats=[15,25,35,45,55,65,90],rhos=[20,25,30],rows=[];
 for(const phi of lats)for(const rho of rhos){let p=phi*rad,r=rho*rad,points=[];
 for(let i=0;i<360;i++){let q=(i+.5)*rad;
 // orthographic horizontal components of a star near the north pole, phase measured from pole-to-north tangent direction
 let E=Math.sin(r)*Math.sin(q),N=Math.cos(p)*Math.cos(r)+Math.sin(p)*Math.sin(r)*Math.cos(q),U=Math.sin(p)*Math.cos(r)-Math.cos(p)*Math.sin(r)*Math.cos(q);
 let a=wrap(Math.atan2(E,N)*deg),c=wrap(Math.atan2(E,N-Math.cos(p))*deg);
 points.push({phase:i+.5,az:a,centered:c,alt:Math.asin(U)*deg,absBin:bin(a),centerBin:bin(c),poleBin:bin(i+.5)});}
 let best=key=>Math.max(...Array.from({length:12},(_,k)=>points.filter(x=>(x[key]+k)%12===x.poleBin).length));
 rows.push({phi,rho,visible:points.filter(x=>x.alt>0).length,absBins:new Set(points.map(x=>x.absBin)).size,centerBins:new Set(points.map(x=>x.centerBin)).size,absBest:best("absBin"),centerBest:best("centerBin"),centerError:Math.max(...points.map(x=>dist(x.phase,x.centered))),points});}
 const checks={grid:rows.length===21,allPolar:rows.filter(x=>x.phi===90).every(x=>x.absBest===360&&x.centerBest===360),poleBins:rows.every(x=>new Set(x.points.map(y=>y.poleBin)).size===12),midCompression:rows.filter(x=>x.phi<=55&&x.rho<=25).every(x=>x.absBins<12),midOffsetFailure:rows.filter(x=>x.phi<=55).every(x=>x.centerBest<360),centerImproves:rows.filter(x=>x.phi===35).every(x=>x.centerBest>x.absBest),visibility:rows.filter(x=>x.phi===35).every(x=>x.visible===360)};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {parameters:{lats,rhos,phase:"0.5..359.5 degrees",bin:"centered 30 degree sectors",scope:"synthetic point on fixed polar circle, no historic star or handle axis"},checks,rows};
}
console.log(JSON.stringify(run(),null,2));
