const base={hz:'22,36,52',ha:0.36,hEnd:780,cx:540,cy:0,w:330,hx:540,hy:750,parX:0.5,parY:0.8,parS:0,tf:'',lift:0,labMode:'all',hl:'none',detOp:1,stag:0.13,
 t:{ext:[0.95,2.15],inn:[1.75,2.75],det:[2.35,3.1],lab:[2.8,3.3],area:[2.3,2.7]},specY:1378,cap:false,count:false};
base.cy=750-38-330*1410/960/2;
const OPTS={A:{...base},B:{...base,labMode:'hl',hl:'fill'},
 C:{...base,ha:0.32,hEnd:760,cx:540,cy:430,w:640,parX:0.6,parY:0.8,parS:0.45,tf:'rotateX(46deg) rotateZ(12deg)',lift:-50,labMode:'hl',hl:'trace',detOp:0.85,
   t:{ext:[0.95,2.45],inn:[1.95,2.95],det:[2.6,3.3],lab:[3.0,3.5],area:[0.95,1.25]},specY:1352,cap:true,count:true}};
