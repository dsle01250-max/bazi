import {readFileSync} from "node:fs";
function run(old,cal){
const names=[
"黃鍾 包育 含微 帝德 廣運 下濟 剋終 執始 握鑒 持樞 黃中 通聖 潛升 殷普 景盛 滋萌 光被 咸亨 迺文 廼聖 微陽 分動 生氣 雲繁 鬱湮 升引 屯結 開元 質未 僾昧 逋建 玄中 玉燭 調風",
"大呂 荄動 始贊 大有 坤元 輔時 匡弼 分否 又繁 唯微 棄望 庶幾 執義 秉強 陵隂 侶陽 識沈 緝熙 知道 適時 權變 少出 阿衡 同雲 承明 善述 休光",
"太蔟 未知 其已 義建 亭毒 條風 湊始 時息 達生 匏奏 初角 少陽 柔橈 商音 屈齊 扶弱 承齊 動植 咸擢 兼山 止速 隨期 龍躍 勾芒 調序 青要 結蕚 延敷 刑晉 辨秩 東作 贊揚 顯滯 俶落",
"夾鍾 明庶 協侶 隂贊 風從 布政 萬化 開時 震德 乘條 芬芳 散朗 淑氣 風馳 佚喜 ⿱黨 四隙 種生 恣性 逍遙 仁威 爭南 旭旦 晨朝 生遂 羣分 絜新",
"姑洗 南授 懷來 考神 方顯 擕角 洗陳 變虞 擢頴 嘉氣 始升 卿雲 媚嶺 疏道 路時 日旅 實沈 炎風 首節 柔條 方結 刑始 方齊 物華 革荑 茂實 登明 壯進 依行 少選 道從 朱黻 揚庭 含貞",
"中呂 朱明 啓運 景風 初緩 羽物 斯奮 南中 離春 率農 有程 南訛 敬致 相趣 內貞 朱草 含輝 屈軼 曜疇 已氣 清和 物應 戒麰 荒落 貞軫 天庭 祚周",
"蕤賔 南事 謐靜 則選 布蕚 滿羸 潛動 盛變 賔安 懷逺 聲暨 軌同 海水 息沴 離躬 安壯 崇明 逺眺 升中 鳳翥 朝陽 制時 瑞通 鶉火 又次 髙燄 其煌",
"林鍾 謙侍 崇德 循道 方壯 隂升 靡慝 去滅 華銷 朋慶 雲布 均任 仰成 寛中 安度 徳均 無蹇 禮溢 智深 任肅 純恪 歸嘉 美音 溫風 候節 蓂華 繡嶺 物無 否與 景口 曜井 日煥 重輪 財華",
"夷則 升商 清爽 氣精 隂德 白藏 御敘 鮮刑 貞剋 金天 劉獮 㑹道 歸仁 隂侶 去南 陽消 柔辛 延乙 和庚 靡卉 荑晉 分積 孔脩 九德 咸藎 僉惟 俾乂",
"南呂 白呂 捐秀 敦實 素風 勁物 酋稔 結躬 肥遯 羸中 晟隂 抗節 威逺 有截 歸期 中德 王猷 允塞 蓐收 撙轡 搖落 未卬 質隨 分滿 道心 貞堅 蓄止 歸藏 夷汙 均義 悅使 亡勞 九有 光賁",
"無射 思沖 懷謙 恭儉 休老 恤農 銷祥 閉奄 降婁 藏邃 日在 旋春 閹藏 明奎 鄰齊 軌衆 大蓄 嗇歛 下濟 息肩 無邊 期保 延年 秋深 野色 玄月 澄天",
"應鍾 分焉 祖微 據始 功成 乂定 靜謐 遲內 無為 而乂 姑射 凝晦 動寂 應徵 未育 萬機 萬壽 無疆 地久 天長 脩復 遲時 方制 無休 九野 八荒 億兆 安運"].map(s=>s.split(" "));
const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
const ds=old.terminal.divisions;ok("12 count",names.every((x,i)=>x.length===ds[i].count));
let i=0;const table=names.flatMap((a,m)=>a.map((name,pos)=>({m,pos,name,g:old.terminal.order[i++]})));
const byG=table.slice().sort((a,b)=>a.g-b.g),norm=x=>x.replace(/[鍾鐘]/g,"鐘").replace(/隂/g,"陰").replace(/賔/g,"賓");
const anchors=ds.flatMap((d,m)=>d.old.map(x=>({g:x.g,m,pos:x.pos,old:x.name,received:names[m][x.pos],equal:norm(x.name)===norm(names[m][x.pos])})));
ok("60 anchors",anchors.length===60);ok("edge explicit",byG[358].name==="壯進"&&byG[359].name==="安運"&&byG[52].name==="依行"&&byG[53].name==="包育");
const variants=anchors.filter(x=>!x.equal);
const lens={usual:old.baseline.lastLength*9,terminal:old.terminal.lastLength*9,prev:old.terminal.lastLength*1.5*9};ok("independent interval",lens.terminal>4.4&&lens.terminal<4.5&&lens.usual>8.9);
const Y=cal.constants.year,L=Y/12, seasonIndex={春:1,夏:4,秋:7,冬:10};
const rows=cal.rows.map(x=>{let m=seasonIndex[x.season],endm=(m+3)%12;
const end=x.end.day+x.end.hour/24,start=x.native.day+x.native.hour/24,origin=end-L/2;
const edges=[];for(let k=-1;k<=1;k++){let n=ds[(endm+k+12)%12].count;for(let j=0;j<=n;j++)edges.push({t:origin+k*L+j*L/n,m:(endm+k+12)%12,j,n})}
const nearest=t=>{let a=edges.reduce((best,e)=>Math.abs(e.t-t)<Math.abs(best.t-t)?e:best);return {...a,delta:a.t-t,civil:Math.floor(a.t)-Math.floor(t)}};
const a=nearest(start),b=nearest(end);const unique=[...new Set(edges.filter(e=>e.t>=start&&e.t<end).map(e=>e.t.toFixed(8)))].length;
return {year:x.year,season:x.season,origin,start,end,startName:x.native.pillar,endName:x.end.pillar,a,b,boundaryCountFloat:unique,back18:nearest(end-18)}});
const stats={startExact:rows.filter(x=>Math.abs(x.a.delta)<1e-8).length,endExact:rows.filter(x=>Math.abs(x.b.delta)<1e-8).length,startCivil:rows.filter(x=>x.a.civil===0).length,endCivil:rows.filter(x=>x.b.civil===0).length,startAbs:[Math.min(...rows.map(x=>Math.abs(x.a.delta))),Math.max(...rows.map(x=>Math.abs(x.a.delta)))],endAbs:[Math.min(...rows.map(x=>Math.abs(x.b.delta))),Math.max(...rows.map(x=>Math.abs(x.b.delta)))]};
ok("240 frozen seasons",rows.length===240);ok("native duration",rows.every(x=>Math.abs(x.end-x.start-Y/20)<1e-8));
ok("45 literal normalized",variants.length===15);ok("start exact none end even only",stats.startExact===0&&stats.endExact===120);
return {scope:"Sui Siku table transcription, manually segmented; unknown glyph kept. GZ744 conditional order assigned, not independent 360-name verification. Ji-yuan Song mean solar year cross-era diagnostic: preceding principal qi inferred from saved end minus L/2, hence even subdivisions end match structurally; not historical Liang almanac. Float nearest boundaries and civil floor.",checks,table,anchors,variants,lens,sourceExamples:[{m:0,days:31,n:34,each:31/34},{m:1,days:30,n:27,each:30/27}],Y,L,rows,stats,named:rows.filter(x=>x.year===1106)};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(read("原始证据/GZ744_六十律驻留不可识别与沈重三百六十律终律边界实际输出_chatgpt.json"),read("原始证据/GZ694_纪元具名积年土王与人元三种日界接口实际输出_chatgpt.json")),null,2));
