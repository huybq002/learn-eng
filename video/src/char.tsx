import React from 'react';
export type P=[number,number];
export type Look={skin:string;sh:string;hair:string;style:'long'|'short'|'bun';top:string;topD:string;apron?:string;legs:string;legsD:string;shoe:string;band?:string;glasses?:boolean;tag?:string;wide?:number;blazer?:boolean};
export const LINH:Look={skin:'#e9b98f',sh:'#d59d72',hair:'#2b2024',style:'long',top:'#2f7572',topD:'#245c5a',apron:'#eadfc9',legs:'#36456b',legsD:'#2a3655',shoe:'#f4efe6',band:'#e2b23c',tag:'LINH'};
export const TOM:Look={skin:'#f0c6a2',sh:'#dba67e',hair:'#8a4f2a',style:'short',top:'#c8693a',topD:'#a8532b',apron:'#3c4a4f',legs:'#4a4038',legsD:'#3a322c',shoe:'#5a3d2b',tag:'TOM',wide:1.1};
export const HART:Look={skin:'#e6b591',sh:'#cf9870',hair:'#6b4430',style:'bun',top:'#8790a1',topD:'#6b7486',legs:'#3d4252',legsD:'#30343f',shoe:'#2d2a30',glasses:true,blazer:true};
const HX=0;
export const Mouth=({s}:{s:string})=>{const lip='#ad4f55',dk='#5a2028';
 const o=(w:number,h:number,teeth=true,ton=false)=><g><ellipse rx={w} ry={h} fill={dk} stroke={lip} strokeWidth="5"/>{teeth&&<path d={`M ${-w*.72} ${-h*.55} Q 0 ${-h*.95} ${w*.72} ${-h*.55} L ${w*.6} ${-h*.2} Q 0 ${-h*.4} ${-w*.6} ${-h*.2} Z`} fill="#fff"/>}{ton&&<ellipse cy={h*.55} rx={w*.5} ry={h*.3} fill="#d9777d"/>}</g>;
 const l=(d:string)=><path d={d} stroke={lip} strokeWidth="6.5" fill="none" strokeLinecap="round"/>;
 switch(s){case 'B':return o(21,7);case 'C':return o(21,13,true,true);case 'D':return o(23,21,true,true);case 'E':return o(16,14);case 'F':return o(10,10,false);case 'G':return o(19,8);case 'H':return o(20,14,true,true);case 'A':return l('M-19 0 Q0 4 19 0');
 case 'smile':return l('M-26 -5 Q0 18 26 -5');case 'grin':return <path d="M-29 -8 Q0 0 29 -8 Q20 24 0 24 Q-20 24 -29 -8Z" fill="#fff" stroke={lip} strokeWidth="5"/>;case 'sad':return l('M-20 6 Q0 -9 20 6');case 'gasp':return o(17,25,false,true);default:return l('M-18 1 Q0 3 18 1')}};
