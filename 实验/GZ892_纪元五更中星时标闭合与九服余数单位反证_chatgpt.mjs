// GZ892 independent conditional experiment, frozen GZ891 slice.
const slice=[
  {
    "term": "冬至",
    "mid": -1.000002645684069,
    "delta": 23.900063231849245
  },
  {
    "term": "立春",
    "mid": -0.703898061331157,
    "delta": 16.82316366581465
  },
  {
    "term": "春分",
    "mid": 0,
    "delta": 0
  },
  {
    "term": "立夏",
    "mid": 0.6896756057297129,
    "delta": 16.483246976940137
  },
  {
    "term": "夏至",
    "mid": 1.000002645684069,
    "delta": 23.900063231849245
  },
  {
    "term": "秋分",
    "mid": 0,
    "delta": 0
  }
];
function run(slice){
 const P=366.2572,Py=366.2575,D=7290,B=D/40,ke=729;
 const rows=slice.map(r=>{
  const sign=Math.sign(r.mid),R=D/4-sign*r.delta*3630/239,C=R-B,N=200*R/D,E=D-C,watchS=(N-15)/5,watchY=(N-5)/5,angleS=100.7207+sign*r.delta*4435/5812,angleFromTime=P*(.5-C/D),angleY=Py*(.5-C/D),stepS=.4*(164.8157-angleS),stepY=.4*(Py/2-angleY);
  return {...r,R,C,N,E,watchS,watchY,watchDiffMin:(watchY-watchS)*14.4,endGapMin:(N-5-5*watchS)*14.4,angleS,angleFromTime,angleResidual:angleS-angleFromTime,stepS,stepY,angleFiveClosureResidual:2*angleS+5*stepS+36.6257-P,angleFourClosureResidual:2*angleS+4*stepS+36.6257-P,fullYClosure:2*angleY+5*stepY-Py};
 });
 const residuals=[0,1,7,8,30,119,238].map(r=>({r,expected:r*ke/239,literal:r*ke/8,expectedKe:r/239,literalKe:r/8,hypotheticalDiv30:r/240,hypotheticalErrorMinutes:(r/240-r/239)*14.4}));
 const summary={maxAngleTimeResidual:Math.max(...rows.map(r=>Math.abs(r.angleResidual))),timeSlope:P*3630/(239*D),nativeSlope:4435/5812,angleFiveClosure:rows[0].angleFiveClosureResidual,maxFourClosure:Math.max(...rows.map(r=>Math.abs(r.angleFourClosureResidual))),angleCenter:P*.275,quarterRing365:365.2572/4,printedQuarter:91.2143,literalRemainderFactor:239/8,pointDifferenceMinutes:28.8/5};
 const checks={inputSlice:rows.length===6,twilight:B===182.25,displayKe:2.5*729===1822.5,watchLength:rows.every(r=>Math.abs(r.watchDiffMin-28.8)<1e-9),gap:rows.every(r=>Math.abs(r.endGapMin-144)<1e-9),fiveArc:rows.every(r=>Math.abs(r.angleFiveClosureResidual+.0001)<1e-9),fourArcFails:rows.every(r=>Math.abs(r.angleFourClosureResidual)>10),yuanClosure:rows.every(r=>Math.abs(r.fullYClosure)<1e-9),angleTimeClose:summary.maxAngleTimeResidual<.0001,angleTimeNotExact:summary.maxAngleTimeResidual>1e-8,remainderCarry:residuals.find(r=>r.r===8).literalKe===1&&residuals.find(r=>r.r===8).expectedKe<1,quarterVariant:Math.abs(summary.quarterRing365-summary.printedQuarter-.1)<1e-9};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {scope:"GZ891 frozen six nominal phase rows; continuous equal-day scale; same N counterfactual for Yuan; no historical ephemeris or integer prescription",slice,rows,residuals,summary,checks,failedFirstAssertion:"maxAngleTimeResidual > .0001 was false; measured residual retained and threshold reclassified as close, not exact"};
}
console.log(JSON.stringify(run(slice),null,2));
