// 12-slide deck from charts/deck_data.json. Run: PPTX_SKILL=<pptx skill dir> node build_deck.js
const path=require("path"),fs=require("fs"),pptxgen=require("pptxgenjs");
const {applyTheme}=require(process.env.PPTX_SKILL+"/scripts/apply_theme.js");
const D=JSON.parse(fs.readFileSync(path.join(__dirname,"charts","deck_data.json"),"utf8")),F=D.F,m=D.m;
const OUT=path.join(__dirname,"..","03_deliverables","Orsted_Strategy_Executive_Deck.pptx");
const X={dk1:"191919",lt1:"FFFFFF",dk2:"08090B",lt2:"F5F5F4",accent1:"B45309",accent2:"A8A29E",accent3:"FFC900",accent4:"D97706",accent5:"78350F",accent6:"666666",hlink:"92400E",folHlink:"78350F"};
const pres=new pptxgen();pres.layout="LAYOUT_WIDE";pres.theme={headFontFace:"Arial",bodyFontFace:"Arial"};
pres.title="Ørsted: Energy Transition and Corporate Strategy";pres.author="Dinesh Navaneethan";
const W=13.333,M=.6,A="Arial",pc=(x,k=0)=>(x*100).toFixed(k)+"%";
pres.defineSlideMaster({title:"DARK",background:{color:X.dk2},objects:[
 {placeholder:{options:{name:"title",type:"title",x:M,y:2,w:11,h:2.1,fontSize:44,bold:true,color:"F5F3EF",fontFace:A,valign:"top",align:"left",margin:0},text:""}},
 {placeholder:{options:{name:"body",type:"body",x:M,y:4.25,w:10.5,h:.9,fontSize:20,color:"C9C6BF",fontFace:A,align:"left",margin:0},text:""}}]});
pres.defineSlideMaster({title:"CONTENT",background:{color:X.lt1},objects:[
 {placeholder:{options:{name:"title",type:"title",x:M,y:.45,w:W-2*M,h:1.05,fontSize:28,bold:true,color:X.dk2,fontFace:A,valign:"top",align:"left",margin:0},text:""}},
 {text:{text:"Ørsted: Energy Transition and Corporate Strategy",options:{x:M,y:7.06,w:8,h:.28,fontSize:10,fontFace:A,color:"757575",margin:0}}}],
 slideNumber:{x:W-M-.5,y:7.06,w:.5,h:.28,fontSize:10,fontFace:A,color:"757575",align:"right"}});
function slide(t,src,notes){const s=pres.addSlide({masterName:"CONTENT"});s.addText(t,{placeholder:"title"});
 if(src)s.addText(src,{x:M,y:6.68,w:W-2*M,h:.32,fontSize:11,fontFace:A,color:"757575",margin:0});if(notes)s.addNotes(notes);return s;}
