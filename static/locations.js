async function fill(select,url,placeholder){const el=document.getElementById(select);if(!el)return;el.innerHTML=`<option value="">${placeholder}</option>`;if(!url)return;const data=await(await fetch(url)).json();data.forEach(v=>{const o=document.createElement('option');o.value=v;o.textContent=v;el.appendChild(o);});}
const d=document.getElementById('district'),t=document.getElementById('taluk');
if(d){fill('district','/api/districts','Select district');d.addEventListener('change',()=>fill('taluk','/api/taluks/'+encodeURIComponent(d.value),'Select taluk'));}