const ik=(a:P,h:P,l1:number,l2:number,dir:number):P=>{let dx=h[0]-a[0],dy=h[1]-a[1];const d=Math.min(Math.hypot(dx,dy),l1+l2-2)||1;const u=(l1*l1-l2*l2+d*d)/(2*d),v=Math.sqrt(Math.max(0,l1*l1-u*u)),L=Math.hypot(dx,dy)||1;dx/=L;dy/=L;return[a[0]+dx*u-dy*v*dir,a[1]+dy*u+dx*v*dir]};
const reach=(a:P,h:P,m:number):P=>{const d=Math.hypot(h[0]-a[0],h[1]-a[1]);return d<=m?h:[a[0]+(h[0]-a[0])/d*m,a[1]+(h[1]-a[1])/d*m]};
const Hand=({h,e,c,open,sd}:{h:P;e:P;c:Look;open:boolean;sd:number})=>{const a=Math.atan2(h[1]-e[1],h[0]-e[0])*180/Math.PI-90;return <g transform={`translate(${h[0]} ${h[1]}) rotate(${a})`}>{open?<g stroke={c.skin} strokeLinecap="round" strokeWidth="17" fill="none"><path d={`M${-13} 14 L-22 58 M-4 16 L-7 68 M6 16 L8 66 M15 14 L23 54`}/><path d={`M${sd*14} 6 L${sd*38} 28`}/><ellipse cy="12" rx="25" ry="27" fill={c.skin} stroke="none"/></g>:<g><ellipse cy="16" rx="26" ry="29" fill={c.skin}/><path d="M-8 34V22M4 36V23M15 32V22" stroke={c.sh} strokeWidth="3" strokeLinecap="round"/></g>}</g>};
export type CP={x:number;y:number;s:number;look:Look;t:number;expr?:'happy'|'neutral'|'sad'|'shock'|'focus';mouth?:string;l?:P;r?:P;openL?:boolean;openR?:boolean;walk?:number;tilt?:number;lean?:number;gaze?:P;legs?:boolean;armsFront?:boolean;hold?:React.ReactNode;seed?:number;bob?:number};
/* gốc toạ độ: giữa ngực; bàn chân ở y=+800; đỉnh đầu y=-670 */
export const Char=({x,y,s,look:c,t,expr='neutral',mouth,l=[-215,250],r=[215,250],openL=false,openR=false,walk,tilt=0,lean=0,gaze=[0,0],legs=true,hold,seed=0,bob=0}:CP)=>{
 const w=c.wide??1,br=Math.sin(t*2.1+seed)*3,tt=t+seed*1.7,bl=(tt%3.3)>3.18?.06:1,sad=expr==='sad'?1:0,sh=expr==='shock'?1:0,foc=expr==='focus'?1:0;
 const hd=tilt+Math.sin(tt*1.3)*1.1,lag=Math.sin(tt*1.3-.5)*1.8-lean*.6;
 const SL:P=[-158*w,-138],SR:P=[158*w,-138];const L=reach(SL,l,372),R=reach(SR,r,372);const pick=(a:P,h:P,k:number)=>{const p=ik(a,h,188,188,1),q=ik(a,h,188,188,-1),f=(e:P)=>e[0]*k+e[1]*1.1;return f(p)>f(q)?p:q};const eL=pick(SL,L,-1),eR=pick(SR,R,1);
 const arm=(a:P,e:P,h:P,col:string)=><g strokeLinecap="round" strokeLinejoin="round" fill="none"><path d={`M${a} L${e} L${h}`} stroke={col} strokeWidth="66"/><path d={`M${e} L${h}`} stroke={c.skin} strokeWidth="0"/></g>;
 const foot=(ph:number,sx:number)=>{if(walk===undefined)return[sx,770] as P;const a=walk+ph;return[sx*.4+Math.sin(a)*150,770-Math.max(0,Math.cos(a))*62] as P};
 const fl=foot(0,-70),fr=foot(Math.PI,70),hipL:P=[-56*w,330],hipR:P=[56*w,330];
 const leg=(h:P,f:P,col:string)=>{const k=ik(h,f,226,226,walk===undefined?-.12:-1);return <g><path d={`M${h} L${k} L${[f[0],f[1]-22]}`} stroke={col} strokeWidth="84" strokeLinecap="round" strokeLinejoin="round" fill="none"/><path d={`M${f[0]-40} ${f[1]+30} Q${f[0]-46} ${f[1]-34} ${f[0]+6} ${f[1]-32} Q${f[0]+70} ${f[1]-8} ${f[0]+(walk===undefined?56:84)} ${f[1]+30} Z`} fill={c.shoe}/><path d={`M${f[0]-42} ${f[1]+30} H${f[0]+(walk===undefined?58:86)}`} stroke={c.topD} strokeWidth="9" strokeLinecap="round"/></g>};
 return <g transform={`translate(${x} ${y}) scale(${s}) translate(0 -800)`}>
 {legs&&<ellipse cy="806" rx="190" ry="20" fill="#2b1810" opacity=".2"/>}
 {legs&&<g>{leg(hipR,fr,c.legsD)}{leg(hipL,fl,c.legs)}</g>}
 <g transform={`translate(0 ${br+bob}) rotate(${lean} 0 330)`}>
 {c.style==='long'&&<g transform={`rotate(${hd*.5+lag} 0 -470)`}><path d="M-132 -560 C-186 -380 -170 -240 -138 -120 C-60 -80 60 -80 138 -120 C170 -240 186 -380 132 -560 Z" fill={c.hair}/><path d="M-120 -330 Q-138 -220 -112 -130 M118 -330 Q138 -220 108 -128" stroke="#46343a" strokeWidth="7" fill="none" strokeLinecap="round"/></g>}
 <path d="M-45 -345 L-45 -225 Q0 -185 45 -225 L45 -345 Z" fill={c.sh}/>
 <path d={`M${-140*w} 375 C${-120*w} 200 ${-140*w} 60 ${-190*w} -120 C${-180*w} -200 -110 -215 -52 -240 Q0 -196 52 -240 C110 -215 ${180*w} -200 ${190*w} -120 C${140*w} 60 ${120*w} 200 ${140*w} 375 Z`} fill={c.top}/>
 {c.blazer?<g><path d="M-50 -238 L0 60 L50 -238 Q0 -196 -50 -238Z" fill="#f3ede4"/><path d="M-52 -240 L-92 -120 L-50 -96 L0 70 L50 -96 L92 -120 L52 -240 L0 20Z" fill={c.topD}/><circle cx="0" cy="130" r="9" fill="#4d5464"/></g>:<path d="M-60 -240 Q0 -160 60 -240 L46 -250 Q0 -202 -46 -250 Z" fill={c.topD}/>}
 {c.apron&&<g><path d="M-92 -95 L-70 -228 M92 -95 L70 -228" stroke={c.apron} strokeWidth="17"/><path d={`M-100 -98 Q0 -80 100 -98 L112 100 Q${150*w} 240 ${146*w} 430 Q0 452 ${-146*w} 430 Q${-150*w} 240 -112 100Z`} fill={c.apron}/><path d="M-112 104 Q0 122 112 104" stroke="#00000022" strokeWidth="9" fill="none"/><path d="M-70 200 H70 V300 Q0 320 -70 300Z" fill="#00000012"/></g>}
 {c.tag&&<g transform="rotate(-4 -40 -45)"><rect x="-88" y="-66" width="96" height="38" rx="7" fill="#fff"/><text x="-40" y="-38" textAnchor="middle" fontSize="24" fontFamily="BVP" fill="#33302e">{c.tag}</text></g>}
 <g transform={`rotate(${hd} 0 -330)`}>
 {c.style==='bun'&&<circle cy="-706" r="60" fill={c.hair}/>}
 {c.style==='bun'&&<path d="M-134 -430 C-160 -745 160 -745 134 -430Z" fill={c.hair}/>}
 <ellipse cx="-122" cy="-455" rx="19" ry="28" fill={c.sh}/><ellipse cx="122" cy="-455" rx="19" ry="28" fill={c.sh}/>
 <path d={c.style==='short'?"M-124 -500 C-126 -390 -104 -318 0 -300 C104 -318 126 -390 124 -500 C120 -620 -120 -620 -124 -500 Z":"M-122 -500 C-124 -400 -96 -330 0 -304 C96 -330 124 -400 122 -500 C120 -620 -120 -620 -122 -500 Z"} fill={c.skin}/>
 {[-1,1].map(k=><g key={k} transform={`translate(${k*50+gaze[0]*3} ${-468+gaze[1]*3})`}><ellipse rx={25+sh*2} ry={(18+sh*9-foc*4+(expr==="happy"?3:0))*bl} fill="#fff"/>{bl>.5&&<g transform={`translate(${gaze[0]*9} ${gaze[1]*(7+sh*3+foc*3)})`}><circle r={12.5-sh*3} fill="#3b2419"/><circle cx="4" cy="-4" r="4" fill="#fff"/></g>}
  <path d={`M-27 ${2-sh*4} Q0 ${bl<.5?8:-(21+sh*11-foc*5+(expr==="happy"?6:0))} 27 ${2-sh*4}`} stroke={c.hair} strokeWidth={c.style==='short'?5:6.5} fill="none" strokeLinecap="round"/>
  <path d={`M${k*-24} ${-36-13*sad-17*sh+foc*1} Q0 ${-48-18*sh+foc*2} ${k*28} ${-38+6*sad-12*sh}`} stroke={c.hair} strokeWidth={c.style==='short'?12:9} fill="none" strokeLinecap="round"/>
  {c.glasses&&<circle r="37" fill="#ffffff22" stroke="#43342f" strokeWidth="6"/>}</g>)}{c.glasses&&<path d="M-14 -470H14" stroke="#43342f" strokeWidth="6"/>}
 <path d={c.style==='short'?"M-4 -452 Q-22 -408 6 -406":"M-3 -446 Q-14 -414 4 -412"} transform={`translate(${gaze[0]*3} ${gaze[1]*3})`} stroke={c.sh} strokeWidth="6" fill="none" strokeLinecap="round"/>
 {[-76,76].map(q=><ellipse key={q} cx={q} cy="-416" rx="23" ry="13" fill="#e58d78" opacity=".38"/>)}
 <g transform={`translate(${gaze[0]*3} ${-366+gaze[1]*2})`}><Mouth s={mouth??({happy:'smile',neutral:'X',sad:'sad',shock:'gasp',focus:'A'} as any)[expr]}/></g>
 {c.style==='long'&&<path d="M-128 -440 C-150 -650 -60 -680 10 -672 C110 -668 146 -590 128 -440 C116 -520 92 -566 30 -592 C-20 -560 -100 -550 -128 -440 Z" fill={c.hair}/>}
 {c.style==='bun'&&<path d="M-130 -450 C-156 -745 156 -745 130 -450 C122 -520 70 -548 10 -560 C-60 -552 -118 -520 -130 -450Z" fill={c.hair}/>}
 {c.style==='short'&&<path d="M-130 -455 C-152 -600 -112 -676 -20 -672 C30 -700 150 -668 132 -455 L116 -470 C118 -530 100 -556 84 -574 C30 -556 -50 -560 -92 -590 C-112 -560 -116 -520 -114 -470Z" fill={c.hair}/>}
 {c.band&&<path d="M-116 -568 C-70 -640 60 -650 114 -572" stroke={c.band} strokeWidth="15" fill="none" strokeLinecap="round"/>}
 </g>
 {arm(SL,eL,L,c.topD)}{arm(SR,eR,R,c.topD)}{hold}<Hand h={L} e={eL} c={c} open={openL} sd={1}/><Hand h={R} e={eR} c={c} open={openR} sd={-1}/>
 </g></g>};
