import React from 'react';import {AbsoluteFill,Composition,registerRoot} from 'remotion';import {Street} from './props';
registerRoot(()=><Composition id="ngoai" component={()=><AbsoluteFill><svg viewBox="-900 -300 3900 2050" width="3900" height="2050"><Street/></svg></AbsoluteFill>} durationInFrames={1} fps={30} width={3900} height={2050}/>);
