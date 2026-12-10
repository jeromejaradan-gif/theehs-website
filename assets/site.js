{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];

/* mobile menu */
const mb=$('.menu'),nav=$('.nav');
if(mb&&nav)mb.addEventListener('click',()=>{const o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',o)});

/* filter lists: chips with data-f, items with data-cat, optional .search */
for(const box of $$('[data-filter]')){
  const items=$$(box.dataset.filter),srch=box.querySelector('.search');let cat='All';
  const apply=()=>{const q=(srch&&srch.value||'').toLowerCase();let n=0;
    for(const it of items){const ok=(cat==='All'||it.dataset.cat===cat)&&(!q||it.textContent.toLowerCase().includes(q));it.hidden=!ok;if(ok)n++}
    const e=box.querySelector('.none');if(e)e.hidden=n>0};
  box.addEventListener('click',e=>{const c=e.target.closest('.chip');if(!c)return;cat=c.dataset.f;box.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x===c));apply()});
  if(srch)srch.addEventListener('input',apply);
}

/* calculators */
if($('#calcs')){
  const num=id=>parseFloat($(id).value)||0;
  const fmt=(x,d=2)=>isFinite(x)?x.toLocaleString(undefined,{maximumFractionDigits:d}):'–';
  const rows=id=>$$(id+' .nr').map(r=>[...r.querySelectorAll('input')].map(i=>parseFloat(i.value)||0));
  const addRow=(id,a,b,la,lb)=>{$(id).insertAdjacentHTML('beforeend',`<div class="nr"><input type="number" min="0" step="any" value="${a}" aria-label="${la}"><input type="number" min="0" step="any" value="${b}" aria-label="${lb}"><button type="button" aria-label="Remove row">×</button></div>`)};
  const c1=()=>{const h=num('#h'),b=+$('#base').value,r=k=>h?k*b/h:NaN;
    $('#o1').innerHTML=`<div><span>TRIR</span><b>${fmt(r(num('#rec')))}</b></div><div><span>LTIFR</span><b>${fmt(r(num('#lti')))}</b></div><div><span>DART rate</span><b>${fmt(r(num('#dart')))}</b></div><div><span>Severity rate</span><b>${fmt(r(num('#days')),1)}</b></div><p>Rate = cases × ${b.toLocaleString()} ÷ hours worked.</p>`};
  const c2=()=>{const n=$('#crit').value==='niosh',C=n?85:90,X=n?3:5;let D=0;
    for(const[L,t]of rows('#nrows'))if(L>=80&&t>0)D+=t/(8/2**((L-C)/X));D*=100;
    const twa=D>0?(n?10*Math.log10(D/100)+85:16.61*Math.log10(D/100)+90):NaN;
    $('#o2').innerHTML=`<div><span>Daily dose</span><b class="${D>100?'warn':''}">${fmt(D,0)}%</b></div><div><span>8-hour TWA</span><b>${fmt(twa,1)} dBA</b></div><p>${D>100?'Above 100%: the exposure exceeds the limit.':'At or below 100%: within the limit.'} Levels below 80 dBA are not counted.</p>`};
  const c3=()=>{let s=0;for(const[c,m]of rows('#crows'))s+=c*m;const t=s/480,l=num('#oel');
    $('#o3').innerHTML=`<div><span>8-hour TWA</span><b>${fmt(t)}</b></div><div><span>% of limit</span><b class="${l&&t>l?'warn':''}">${l?fmt(t/l*100,0)+'%':'–'}</b></div><p>TWA = Σ(concentration × minutes) ÷ 480. Unsampled time counts as zero exposure.</p>`};
  const c4=()=>{const s2=num('#kwh')*num('#gef')/1000,s1=num('#dsl')*num('#def')/1000+num('#lpg')*num('#lef')/1000;
    $('#o4').innerHTML=`<div><span>Scope 1 (fuels)</span><b>${fmt(s1,1)} t</b></div><div><span>Scope 2 (electricity)</span><b>${fmt(s2,1)} t</b></div><div><span>Total</span><b>${fmt(s1+s2,1)} t CO₂e</b></div><p>Factors are editable examples. Use your country's published grid factor and the factor set your report follows.</p>`};
  const c5=()=>{const h=num('#lh');$('#o5').innerHTML=`<div><span>Base distance from wall</span><b>${fmt(h/4,2)} m</b></div><div><span>Ladder angle</span><b>75.5°</b></div><p>The 1-in-4 rule: one unit out for every four units up to the support point. Extend at least 1 m above the landing when used for access.</p>`};
  const c6=()=>{const l=+$('#lk').value,v=+$('#sv').value,r=l*v,lv=r<=4?['Low','Acceptable with existing controls; monitor.']:r<=9?['Medium','Reduce the risk; add controls where reasonably practicable.']:r<=16?['High','Do not start until the risk is reduced; senior approval needed.']:['Very high','Stop. Work must not proceed until the risk is substantially reduced.'];
    $('#o6').innerHTML=`<div><span>Risk score</span><b class="${r>9?'warn':''}">${r} / 25</b></div><div><span>Risk level</span><b class="${r>9?'warn':''}">${lv[0]}</b></div><p>${lv[1]} Bands are typical; use your organisation's own matrix if it has one.</p>`};
  const c7=()=>{const need=num('#fl')+num('#fd')+num('#fh')+num('#fs'),below=need-num('#fa'),av=num('#fc'),ok=av>=below;
    $('#o7').innerHTML=`<div><span>Needed below anchor</span><b>${fmt(need,2)} m</b></div><div><span>Needed below platform</span><b class="${ok?'':'warn'}">${fmt(Math.max(below,0),2)} m</b></div><p>${ok?'Available clearance is enough.':'Not enough clearance: use a shorter lanyard, a higher anchor or a self-retracting lifeline, and check the manufacturer\'s data.'} Typical method; always use the equipment manufacturer's figures.</p>`};
  const all=()=>{c1();c2();c3();c4();c5();c6();c7()};
  addRow('#nrows',92,4,'Level dBA','Hours');addRow('#nrows',85,4,'Level dBA','Hours');
  addRow('#crows',60,240,'Concentration','Minutes');addRow('#crows',30,180,'Concentration','Minutes');
  $('#calcs').addEventListener('input',all);
  $('#calcs').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    if(b.dataset.add==='n')addRow('#nrows',88,1,'Level dBA','Hours');else if(b.dataset.add==='c')addRow('#crows',0,60,'Concentration','Minutes');else if(b.closest('.nr'))b.closest('.nr').remove();all()});
  all();
}

/* print */
$$('[data-print]').forEach(b=>b.addEventListener('click',()=>window.print()));

/* year */
$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
}
