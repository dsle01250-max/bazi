// Independent arithmetic verification of stored snapshots. No ephemeris rerun.
import {readFileSync} from 'node:fs';
function verify(a){
 const rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI,wrap=x=>((x+180)%360+360)%360-180;
 const H=(d,p)=>deg(Math.acos(-Math.tan(rad(d))*Math.tan(rad(p))));
 const T=(rs,ds,rp,dp,lat,sign)=>sign*wrap(rp+sign*H(dp,lat)-rs-sign*H(ds,lat));
 const check=(x,y)=>Math.abs(x-y)<1e-8;
 const eq=l=>[deg(Math.atan2(Math.sin(rad(l))*Math.cos(rad(23.6)),Math.cos(rad(l)))),deg(Math.asin(Math.sin(rad(23.6))*Math.sin(rad(l))))];
 const checks={fourRows:a.rows.length===4,allSigns:a.rows[0].T<0&&a.rows[1].T>0&&a.rows[2].T>0&&a.rows[3].T<0,allArc:a.rows.every(x=>check(T(x.sunRA,x.sunDec,x.planetRA,x.planetDec,34.26,x.side==="eve"?1:-1),x.T)),latGrid:a.latRows.every((g,i)=>g.every(([p,t,m])=>{const x=a.rows[i+1];return check(T(x.sunRA,x.sunDec,x.planetRA,x.planetDec,p,x.side==="eve"?1:-1),t)&&check(m,4*t)})),seasonGrid:a.seasons.every(([l,t])=>check(T(...eq(l),...eq(l+12),34.26,1),t)),venusAllThresholds:a.rows[1].T>10&&a.rows[1].T>5+40/60&&a.rows[1].deltaLon>11*360/365.2563881481482,mercuryAllThresholds:a.rows[2].T<12&&a.rows[2].T<11.5&&Math.abs(a.rows[2].deltaLon)<16*360/365.2563881481482,seasonCounterexample:a.seasons[0][1]>10&&a.seasons[2][1]<10,latitudeCounterexample:a.latRows[0][0][1]-a.latRows[0][4][1]>12,dateSeparation:Math.round(a.rows[2].jd-a.rows[1].jd)===26};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));return checks
}
const data=JSON.parse(readFileSync(new URL("../原始证据/GZ1173_902金水史例与印阿见伏时间弧共同输入判别实际输出_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(verify(data.actual),null,2));