const tx=(s,t,x,y,w,h,o={})=>s.addText(t,Object.assign({x,y,w,h,fontSize:16,fontFace:A,color:X.dk1,margin:0,valign:"top"},o));
const bl=(s,arr,x,y,w,h,o={})=>tx(s,arr.map((t,i)=>({text:t,options:{bullet:{indent:14},breakLine:i<arr.length-1}})),x,y,w,h,Object.assign({paraSpaceAfter:9},o));
const card=(s,x,y,w,h,c=X.lt2)=>s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w,h,fill:{color:c},line:{type:"none"},rectRadius:.08});
const stat=(s,big,lab,x,y,w,c=X.accent1)=>{tx(s,big,x,y,w,.7,{fontSize:36,bold:true,color:c});tx(s,lab,x,y+.75,w,.8,{fontSize:16});};
const bar=o=>Object.assign({barDir:"bar",catAxisLabelFontSize:13,catAxisLabelFontFace:A,catAxisLabelColor:"444444",valAxisHidden:true,valGridLine:{style:"none"},catAxisLineShow:false,showValue:true,dataLabelPosition:"outEnd",dataLabelFontSize:13,dataLabelFontFace:A,dataLabelColor:X.dk1,showLegend:false,barGapWidthPct:45,catAxisOrientation:"maxMin",valAxisMinVal:0},o);
const cell=(t,o={})=>({text:String(t),options:Object.assign({fontSize:13,fontFace:A,color:X.dk1,valign:"middle",border:[{type:"none"},{type:"none"},{type:"solid",pt:.75,color:"E0E0E0"},{type:"none"}],margin:[3,5,3,5]},o)});
const hd=t=>cell(t,{bold:true,border:[{type:"none"},{type:"none"},{type:"solid",pt:1.25,color:X.dk2},{type:"none"}]});
const tbl=(s,rows,x,y,w,colW,rowH)=>s.addTable([rows[0].map((h,j)=>{const b=rows[1][j],c=hd(h);if(b&&b.options&&b.options.align)c.options.align=b.options.align;return c;}),...rows.slice(1).map(r=>r.map((c,j)=>typeof c==="object"?c:cell(c,{bold:j===0})))],{x,y,w,colW,rowH});
let s;
// 1
s=pres.addSlide({masterName:"DARK"});s.addText("Ørsted: Energy Transition and Corporate Strategy",{placeholder:"title"});s.addText("Strengthening Competitive Position in the Global Renewable Energy Market",{placeholder:"body"});
tx(s,"Prepared by Dinesh Navaneethan",M,6.5,9,.35,{fontSize:14,color:"A8A29E"});
s.addNotes("Independent portfolio project from public information. Not commissioned by or affiliated with Ørsted; nothing implies Ørsted has adopted any recommendation. Not investment advice. Labels: F company fact, X independent, A analysis, R recommendation, S scenario.");
// 2
s=slide("Ørsted should run its fleet harder first and build selectively second","Independent analysis of public information. Nothing here implies Ørsted has adopted any recommendation.","Answer first. The test surprised me: operate and return beat selective build, but has no growth after 2030, so the two are joined.");
[["Situation",["Balance sheet repaired: net debt down from DKK 83bn to 38bn [F]","Liquidity above DKK 105bn [F]"]],["Problem",["Building programme ends around 2027/28 [F]","Auction wins pay nothing until about 2032 [A]","Return on capital 7.4%, target about 11% [F]"]],["Answer",["Finish and run the fleet better","Bridge with US onshore, capped","Build only through five gates","Return cash if nothing passes by 2029"]]].forEach(([h,b],i)=>{const x=M+i*4.1;card(s,x,1.75,3.9,4.5,i===2?"FDF3E1":X.lt2);tx(s,h,x+.3,2.0,3.3,.45,{fontSize:20,bold:true,color:i===2?X.accent1:X.dk2});bl(s,b,x+.3,2.65,3.35,3.4,{fontSize:18,paraSpaceAfter:12});});
// 3
s=slide("The crisis is over: the balance sheet is repaired and projects are on track","Sources: Ørsted interim report and Q3 call, November 2026 [F].");
[["37%","cash flow to net debt, against a 30% floor"],["+19%","EBITDA growth, first nine months of 2026"],["1.6 GW","of new offshore wind commissioned since August"],["60%","of Sunrise Wind built; due in the second half of 2027"]].forEach(([a,b],i)=>stat(s,a,b,M+(i%2)*3.3,1.9+Math.floor(i/2)*2.1,3));
card(s,7.5,1.75,5.23,4.5);tx(s,"Old problems, checked again",7.8,2,4.7,.4,{fontSize:20,bold:true});bl(s,["US stop-work orders: Revolution Wind now running [F]","Hornsea 4: back in development, though its auction may slip [F, X]","US onshore sale: reportedly dropped [X]","US write-downs: still happening, DKK 6.0bn in nine months [F]"],7.8,2.6,4.65,3.5,{fontSize:18,paraSpaceAfter:12});
// 4
s=slide("The live problem: growth and returns after 2027","Illustrative scenarios [S], not forecasts. 2027 starts at the company's floor of DKK 32bn; DKK 1bn a year of support expires.","Scenario C is the upper end because US tax credits fall away.");
s.addChart(pres.charts.LINE,[{name:"A. No new investment",labels:D.years.map(String),values:m.gA},{name:"B. Auction wins only",labels:D.years.map(String),values:m.gB},{name:"C. Operate, bridge, build",labels:D.years.map(String),values:m.gC}],{x:M,y:1.6,w:7.6,h:4.9,chartColors:[X.accent2,"57534E",X.accent1],lineSize:3,lineDataSymbol:"none",valAxisMinVal:28,valAxisMaxVal:40,valAxisMajorUnit:4,valAxisLabelFontSize:13,valAxisLabelFontFace:A,catAxisLabelFontSize:13,catAxisLabelFontFace:A,valGridLine:{color:"E6E6E6",size:.75},showLegend:true,legendPos:"b",legendFontSize:13,legendFontFace:A,showTitle:true,title:"EBITDA, DKK bn",titleFontSize:13,titleFontFace:A});
stat(s,"7.4%","return on capital today; targets are about 11%, then above 13% [F]",8.8,1.8,3.9);stat(s,"DKK "+Math.round(m.impair_total)+"bn",`written off since 2023, equal to ${pc(m.impair_vs_rights)} of the 2025 rights issue [A]`,8.8,3.4,3.9);stat(s,"15 GW+","of auctions within a year, none earning before about 2032 [F, A]",8.8,5.0,3.9);
// 5
s=slide("Developers are squeezed: governments set the price, suppliers set the cost","Sources: UK DESNZ, Danish climate ministry, Ørsted [X, F]. Strength ratings are the author's [A].");
tbl(s,[["Force","Strength","What we see"],["Rivalry","High","Five bids for one Danish site; RWE won 6.9 of 8.2 GW in the UK"],["Buyer power","High","Governments set price caps, dates and volumes"],["Supplier power","High","All six Ørsted projects use one turbine maker"],["New entrants","Low to medium","Skill and capital are barriers, but state-backed bidders clear them"],["Substitutes","Medium","Onshore wind, solar and gas compete for support"]],M,1.7,7.6,[1.8,1.5,4.3],.62);
card(s,8.6,1.7,4.13,4.6,"FDF3E1");tx(s,"What helps and hurts",8.9,1.95,3.6,.4,{fontSize:20,bold:true,color:X.accent1});bl(s,["Helps: Europe is moving to fixed-price contracts (CfDs)","Hurts: the UK may pause its 2027 auction","Hurts: US discount rates up 1.25 points in nine months","Open: US tax credits and tariffs"],8.9,2.55,3.6,3.6,{fontSize:18,paraSpaceAfter:12});
// 6
s=slide("Rivals can wait for a fair price; Ørsted has no second business to lean on","Scores 1–5 are the author's judgement [A]; reasons in the workbook. Iberdrola rests on press summaries.","RWE: 5 GW net offshore growth with 2bn euros of its own money. SSE: 80% of its 33bn pound plan in networks.");
const ps=Object.keys(D.peers);tbl(s,[["",...ps],...D.dims.map((t,k)=>[t,...ps.map(p=>cell(D.peers[p][k],{align:"center",bold:D.peers[p][k]<=2,color:D.peers[p][k]<=2?X.accent1:X.dk1}))]),["Average",...ps.map(p=>cell((D.peers[p].reduce((a,b)=>a+b)/5).toFixed(1),{bold:true,align:"center"}))]],M,1.7,7.4,[2.6,1.2,1.2,1.2,1.2],.58);
bl(s,["RWE adds 5 GW of offshore wind with €2bn of its own money [F]","SSE puts 80% of a £33bn plan into networks [F]","Ørsted leads on building skill, trails on funding and spread of earnings [A]","Lesson: better deals, not more engineering"],8.4,1.8,4.3,4.3,{fontSize:18,paraSpaceAfter:14});
// 7
s=slide("Compete where the contract shares the risk, not where the market is biggest","Author's judgement [A, R]. Confidence is lowest for the Netherlands.");
tbl(s,[["Market","Stance","Why"],...D.markets.map(x=>[x[0],cell(x[6],{bold:true,color:/^(Bid|Build|Grow)/.test(x[6])?X.accent1:"57534E"}),x[7]])],M,1.6,W-2*M,[2,2.6,7.53],.52);
// 8
s=slide("At recent auction prices, an average new wind farm falls short","Illustrative [S]: generic UK wind farm, government cost data, before tax and debt, after inflation. Not an Ørsted project.","Cross-check: the model returns about 9.1% at the government's own levelised cost, against its 8.9% hurdle.");
const lab=["Low cost and more wind","Low construction cost","More wind","Base: UK AR7 price","One-year delay","High construction cost","Cost +15%, delay, less wind","Price not indexed"];
s.addChart(pres.charts.BAR,[{name:"Return",labels:lab,values:D.cases.map(c=>c[1])}],bar({x:M,y:1.55,w:7.4,h:5,chartColors:lab.map((_,i)=>i===3?X.accent1:X.accent2),dataLabelFormatCode:"0.0%",valAxisMaxVal:.11}));
stat(s,"7.3–10.6%","UK government's hurdle range for offshore wind [X]",8.6,1.8,4.1,X.dk2);stat(s,pc(m.irr_base,1),"base-case return at £91.20 per MWh",8.6,3.35,4.1);tx(s,"Inflation cover matters most. The same price without it returns "+pc(m.irr["Same price, not inflation-indexed (2% inflation)"],1)+".",8.6,4.95,4.1,1.2,{fontSize:18,bold:true});
// 9
s=slide("Ownership share decides how much Ørsted can build","Illustrative [S]: 2028–30, keeping cash flow at 30% of net debt or better. Ørsted says it plans by value, not by this ratio.");
s.addChart(pres.charts.BAR,[{name:"Base",labels:["Own 100%","Own 50%","Own 25%"],values:[m.fund.gw100,m.fund.gw50,m.fund.gw25]},{name:"Cash flow 15% lower",labels:["Own 100%","Own 50%","Own 25%"],values:[m.fund_low.gw100,m.fund_low.gw50,m.fund_low.gw25]}],bar({x:M,y:1.55,w:7.6,h:4.9,chartColors:[X.accent1,X.accent2],dataLabelFormatCode:'0.0" GW"',valAxisMaxVal:13,showLegend:true,legendPos:"b",legendFontSize:13,legendFontFace:A}));
bl(s,["More than 15 GW is on offer; alone, Ørsted could fund about "+m.fund.gw100.toFixed(1)+" GW","A partner for half doubles that","If cash flow dips 15%, capacity nearly halves","So: sign the partner before committing, not after"],8.6,1.9,4.1,4.3,{fontSize:18,paraSpaceAfter:14});
// 10
s=slide("The surprise: operating the fleet beats new building, but neither is enough alone","Scores and weights are the author's [A]. “First in” is the share of 10,000 random weightings.","My starting hypothesis was selective build. It ranked second. O4 wins five of six weight sets.");
const ord=[...D.options].sort((a,b)=>D.sc[b[0]]-D.sc[a[0]]);const sh=["2028–30","After 2030","Return","Risk","Credit","Skill","Practical"];
tbl(s,[["Option",...sh,"Score","First in"],...ord.map((o,i)=>[cell(o[1],{bold:i<2}),...o[2].map(v=>cell(v,{align:"center",bold:v===1,color:v===1?X.accent1:X.dk1})),cell(D.sc[o[0]].toFixed(2),{bold:true,align:"center"}),cell(pc(D.mc[o[0]]),{align:"center"})])],M,1.7,W-2*M,[3.4,...Array(7).fill(1.04),.78,.67].map(v=>v*12.13/(3.4+7.28+.78+.67)),.58);
tx(s,[{text:"Operate and return ",options:{bold:true,color:X.accent1}},{text:"has no growth after 2030. "},{text:"Selective build ",options:{bold:true,color:X.accent1}},{text:"earns nothing in 2028–30. They fail in opposite periods, so use them in sequence."}],M,5.4,W-2*M,1,{fontSize:20});
// 11
s=slide("Recommendation: finish, operate, bridge, then build through five gates","Recommendation [R]. Thresholds are illustrative [S].");
[["1. Finish","Sunrise, Baltica 2, Hornsea 3. No new US offshore"],["2. Operate","Higher availability, lower cost, longer life"],["3. Bridge","About DKK 4bn a year in US onshore, part-partnered"],["4. Select","At most one new offshore project a year"],["5. Return","Growing dividend; surplus back if nothing passes by 2029"]].forEach(([a,b],i)=>{const y=1.65+i*.95;card(s,M,y,4.9,.85);tx(s,a,M+.2,y,1.45,.85,{bold:true,color:X.accent1,valign:"middle"});tx(s,b,M+1.65,y,3.15,.85,{fontSize:14,valign:"middle"});});
tbl(s,[["Gate","Every new project must have"],...D.gates.map(g=>g.slice())],5.9,1.6,6.83,[1.4,5.43],.78);
// 12
s=slide("Five-year roadmap, with tests along the way","Roadmap and targets [R, S]. Company targets: ROCE about 11%, then above 13%; credit ratio above 30% [F].");
const gx=5.0,gw=7.7,col={Finish:"1F2937",Operate:X.accent1,Bridge:"F59E0B",Select:X.accent2,Build:X.accent3,Return:"78716C"};
["2027","2028","2029","2030","2031"].forEach((y,i)=>tx(s,y,gx+i*gw/5,1.45,gw/5,.3,{fontSize:13,bold:true,color:"666666"}));
D.roadmap.forEach((r,i)=>{const y=1.82+i*.36;tx(s,r[2],M,y,4.3,.3,{fontSize:13,valign:"middle"});s.addShape(pres.shapes.RECTANGLE,{x:gx+r[3]*gw/10,y:y+.03,w:(r[4]-r[3]+1)*gw/10,h:.24,fill:{color:col[r[1]]},line:{type:"none"}});});
tbl(s,[["Measure","Today","Target"],["Adjusted return on capital","7.4%","11%, then above 13%"],["Credit ratio","37%","Never below 30%"],["Offshore availability","90%","94% on mature sites"]],M,5.15,7.2,[3,1.4,2.8],.36);
tx(s,[{text:"Watch most: discipline. ",options:{bold:true,color:X.accent1}},{text:"After losing several auctions, pressure to lower the bar will be strong. The gates exist for that day."}],8.3,5.2,4.4,1.4,{fontSize:16});
pres.writeFile({fileName:OUT}).then(()=>applyTheme(OUT,{name:"Strategy",headFontFace:A,bodyFontFace:A,colors:X})).then(async()=>{const JSZip=require("jszip"),zip=await JSZip.loadAsync(fs.readFileSync(OUT));
 for(const n of Object.keys(zip.files).filter(f=>/^ppt\/theme\/.*\.xml$/.test(f)))zip.file(n,(await zip.file(n).async("string")).replace(/typeface="Times New Roman"/g,'typeface="Arial"'));
 fs.writeFileSync(OUT,await zip.generateAsync({type:"nodebuffer",compression:"DEFLATE"}));console.log("deck done");});
