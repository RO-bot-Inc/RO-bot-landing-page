// Swaps the RO-bot logo on the homepage hero phone for the app's current TenthGear header logo.
// node rebrand.cjs <original.webp> <logo.svg> <out.webp>   (needs playwright; set PW to its path)
const fs=require('fs');const {chromium}=require(process.env.PW||'playwright');
const [,,src,logo,out]=process.argv;const uri=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const r=await p.evaluate(async([a,l])=>{
 const load=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=u});
 const im=await load(a),lg=await load(l);const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;
 const x=c.getContext('2d');x.drawImage(im,0,0);
 // Erase the old logo: fill each row between clean screen pixels on either side.
 const X0=75,X1=160,Y0=55,Y1=97,d=x.getImageData(0,0,c.width,c.height),w=c.width;
 const avg=(cx,y,k)=>{let s=0,n=0;for(let i=-2;i<=2;i++)for(let j=-1;j<=1;j++){s+=d.data[((y+j)*w+cx+i)*4+k];n++}return s/n};
 const o=new Uint8ClampedArray(d.data);
 for(let y=Y0;y<=Y1;y++)for(let k=0;k<3;k++){const l0=avg(X0-3,y,k),r0=avg(X1+3,y,k);for(let q=X0;q<=X1;q++){const t=(q-X0)/(X1-X0);o[(y*w+q)*4+k]=l0+(r0-l0)*Math.min(1,t*1.6)}}
 x.putImageData(new ImageData(o,w,c.height),0,0);
 // Draw the new logo with the screen's perspective: foreshortened, leaning with the left bezel.
 const H=24,ar=lg.naturalWidth/lg.naturalHeight;
 x.imageSmoothingQuality='high';x.setTransform(0.84,-0.008,0.11,1,79,66);x.drawImage(lg,0,0,H*ar,H);
 return {u:c.toDataURL('image/webp',0.9),w:H*ar*0.84,s:[lg.naturalWidth,lg.naturalHeight]}
},[uri(src,'image/webp'),uri(logo,'image/svg+xml')]);
fs.writeFileSync(out,Buffer.from(r.u.split(',')[1],'base64'));console.log(r.s,'logo width',r.w);await b.close()})()
