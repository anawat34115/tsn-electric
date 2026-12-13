{const b=new URLSearchParams(location.search).get("bg");if(b)document.documentElement.dataset.bg=b;}
// กลุ่มสินค้า — แก้ที่นี่ที่เดียว (brand:null = รอร้านยืนยัน)
const LINE = "https://line.me/R/ti/p/@379wstnz";
const CATS = [
 {id:"steel",name:"ท่อเหล็กและอุปกรณ์ประกอบท่อ",en:"Steel Conduit & Fittings",brand:"SC",
  spec:[["ชนิดท่อ","EMT / IMC / RSC / ท่ออ่อน"],["ข้อต่อ","คอนเน็คเตอร์ บุชชิ่ง ล็อคนัท"],["กล่องพักสาย","คอนดูทบอดี้ / บ็อกซ์"],["งานภายนอก","อุปกรณ์ชุบกัลวาไนซ์ (HDG)"]]},
 {id:"pvc",name:"ท่อ PVC และอุปกรณ์ประกอบท่อ",en:"PVC Conduit & Fittings",brand:null,
  spec:[["ชนิด","ท่อร้อยสายไฟ PVC"],["สี","เหลือง / ขาว"],["อุปกรณ์","ข้อต่อ ข้องอ บ็อกซ์ แคลมป์"]]},
 {id:"hdpe",name:"ท่อ HDPE และอุปกรณ์ประกอบท่อ",en:"HDPE Pipe & Fittings",brand:null,
  spec:[["การใช้งาน","ร้อยสายไฟ / สายสื่อสาร ใต้ดิน"],["รูปแบบ","ม้วน / ท่อน"],["อุปกรณ์","ข้อต่อสวมอัด ฝาปิดปลาย"]]},
 {id:"tray",name:"รางเดินสายไฟ วายเวย์ แลดเดอร์ เทรย์",en:"Wireway · Ladder · Tray",brand:"KJL",
  spec:[["ชนิด","Wireway / Cable Ladder / Cable Tray"],["ผิว","พ่นสี / ชุบกัลวาไนซ์จุ่มร้อน"],["อุปกรณ์","ข้องอ สามทาง ข้อลด ฝาปิด"],["อื่นๆ","Pull Box, สั่งผลิตตามขนาด"]]},
 {id:"motor",name:"มอเตอร์ไฟฟ้า",en:"Electric Motors",brand:null,
  spec:[["ชนิด","3 เฟส / กันระเบิด / แรงดันสูง"],["ประสิทธิภาพ","IE2 / IE3 / IE4"],["เกียร์มอเตอร์","มอเตอร์พร้อมชุดเกียร์ทด"],["บริการ","เทียบสเปกรุ่นเดิม"]]},
 {id:"ctrl",name:"เบรกเกอร์ ตู้โหลดเซ็นเตอร์",en:"Breakers & Control Gear",brand:"Schneider",
  spec:[["อุปกรณ์ป้องกัน","เบรกเกอร์"],["ตู้ไฟฟ้า","ตู้โหลดเซ็นเตอร์ / ตู้คอนโทรล"],["สวิตช์ / ปลั๊ก","สวิตช์ ปลั๊ก เต้ารับ"],["อุปกรณ์ควบคุม","ปุ่มกด และอุปกรณ์ควบคุมไฟฟ้า"]]},
 {id:"lug",name:"หางปลาและเทอร์มินอลบล็อก",en:"Terminal Lugs & Blocks",brand:"SC",
  spec:[["หางปลา","CL, R, RF, Y, YF"],["หัวเสียบ","ตัวผู้ / ตัวเมีย / PIN"],["ข้อต่อสาย","CS, BF, หัวหมวก N"],["เทอร์มินอลบล็อก","ราง DIN / ยึดสกรู"]]},
 {id:"cable",name:"สายไฟ สาย LAN",en:"Power & LAN Cables",brand:null,
  spec:[["สายไฟ","THW, VAF, NYY, VCT"],["สาย LAN","CAT5e / CAT6"],["อุปกรณ์","หัว RJ45"]]}
];
const BRANDS = [["SC","sc"],["Arrow Syndicate","arrow",1],["Schneider Electric","schneider"],["ABB","abb"],["KJL","kjl"],["Panasonic","panasonic"],
 ["HACO","haco"],["BCC Bangkok Cable","bcc"],["Thai Yazaki","thaiyazaki"],["UNION","union"],["LINK","link"],["T.LUG","tlug"],
 ["3M","3m"],["TEEFLEX","teeflex"],["BANDEX","bandex"],["Fastenic","fastenic"],["tend","tend"]];
