// CousinStuff Seal: canonical geometry and deterministic dependency-free raster/SVG export.
function buildIcons(){
 const navy=[10,27,48],gold=[237,193,62],cream=[245,230,200],colors=[navy,gold,cream],N=3,T=N*N;
 const palette=[],idx={};for(let g=0;g<=T;g++)for(let c=0;c<=T-g;c++){idx[g+","+c]=palette.length/3;for(let k=0;k<3;k++)palette.push(Math.round((navy[k]*(T-g-c)+gold[k]*g+cream[k]*c)/T));}
 function seg(x,y,ax,ay,bx,by,w){const dx=bx-ax,dy=by-ay,t=Math.max(0,Math.min(1,((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy)));return (x-ax-t*dx)**2+(y-ay-t*dy)**2<=w*w/4;}
 function arc(x,y,r,w,a){const dx=x-87,dy=y-80,rad=a*Math.PI/180,ex=r*Math.cos(rad),ey=r*Math.sin(rad),d=dx*dx+dy*dy;return (d>=(r-w/2)**2&&d<=(r+w/2)**2&&(dx<=0||Math.abs(dy)>=dx*Math.tan(rad)))||((dx-ex)**2+(Math.abs(dy)-ey)**2<=w*w/4);}
 function glyph(x,y,kind,small){
  if(arc(x,y,50,small?16:14,44))return 1;
  if(kind==="seal"){
   if(seg(x,y,68,79,82,93,small?14:12)||seg(x,y,82,93,115,60,small?14:12))return 1;
   if(!small&&arc(x,y,32,6,50))return 2;
  }else if(kind==="recipes"){
   if(seg(x,y,86,64,86,99,5)||seg(x,y,65,59,86,64,5)||seg(x,y,86,64,107,59,5)||seg(x,y,65,59,65,93,5)||seg(x,y,107,59,107,93,5)||seg(x,y,65,93,86,99,5)||seg(x,y,86,99,107,93,5))return 2;
  }else{for(const a of [67,90])for(const b of [61,84])if(x>=a&&x<=a+17&&y>=b&&y<=b+17)return 2;}
  return 0;
 }
 const be=n=>[(n>>>24)&255,(n>>>16)&255,(n>>>8)&255,n&255];
 const le16=n=>[n&255,(n>>>8)&255],le32=n=>[n&255,(n>>>8)&255,(n>>>16)&255,(n>>>24)&255];
 function crc(a){let c=0xffffffff;for(const b of a){c^=b;for(let i=0;i<8;i++)c=(c>>>1)^((c&1)?0xedb88320:0);}return (c^0xffffffff)>>>0;}
 function chunk(name,bytes){const a=[...name].map(c=>c.charCodeAt(0)).concat(Array.from(bytes));return [...be(bytes.length),...a,...be(crc(a))];}
 function deflate(raw){
  let out=[0x78,0x01],bits=0,nb=0;function write(v,n){bits|=v<<nb;nb+=n;while(nb>=8){out.push(bits&255);bits>>>=8;nb-=8;}}
  function reverse(v,n){let q=0;for(let i=0;i<n;i++)q=(q<<1)|((v>>i)&1);return q;}
  function sym(v){let code,n;if(v<144){code=48+v;n=8;}else if(v<256){code=400+v-144;n=9;}else if(v<280){code=v-256;n=7;}else{code=192+v-280;n=8;}write(reverse(code,n),n);}
  const lens=[3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258],ex=[0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0];
  write(1,1);write(1,2);
  for(let i=0;i<raw.length;){let len=0;if(i>0&&raw[i]===raw[i-1]){while(len<258&&i+len<raw.length&&raw[i+len]===raw[i-1])len++;}
   if(len>=3){let k=lens.length-1;while(lens[k]>len)k--;sym(257+k);write(len-lens[k],ex[k]);write(0,5);i+=len;}else{sym(raw[i]);i++;}}
  sym(256);if(nb)out.push(bits&255);let a=1,b=0;for(const v of raw){a=(a+v)%65521;b=(b+a)%65521;}out.push(...be(((b<<16)|a)>>>0));return out;
 }
 function png(size,kind,mask){let raw=[];const scale=mask?1:1.14,small=size<=24;for(let y=0;y<size;y++){raw.push(0);for(let x=0;x<size;x++){let g=0,c=0;for(let j=0;j<N;j++)for(let i=0;i<N;i++){const xx=80+(((x+(i+.5)/N)*160/size)-80)/scale,yy=80+(((y+(j+.5)/N)*160/size)-80)/scale,v=glyph(xx,yy,kind,small);g+=v===1?1:0;c+=v===2?1:0;}raw.push(idx[g+","+c]);}}
  return [137,80,78,71,13,10,26,10,...chunk("IHDR",[...be(size),...be(size),8,3,0,0,0]),...chunk("PLTE",palette),...chunk("IDAT",deflate(raw)),...chunk("IEND",[])];
 }
 const out={};for(const [prefix,kind] of [["icon","seal"],["recipes-shortcut","recipes"],["registry-shortcut","registry"]])for(const n of [192,512])for(const mask of [false,true])out["static/icons/"+prefix+"-"+n+(mask?"-maskable":"")+".png"]=png(n,kind,mask);
 for(const n of [16,32,48])out["static/icons/favicon-"+n+".png"]=png(n,"seal",false);
 out["static/icons/apple-touch-icon.png"]=png(180,"seal",false);
 let images=[16,32,48].map(n=>out["static/icons/favicon-"+n+".png"]),offset=6+16*images.length,head=[0,0,1,0,...le16(images.length)];for(let i=0;i<images.length;i++){let n=[16,32,48][i];head.push(n,n,0,0,...le16(1),...le16(32),...le32(images[i].length),...le32(offset));offset+=images[i].length;}out["static/favicon.ico"]=head.concat(...images);
 function arcPath(r,a){const angle=a*Math.PI/180,x=87+r*Math.cos(angle),y=r*Math.sin(angle);return `M${x.toFixed(5)} ${(80-y).toFixed(5)} A${r} ${r} 0 1 0 ${x.toFixed(5)} ${(80+y).toFixed(5)}`;}
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160"><title>CousinStuff Seal</title><path fill="#0a1b30" d="M0 0h160v160H0z"/><g transform="translate(80 80) scale(1.14) translate(-80 -80)" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="${arcPath(50,44)}" stroke="#edc13e" stroke-width="14"/><path d="${arcPath(32,50)}" stroke="#f5e6c8" stroke-width="6"/><path d="M68 79 L82 93 L115 60" stroke="#edc13e" stroke-width="12"/></g></svg>\n`;
 return {out,svg};
}
const fs = require("node:fs");
const path = require("node:path");
const root = path.resolve(__dirname, "..");
const {out,svg} = buildIcons();
out["static/icons/cousinstuff-seal.svg"] = Buffer.from(svg);
for(const [file,bytes] of Object.entries(out)){
 const target=path.join(root,file),data=Buffer.from(bytes);
 if(process.argv.includes("--check")){if(!fs.existsSync(target)||!fs.readFileSync(target).equals(data))throw Error("Stale icon: "+file);}
 else{fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,data);}
}
console.log("CousinStuff icons: "+Object.keys(out).length+" assets verified/generated.");
