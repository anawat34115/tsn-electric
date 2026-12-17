{const b=new URLSearchParams(location.search).get("bg");if(b)document.documentElement.dataset.bg=b;}
// กลุ่มสินค้า — แก้ที่นี่ที่เดียว (brand:null = รอร้านยืนยัน)
const LINE = "https://line.me/R/ti/p/@tsnelectric";
const CATS = [
 {id:"steel",name:"ท่อเหล็กและอุปกรณ์ประกอบท่อ",en:"Steel Conduit & Fittings",brand:false,blist:"Panasonic, Arrow, Union",
  spec:[["ยี่ห้อท่อ","Panasonic, Arrow, Union และอื่น ๆ"],["ชนิดท่อ","บาง (EMT), หนา (IMC), หนาพิเศษ (RSC), ท่ออ่อนเหล็ก, ท่ออ่อนกันน้ำ"],["ยี่ห้อฟิตติ้ง","SC, SEC และอื่น ๆ"],["อุปกรณ์ฟิตติ้ง","แคลมป์จับท่อ 2 ขา, บุชชิ่ง, ล็อคนัท, คอนดูทบอดี้ L.B., L.L และอื่น ๆ"],["งานภายนอก","อุปกรณ์ชุบกัลวาไนซ์ (HDG)"]]},
 {id:"pvc",name:"ท่อ PVC และอุปกรณ์ประกอบท่อ",en:"PVC Conduit & Fittings",brand:"HACO",
  spec:[["ชนิด","ท่อร้อยสายไฟ PVC"],["สี","เหลือง / ขาว / ดำ"],["อุปกรณ์","ข้อต่อเข้ากล่อง, ข้องอ 90 องศา, ต่อตรง, กล่องพักสาย และอื่น ๆ"]]},
 {id:"hdpe",name:"ท่อ HDPE และอุปกรณ์ประกอบท่อ",en:"HDPE Pipe & Fittings",brand:"TGG",
  spec:[["การใช้งาน","ร้อยสายไฟ / สายสื่อสาร ใต้ดิน"],["รูปแบบ","ท่อยาว 6 เมตร, 50 เมตร และ 100 เมตร"],["อุปกรณ์","ข้อต่อแบบสวม, แบบเกลียว, ปากแตร และข้อโค้ง 90 องศา"]]},
 {id:"eflex",name:"ท่อ E-Flex Pipe (ท่ออีเฟล็ก)",en:"E-Flex Pipe",brand:"BWC",
  spec:[["ขนาด","30 – 200 มม."],["การใช้งาน","ท่อร้อยสายเคเบิลใต้ดิน / ร้อยสายไฟแบบฝังดิน"]]},
 {id:"tray",name:"รางเดินสายไฟ วายเวย์ แลดเดอร์ เทรย์",en:"Wireway · Ladder · Tray",brand:"KJL",
  spec:[["ชนิด","Wireway / Cable Ladder / Cable Tray"],["ผิว","พ่นสี / ชุบกัลวาไนซ์"],["อุปกรณ์","ข้องอ สามทาง ข้อลด ฝาปิด"],["อื่นๆ","Pull Box, สั่งผลิตตามขนาด"]]},
 {id:"motor",name:"มอเตอร์ไฟฟ้า",en:"Electric Motors",brand:"Brook Crompton",
  spec:[["ชนิด","มอเตอร์ 3 เฟส"],["ประสิทธิภาพ","IE2 / IE3 / IE4"],["บริการ","เทียบสเปกรุ่นเดิม"]]},
 {id:"ctrl",name:"เบรกเกอร์ ตู้โหลดเซ็นเตอร์",en:"Breakers & Control Gear",brand:"Schneider",
  spec:[["อุปกรณ์ป้องกัน","เบรกเกอร์"],["ตู้ไฟฟ้า","ตู้โหลดเซ็นเตอร์ / ตู้คอนโทรล"],["สวิตช์ / ปลั๊ก","สวิตช์ ปลั๊ก เต้ารับ"],["อุปกรณ์ควบคุม","ปุ่มกด และอุปกรณ์ควบคุมไฟฟ้า"]]},
 {id:"lug",name:"หางปลาและเทอร์มินอลบล็อก",en:"Terminal Lugs & Blocks",brand:"T-Lug",
  spec:[["หางปลา","CL, R, RF, Y, YF"],["หัวเสียบ","ตัวผู้ / ตัวเมีย / PIN"],["ข้อต่อสาย","CS, BF, หัวหมวก N"],["เทอร์มินอลบล็อก","ราง DIN / ยึดสกรู"]]},
 {id:"cable",name:"สายไฟ สาย LAN",en:"Power & LAN Cables",brand:false,blist:"BCC, Yazaki, Phelps Dodge, S Super Cable",
  spec:[["ยี่ห้อ","BCC, YAZAKI, Phelps\u00a0Dodge, S\u00a0Super\u00a0Cable และอื่น ๆ"],["ชนิดสายไฟ","THW, VCT, VAF, CV และอื่น ๆ (มอก.11-2553 / IEC 60502-1)"],["สาย LAN","CAT5e / CAT6"],["อุปกรณ์","หัว RJ45"]]}
];
const BRANDS = [["SC","sc"],["Arrow Syndicate","arrow",1],["Schneider Electric","schneider"],["ABB","abb"],["KJL","kjl"],["Panasonic","panasonic"],
 ["HACO","haco"],["BCC Bangkok Cable","bcc"],["Thai Yazaki","thaiyazaki"],["UNION","union"],["LINK","link"],["T.LUG","tlug"],
 ["3M","3m"],["TEEFLEX","teeflex"],["BANDEX","bandex"],["Fastenic","fastenic"],["tend","tend"]];