const brandTile = ([n,f,dark]) => `<div class="bl${dark?' bl-d':''}"><img src="assets/img/brands/${f}.png" alt="${n}" loading="lazy" decoding="async"></div>`;
const FAQ = [
 ["ขอใบเสนอราคาได้อย่างไร?","ส่งรายการสินค้า ขนาด และจำนวนมาทาง LINE @379wstnz หรืออีเมล three.s.n.electric@gmail.com ทีมงานจะจัดราคาส่งกลับให้"],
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
const WM = "https://thumb.wikimedia.org/wikipedia/commons/thumb/";
const PH = {
 hero:{src:"assets/img/hero.jpg",sm:"assets/img/hero-640.jpg",alt:"อุปกรณ์ไฟฟ้า เบรกเกอร์ ตู้คอนโทรล สายไฟ และหางปลา"},
 tray:{p:"5/5d/Cable_tray_with_cables.jpg",by:"Santeri Viinamäki",lic:"CC BY-SA 4.0",alt:"รางเคเบิลเทรย์ที่มีสายไฟวางอยู่"},
 steel:{p:"0/0e/Installing_conduit_at_a_power_facility_in_Queens._10-08-2019_%2848882438227%29.jpg",by:"MTA Capital Construction",lic:"CC BY 2.0",alt:"งานติดตั้งท่อร้อยสายไฟเหล็ก"},
 pvc:{p:"6/63/PVC_pressure.jpg",by:"Стрелец Игорь",lic:"CC BY 3.0",alt:"ท่อ PVC วางซ้อนกัน"},
 hdpe:{p:"f/f9/Acu-Tech_HDPE_Pipe_Coils.jpg",by:"GordonJ86",lic:"CC BY-SA 4.0",alt:"ม้วนท่อ HDPE"},
 motor:{p:"c/c7/VEM_motor_Zwickau.png",by:"VEM motors GmbH",lic:"CC BY-SA 4.0",alt:"มอเตอร์ไฟฟ้า 3 เฟส",fit:"contain"},
 ctrl:{src:"assets/img/cat-ctrl.jpg",sm:"assets/img/cat-ctrl-640.jpg",alt:"เบรกเกอร์ ตู้โหลดเซ็นเตอร์ สวิตช์ ปลั๊ก และปุ่มกด Schneider Electric"},
 lug:{p:"0/0d/%D0%9D%D0%B0%D0%BA%D0%BE%D0%BD%D0%B5%D1%87%D0%BD%D0%B8%D0%BA%D0%B8_%D0%BD%D0%B0_%D1%80%D0%B0%D0%B7%D0%B4%D0%B5%D0%BB%D1%8B%D0%B2%D0%B0%D0%B5%D0%BC%D1%83%D1%8E_%D0%B6%D0%B8%D0%BB%D1%83_112113.jpg",by:"Mixabest",lic:"CC BY-SA 3.0",alt:"หางปลาและข้อต่อสายไฟหลายแบบ"},
 cable:{p:"c/c0/Green_electric_cable.jpg",by:"Gausanchennai",lic:"CC BY-SA 4.0",alt:"ม้วนสายไฟ"}
};
const phUrl = (id,w=500) => { const p=PH[id].p; return `${WM}${p}/${w}px-${p.split('/').pop()}`; };
const phPage = id => "https://commons.wikimedia.org/wiki/File:" + PH[id].p.split('/').pop();
const photo = (id,cls="",eager=false) => `<img class="ph ${cls}${PH[id].fit?' ph-fit':''}" src="${PH[id].src||phUrl(id)}" srcset="${PH[id].src?`${PH[id].sm} 640w, ${PH[id].src} 1024w`:`${phUrl(id)} 500w, ${phUrl(id,960)} 960w`}" sizes="(min-width:960px) 480px, 100vw" alt="${PH[id].alt}" width="500" height="375" ${eager?'fetchpriority="high"':'loading="lazy"'} decoding="async">`;
const svg = (id) => photo(id);
document.addEventListener('DOMContentLoaded',()=>{
 const wg=document.getElementById('why-g'); if(wg) wg.innerHTML=WHY.map(([i,t,x])=>`<div class="why-i"><i class="ph ${i}"></i><h3>${t}</h3><p>${x}</p></div>`).join('');
 const ha=document.getElementById('hero-art'); if(ha) ha.innerHTML=photo('hero','ph-hero',true);
 const s0=document.querySelector('.slide img.ph'); if(s0) s0.outerHTML=photo('hero','',true);
 const facts=document.querySelector('.hero .facts');
 if(facts) document.querySelector('.hero').insertAdjacentHTML('afterend',`<section class="wrap ph-band">${photo('hero','ph-wide')}</section>`);
 const cp=document.querySelector('.copy');
 if(cp) cp.insertAdjacentHTML('afterend',`<details class="credits"><summary>เครดิตภาพประกอบ (Wikimedia Commons)</summary><ul>${Object.keys(PH).filter(k=>!PH[k].src).map(k=>`<li><a href="${phPage(k)}" target="_blank" rel="noopener">${PH[k].alt}</a> — ${PH[k].by}, ${PH[k].lic}</li>`).join('')}</ul></details>`);
});
const brandOf = c => c.brand || "รอยืนยัน";

document.querySelectorAll('[data-menu]').forEach(b=>{const m=document.getElementById(b.getAttribute('aria-controls'));
 b.addEventListener('click',()=>{const o=!m.classList.contains('open');m.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.innerHTML=`<i class="ph ${o?'ph-x':'ph-list'}"></i>`});
 m.addEventListener('click',e=>{if(e.target.closest('a')){m.classList.remove('open');b.setAttribute('aria-expanded',false);b.innerHTML='<i class="ph ph-list"></i>'}})});
