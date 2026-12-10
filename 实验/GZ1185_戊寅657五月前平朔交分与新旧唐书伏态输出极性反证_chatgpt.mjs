import {readFileSync} from 'node:fs';
function run(x){
const m=2033095n+6n,D=13006n,A=m*384075n,d=A/D,f=A%D,C=127412058n,P=10854942n,H=63706029n,lim=5427471n,outer=67607829n,unit=390180n;
const raw=m*P%C,t=Number(d-60038543n)+Number(f)/Number(D)-8873/9464,q=15+2068.125/9464;
const i=Math.floor(t/q),gasAge=t-i*q,L=28968n,an0=d*L%798200n,anNum=an0*D+f*L,anDay=anNum/(L*D),rNum=anNum-anDay*L*D;
const lunar=Number(34491936n*D+156n*rNum)/Number((8689n-676n)*D),gas=1403-Math.round(555*Math.floor(gasAge)/15);
const total=Number(f)+gas+lunar,carry=Math.floor(total/13006),frac=total%13006/13006;
const adj=BigInt(76100-1650*Math.floor(t-8*q))*10n;
const near=z=>Number((z%H)<H-(z%H)?z%H:H-(z%H))/Number(unit);
const suppression=z=>z<=lim||z>=outer; // positive correction window only
const Mars=x.rows.find(r=>r.name==="火"),Venus=x.rows.find(r=>r.name==="金"),wood=x.rows.find(r=>r.name==="木"),earth=x.rows.find(r=>r.name==="土");
const marsAge=t-Mars.corrected,marsGap=Mars.nextCorrected-t,venusAge=t-Venus.corrected,venusGap=Venus.nextCorrected-t;
const marsGate=marsAge>Mars.maxVisible+2&&marsGap>40;const venusGate=venusAge>Venus.maxVisible+2?"TRUE_CONDITIONAL":"UNKNOWN";
const branches=[{mode:"none",z:raw},{mode:"half",z:raw+adj/2n},{mode:"full",z:raw+adj}].map(b=>({mode:b.mode,crossUnits:Number(b.z)/10,nearNodeHalfHours:near(b.z),positiveCorrectionSuppressionWindow:suppression(raw),terminalThreeShi:near(b.z)<=3}));
const synthetic=unit/2n; // half of one new-text 交时; outer path
const test={crossIdentity:C+P===36n*384075n*10n,halfCycle:H*2n===C,nearestMeanMoon:m===2033101n,gasIndex:i===9,lunarIndex:anDay===18n,moonCarry:carry===1,marsGate,marsGateMargin:marsGap>48,venusUnresolved:venusGate==="UNKNOWN",woodHold:t-wood.corrected>=114&&t-wood.corrected<140,earthHold:t-earth.corrected>=221&&t-earth.corrected<258,positiveGateInactive:!suppression(raw),terminalInactive:branches.every(b=>!b.terminalThreeShi),syntheticNear:near(synthetic)===.5,syntheticSuppress:suppression(synthetic)};
if(!Object.values(test).every(Boolean))throw Error(JSON.stringify(test));
return {scope:"fixed nearest mean new moon selected before crossing evaluation; Wuyin new-text conditional read; time units 3日法 per 交时, not modern hours; alternate zero/half/full positive gas corrections rather than resolve ambiguous 盈二时; no total eclipse prediction",m:String(m),meanAccumDay:String(d),meanRemainder:String(f),meanJdn:1961014+Number(d-60038543n),t,gasIndex:i,gasAge,anomalyDayZero:Number(anDay),anomalyFraction:Number(rNum)/Number(L*D),lunarCorrection:lunar,solarCorrection:gas,conditionalConjunctionDayCarry:carry,conditionalConjunctionFraction:frac,conditionalJdn:1961014+Number(d-60038543n)+carry,rawCrossUnits:Number(raw)/10,gasCrossCorrection:Number(adj)/10,branches,marsAge,marsGap,marsGate,venusAge,venusGap,venusGate,woodAge:t-wood.corrected,earthAge:t-earth.corrected,synthetic:{rawCrossUnits:Number(synthetic)/10,outer:true,nearNodeHalfHours:near(synthetic),planetHidden:true,baseOuterEclipseCandidate:true,positiveCorrectionSuppressed:true,newTextTerminal:"NO_ECLIPSE",oldTextOuterTerminal:"ECLIPSE",qualification:"synthetic local witness; not historical event; comparison of terminal clauses under common abstract input, not old calendar full native run"},test};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2]||"原始证据/GZ1184_戊寅657同日五星伏留初见与交食依赖复装实际输出_chatgpt.json",'utf8'))),null,2));
