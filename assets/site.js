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
  const c8=()=>{const H=Math.max(num('#nh'),25),V=num('#nv'),D=Math.max(num('#nd'),25),A=num('#na');
    const rwl=23*(25/H)*Math.max(0,1-0.003*Math.abs(V-75))*(0.82+4.5/D)*Math.max(0,1-0.0032*A)*num('#nf')*(+$('#nc').value),li=rwl>0?num('#nl')/rwl:NaN;
    $('#o8').innerHTML=`<div><span>Recommended weight limit</span><b>${fmt(rwl,1)} kg</b></div><div><span>Lifting index</span><b class="${li>1?'warn':''}">${fmt(li,2)}</b></div><p>${li>3?'Very high risk for most workers: redesign the lift.':li>1?'Increased risk for some workers: reduce the load or improve the task.':'Acceptable for most healthy workers.'} Revised NIOSH equation (metric). Use the NIOSH frequency table for FM; enter 1.0 for occasional lifts.</p>`};
  const c9=()=>{const C=num('#ht'),R=num('#hr'),F=C*9/5+32;let HI=0.5*(F+61+(F-68)*1.2+R*0.094);
    if((HI+F)/2>=80){HI=-42.379+2.04901523*F+10.14333127*R-.22475541*F*R-.00683783*F*F-.05481717*R*R+.00122874*F*F*R+.00085282*F*R*R-.00000199*F*F*R*R;
      if(R<13&&F>=80&&F<=112)HI-=((13-R)/4)*Math.sqrt((17-Math.abs(F-95))/17);else if(R>85&&F>=80&&F<=87)HI+=((R-85)/10)*((87-F)/5)}
    const c=(HI-32)*5/9,b=c>=54?['Extreme danger','Heatstroke highly likely.']:c>=41?['Danger','Heat cramps and exhaustion likely; heatstroke probable with prolonged exposure.']:c>=32?['Extreme caution','Heat cramps and exhaustion possible.']:c>=27?['Caution','Fatigue possible with prolonged exposure and activity.']:['Lower risk','Still follow your heat plan.'];
    $('#o9').innerHTML=`<div><span>Heat index</span><b class="${c>=32?'warn':''}">${fmt(c,1)} °C</b></div><div><span>Category</span><b class="${c>=32?'warn':''}" style="font-size:20px;white-space:normal">${b[0]}</b></div><p>${b[1]} Heat index is measured in shade; direct sun can add several degrees. WBGT is the better measure for work-rest planning.</p>`};
  const all=()=>{c1();c2();c3();c4();c5();c6();c7();c8();c9()};
  addRow('#nrows',92,4,'Level dBA','Hours');addRow('#nrows',85,4,'Level dBA','Hours');
  addRow('#crows',60,240,'Concentration','Minutes');addRow('#crows',30,180,'Concentration','Minutes');
  $('#calcs').addEventListener('input',all);
  $('#calcs').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
    if(b.dataset.add==='n')addRow('#nrows',88,1,'Level dBA','Hours');else if(b.dataset.add==='c')addRow('#crows',0,60,'Concentration','Minutes');else if(b.closest('.nr'))b.closest('.nr').remove();all()});
  all();
}

/* site search */
const sres=$('#sres');
if(sres){const q=new URLSearchParams(location.search).get('q')||'';$('#sq').value=q;
  const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  fetch('/assets/search.json').then(r=>r.json()).then(idx=>{const w=q.toLowerCase().split(/\s+/).filter(Boolean);
    if(!w.length){$('#scount').textContent='Type a word or phrase to search.';return}
    const hits=idx.map(x=>{const t=x.t.toLowerCase(),d=(x.d||'').toLowerCase();let s=0;for(const k of w){if(t.includes(k))s+=3;else if(d.includes(k))s+=1;else return null}return[s,x]}).filter(Boolean).sort((a,b)=>b[0]-a[0]).slice(0,40);
    $('#scount').textContent=`${hits.length} result${hits.length===1?'':'s'} for “${q}”`;$('#sask').hidden=false;
    sres.innerHTML=hits.map(([,x])=>{const ext=/^https?:/.test(x.u);return`<a class="card" href="${esc(x.u)}"${ext?' target="_blank" rel="noopener"':''}>${x.k?`<span class="tag">${esc(x.k)}</span>`:''}<h3>${esc(x.t)}</h3><p>${esc((x.d||'').slice(0,180))}</p></a>`}).join('')})}

/* print */
$$('[data-print]').forEach(b=>b.addEventListener('click',()=>window.print()));

/* year */
$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
}
