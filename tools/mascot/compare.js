// Render two SVGs side by side + exploded view of part groups.
// Usage: node compare.js original.svg rive.svg compare.png exploded.png
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [a,b,out,out2]=process.argv.slice(2);
const A=fs.readFileSync(a,'utf8'),B=fs.readFileSync(b,'utf8');
const html=`<body style="margin:0;background:#FFEB7A;display:flex;gap:20px;padding:20px">
<div><p>원본(.ai)</p>${A}</div><div><p>Rive용 SVG</p>${B}</div></body>`;
const br=await chromium.launch();const p=await br.newPage({viewport:{width:1260,height:960}});
await p.setContent(html);await p.screenshot({path:out});
// exploded view: shift each part group
await p.evaluate(()=>{const svg=document.querySelectorAll('svg')[1];
 const off={foot_left:[-40,40],foot_right:[40,40],head_body:[0,0],body_detail:[0,30],string:[-60,10],head:[0,-40],clock:[90,30],wing_left:[-90,40],wing_right:[150,40]};
 for(const [id,[x,y]] of Object.entries(off)){const g=svg.querySelector('#'+id);g.setAttribute('transform',`translate(${x} ${y})`);}
 svg.setAttribute('viewBox','-120 -80 860 1000');});
await p.screenshot({path:out2});await br.close();})();
