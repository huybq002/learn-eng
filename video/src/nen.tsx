/* Phông quán cà phê tĩnh: xuất một lần ra PNG rồi làm mờ bằng scripts/nen.py */
import React from 'react';
import {AbsoluteFill,Composition,registerRoot} from 'remotion';
import {Cafe,Plant,Table,Cup} from './props';import {Char,Look} from './char';
const A:Look={skin:'#c98d63',sh:'#ad744d',hair:'#241a18',style:'short',top:'#4f6d8c',topD:'#3e5873',legs:'#333',legsD:'#222',shoe:'#222'};
const B:Look={skin:'#f1c9a8',sh:'#d8a985',hair:'#b5793c',style:'bun',top:'#b5654a',topD:'#96503a',legs:'#333',legsD:'#222',shoe:'#222'};
const N=()=><AbsoluteFill><svg viewBox="-900 -300 3900 2050" width="3900" height="2050"><defs><linearGradient id="sun" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff3c4" stopOpacity=".55"/><stop offset="1" stopColor="#fff3c4" stopOpacity="0"/></linearGradient></defs>
<Cafe t={1}/><Plant x={-200} y={820} s={1.05} t={0}/><Plant x={2060} y={820} s={1.1} t={2}/>
{[[-620,A],[1980+500,B]].map(([x,l]:any,i)=><g key={i}><Char x={x} y={1210} s={.6} look={l} t={.5+i} seed={i} expr="happy" legs={false}/><Table x={x} y={870} w={230} h={260}/><Cup x={x+90} y={835} s={.7} t={i}/></g>)}
{[60,-700,2150].map(q=><path key={q} d={`M${q} 90 H${q+600} L${q+1250} 1500 H${q+350}Z`} fill="url(#sun)"/>)}</svg></AbsoluteFill>;
registerRoot(()=><Composition id="nen" component={N} durationInFrames={1} fps={30} width={3900} height={2050}/>);