const brandTile = ([n,f,dark]) => `<div class="bl${dark?' bl-d':''}"><img src="assets/img/brands/${f}.png" alt="${n}" loading="lazy" decoding="async"></div>`;
const FAQ = [
 ["ขอใบเสนอราคาได้อย่างไร?","ส่งรายการสินค้า ขนาด และจำนวนมาทาง LINE @tsnelectric หรืออีเมล three.s.n.electric@gmail.com ทีมงานจะจัดราคาส่งกลับให้"],
 ["มีสินค้าแบรนด์อะไรบ้าง?","เรามีสินค้าจากแบรนด์ชั้นนำ เช่น Schneider Electric, ABB, KJL, SC, Arrow Syndicate, Panasonic, HACO, BCC, Thai Yazaki และ LINK สอบถามรุ่นที่ต้องการได้ทาง LINE"],
 ["รับงานโครงการหรือสั่งจำนวนมากไหม?","รับ เราดูแลทั้งช่างไฟฟ้า ผู้รับเหมา ร้านค้า โรงงาน และลูกค้าโครงการ ส่งรายการวัสดุมาให้ทีมงานเสนอราคาได้เลย"],
 ["รางเดินสายไฟสั่งขนาดพิเศษได้ไหม?","สอบถามขนาด วัสดุ และผิวที่ต้องการได้ทาง LINE ทีมงานจะเช็กให้"]
];
// ภาพประกอบจาก Wikimedia Commons (เปลี่ยนเป็นรูปจริงของร้านเมื่อได้ไฟล์)
const WHY = [
 ["ph-stack","สินค้าหลากหลาย","รองรับงานระบบไฟฟ้าหลายประเภทในที่เดียว"],
 ["ph-seal-check","ใส่ใจคุณภาพ","คัดสินค้าที่มีคุณภาพและเหมาะกับการใช้งาน"],
 ["ph-chats-circle","แนะนำอย่างจริงใจ","ช่วยเลือกสินค้าให้ตรงลักษณะงานและงบประมาณ"],
 ["ph-truck","บริการรวดเร็ว","ดูแลตั้งแต่สอบถาม เสนอราคา จนถึงจัดส่ง"],
 ["ph-users-three","ดูแลลูกค้าทุกกลุ่ม","ช่างไฟฟ้า ผู้รับเหมา ร้านค้า โรงงาน และโครงการ"]
];
const D = {
steel:`<path d="M24 72H90M110 72H150A28 28 0 0 0 178 44V14M24 100H90M110 100H150A56 56 0 0 0 206 44V14"/><ellipse cx="24" cy="86" rx="6" ry="14"/><ellipse cx="192" cy="14" rx="14" ry="5"/><rect class="a" x="90" y="66" width="20" height="40" rx="2"/><path class="t" d="M24 128H150M24 122v12M150 122v12"/><text x="87" y="146" text-anchor="middle">EMT / IMC</text>`,
pvc:`<rect class="s" x="20" y="60" width="130" height="28" stroke="none"/><path d="M20 60H150M20 88H150"/><ellipse cx="20" cy="74" rx="5" ry="14"/><rect class="s" x="150" y="54" width="34" height="40"/><ellipse class="s" cx="184" cy="74" rx="6" ry="20"/><rect class="s" x="40" y="112" width="40" height="24" rx="2"/><path d="M60 112v24"/><text x="214" y="140" text-anchor="end">PVC</text>`,
hdpe:`<path class="s" d="M25 66a95 38 0 0 0 190 0v18a95 38 0 0 1 -190 0z"/><ellipse class="p" cx="120" cy="66" rx="95" ry="38"/><ellipse class="t" cx="120" cy="66" rx="78" ry="30"/><ellipse class="t" cx="120" cy="66" rx="62" ry="24"/><ellipse cx="120" cy="66" rx="44" ry="17"/><text x="120" y="146" text-anchor="middle">HDPE</text>`,
tray:`<polygon class="p" points="16,110 176,30 176,18 16,98"/><path class="r" d="M32 102L80 126M64 86L112 110M96 70L144 94M128 54L176 78M160 38L208 62"/><polygon class="p" points="64,134 224,54 224,42 64,122"/>`,
motor:`<rect class="p" x="52" y="48" width="118" height="70" rx="8"/><path class="t" d="M66 52v62M80 52v62M94 52v62M108 52v62M122 52v62M136 52v62M150 52v62"/><path d="M52 58H38v50h14"/><rect class="a" x="16" y="78" width="22" height="10" rx="2"/><path d="M170 56h18a6 6 0 0 1 6 6v42a6 6 0 0 1 -6 6h-18"/><rect class="p" x="92" y="32" width="38" height="16" rx="2"/><path d="M66 118v12M156 118v12M48 130h126"/>`,
lug:`<path class="w" d="M0 58h20M70 120h26"/><rect class="a" x="20" y="44" width="64" height="28" rx="6"/><path class="p" d="M84 52h26v12H84z"/><circle class="p" cx="130" cy="58" r="22"/><circle cx="130" cy="58" r="8"/><rect class="p" x="96" y="110" width="50" height="20" rx="3"/><path class="p" d="M146 112h28l10-8h22v10h-14a6 6 0 0 0 0 12h14v10h-22l-10-8h-28z"/>`,
cable:`<circle class="p" cx="88" cy="80" r="62"/><circle class="t" cx="88" cy="80" r="48"/><circle class="t" cx="88" cy="80" r="40"/><circle class="t" cx="88" cy="80" r="32"/><circle class="s" cx="88" cy="80" r="16"/><circle cx="88" cy="80" r="4"/><path class="w" d="M136 42c40 10 50 40 70 70"/><circle class="a" cx="206" cy="112" r="6"/>`
};
const WM = "https://thumb.wikimedia.org/wikipedia/commons/thumb/";
const PH = {
 hero:{src:"assets/img/hero.jpg",sm:"assets/img/hero-640.jpg",alt:"อุปกรณ์ไฟฟ้า เบรกเกอร์ ตู้คอนโทรล สายไฟ และหางปลา"},
 tray:{src:"assets/img/cat-tray.jpg",sm:"assets/img/cat-tray-640.jpg",alt:"รางไวร์เวย์ รางเคเบิลแลดเดอร์ และรางเคเบิลเทรย์ KJL"},
 steel:{p:"0/0e/Installing_conduit_at_a_power_facility_in_Queens._10-08-2019_%2848882438227%29.jpg",by:"MTA Capital Construction",lic:"CC BY 2.0",alt:"งานติดตั้งท่อร้อยสายไฟเหล็ก"},
 pvc:{src:"assets/img/cat-pvc.jpg",sm:"assets/img/cat-pvc-640.jpg",alt:"ท่อร้อยสายไฟ PVC HACO สีขาว ดำ และเหลือง"},
 eflex:{src:"assets/img/cat-eflex.jpg",sm:"assets/img/cat-eflex-640.jpg",alt:"ท่อ E-Flex แบบม้วนวางเรียงที่หน้างาน"},
 hdpe:{src:"assets/img/cat-hdpe.jpg",sm:"assets/img/cat-hdpe-640.jpg",alt:"ท่อ HDPE แบบม้วนและแบบท่อนที่หน้างาน"},
 motor:{p:"c/c7/VEM_motor_Zwickau.png",by:"VEM motors GmbH",lic:"CC BY-SA 4.0",alt:"มอเตอร์ไฟฟ้า 3 เฟส"},
 ctrl:{src:"assets/img/cat-ctrl.jpg",sm:"assets/img/cat-ctrl-640.jpg",alt:"เบรกเกอร์ ตู้โหลดเซ็นเตอร์ สวิตช์ ปลั๊ก และปุ่มกด Schneider Electric"},
 lug:{src:"assets/img/cat-lug.jpg",sm:"assets/img/cat-lug-640.jpg",alt:"หางปลาและสลิปต่อสายไฟ T-Lug"},
 cable:{src:"assets/img/cat-cable.jpg",sm:"assets/img/cat-cable-640.jpg",alt:"ตารางชนิดสายไฟฟ้าตามมาตรฐาน มอก.11-2553 และ IEC 60502-1 ของ BCC"}
};
const phUrl = (id,w=500) => { const p=PH[id].p; return `${WM}${p}/${w}px-${p.split('/').pop()}`; };
const phPage = id => "https://commons.wikimedia.org/wiki/File:" + PH[id].p.split('/').pop();
const photo = (id,cls="",eager=false) => `<img class="ph ${cls}${PH[id].fit?' ph-fit':''}" src="${PH[id].src||phUrl(id)}" srcset="${PH[id].src?`${PH[id].sm} 640w, ${PH[id].src} 1024w`:`${phUrl(id)} 500w, ${phUrl(id,960)} 960w`}" sizes="(min-width:960px) 480px, 100vw" alt="${PH[id].alt}" width="500" height="375" ${eager?'fetchpriority="high"':'loading="lazy"'} decoding="async"${PH[id].src?'':` onerror="phFail(this,'${id}')"`}>`;
const svg = (id) => photo(id);
// ถ้าโหลดรูปจากภายนอกไม่ได้ (เช่นในพรีวิว claude.ai) ใช้ภาพลายเส้นแทน
D.eflex=D.hdpe;
function phFail(img,id){const s=document.createElement('div');s.className='ph-fb';s.innerHTML=`<svg class="drw" viewBox="0 0 240 160" aria-label="${PH[id].alt}">${D[id]||''}</svg>`;img.replaceWith(s)}
document.addEventListener('DOMContentLoaded',()=>{
 // แบรนด์: เลื่อนอัตโนมัติ 2 แถว สวนทางกัน (หยุดเมื่อชี้เมาส์)
 document.querySelectorAll('.blg').forEach(g=>{
  const half=Math.ceil(BRANDS.length/2), rows=[BRANDS.slice(0,half),BRANDS.slice(half)];
  const row=(list,i)=>{const one=list.map(brandTile).join(''),dup=one.replaceAll('alt="','alt="" data-a="');return `<div class="mq${i?' mq-r':''}"><div class="mq-t">${one}<div style="display:contents" aria-hidden="true">${dup+dup+dup}</div></div></div>`};
  g.outerHTML=`<div class="blg-mq">${rows.map(row).join('')}</div>`;
 });
 const wg=document.getElementById('why-g'); if(wg) wg.innerHTML=WHY.map(([i,t,x])=>`<div class="why-i"><i class="ph ${i}"></i><h3>${t}</h3><p>${x}</p></div>`).join('');
 const ha=document.getElementById('hero-art'); if(ha) ha.innerHTML=photo('hero','ph-hero',true);
 const s0=document.querySelector('.slide img.ph'); if(s0) s0.outerHTML=photo('hero','',true);
 const facts=document.querySelector('.hero .facts');
 if(facts) document.querySelector('.hero').insertAdjacentHTML('afterend',`<section class="wrap ph-band">${photo('hero','ph-wide')}</section>`);
 const cp=document.querySelector('.copy');
 if(cp) cp.insertAdjacentHTML('afterend',`<details class="credits"><summary>เครดิตภาพประกอบ (Wikimedia Commons)</summary><ul>${Object.keys(PH).filter(k=>!PH[k].src).map(k=>`<li><a href="${phPage(k)}" target="_blank" rel="noopener">${PH[k].alt}</a> — ${PH[k].by}, ${PH[k].lic}</li>`).join('')}</ul></details>`);
});
const brandOf = c => c.blist || c.brand || "รอยืนยัน";

document.querySelectorAll('[data-menu]').forEach(b=>{const m=document.getElementById(b.getAttribute('aria-controls'));
 b.addEventListener('click',()=>{const o=!m.classList.contains('open');m.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.innerHTML=`<i class="ph ${o?'ph-x':'ph-list'}"></i>`});
 m.addEventListener('click',e=>{if(e.target.closest('a')){m.classList.remove('open');b.setAttribute('aria-expanded',false);b.innerHTML='<i class="ph ph-list"></i>'}})});
