/* Ảnh bìa cho đoạn "nút đỏ" */
import React from 'react';import {AbsoluteFill,Composition,Img,registerRoot,staticFile} from 'remotion';
import './khung';import {Char,LINH,TOM} from './char';import {Machine} from './props';
const Bia=()=><AbsoluteFill><Img src={staticFile('nen1.jpg')} style={{position:'absolute',left:-900,top:-420,width:3900,height:2050}}/><AbsoluteFill style={{background:'radial-gradient(circle at 78% 62%,rgba(255,70,50,.55),transparent 55%)'}}/><svg viewBox="0 0 1920 1080" style={{position:'absolute'}}>
<Machine x={1010} y={1130} s={2.5} t={1} glow={1.6}/><Char x={490} y={1940} s={1.32} look={TOM} t={1} seed={1} expr="shock" mouth="gasp" foam={1} legs={false} l={[-215,250]} r={[215,250]}/>
<g transform="translate(1590 800) rotate(-58)"><path d="M0 120V900" stroke={LINH.topD} strokeWidth="190" strokeLinecap="round"/><ellipse cy="95" rx="96" ry="92" fill={LINH.skin}/><path d="M-30 60V-60" stroke={LINH.skin} strokeWidth="56" strokeLinecap="round"/><path d="M-30 -74V-58" stroke="#f7d9c3" strokeWidth="34" strokeLinecap="round"/><path d="M20 40V100M50 50V105" stroke={LINH.sh} strokeWidth="7" strokeLinecap="round"/></g>
<g fontFamily="BVP" textAnchor="middle" strokeLinejoin="round" style={{paintOrder:'stroke'}} stroke="#201834" strokeWidth="44"><text x="1340" y="215" fontSize="215" fill="#ff4f3d">NEVER</text><text x="1340" y="405" fontSize="165" fill="#fff">PRESS THIS!</text></g></svg></AbsoluteFill>;
registerRoot(()=><Composition id="bia-c23" component={Bia} durationInFrames={1} fps={30} width={1920} height={1080}/>);
