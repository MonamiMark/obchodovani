// Znovupoužitelný kvíz. Použití: <div class="quiz" data-src="#quiz-data"></div> + <script type="application/json" id="quiz-data">[{"q":"...","a":["..",".."],"c":0,"why":"..."}]</script>
// c = index správné odpovědi; pořadí odpovědí se při načtení zamíchá.
(function(){
  function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
  document.querySelectorAll('.quiz').forEach(function(root){
    const items=JSON.parse(document.querySelector(root.dataset.src).textContent);
    let done=0,right=0;
    const score=document.createElement('div');score.className='score';
    items.forEach(function(it,n){
      const box=document.createElement('div');box.className='q';
      const p=document.createElement('p');p.textContent=(n+1)+'. '+it.q;box.appendChild(p);
      const fb=document.createElement('div');fb.className='fb';
      const opts=shuffle(it.a.map(function(t,i){return {t:t,ok:i===it.c};}));
      const btns=opts.map(function(o){
        const b=document.createElement('button');b.textContent=o.t;
        b.onclick=function(){
          btns.forEach(function(x){x.disabled=true;});
          b.classList.add(o.ok?'ok':'bad');
          if(!o.ok){btns[opts.findIndex(function(z){return z.ok;})].classList.add('ok');}
          fb.textContent=(o.ok?'Správně. ':'Ne tak docela. ')+it.why;
          done++;if(o.ok)right++;
          if(done===items.length)score.textContent='Skóre: '+right+' / '+items.length+(right<items.length?' – chybné otázky zkus za pár dní znovu (rozložení v čase pomáhá paměti).':'');
        };
        box.appendChild(b);return b;
      });
      box.appendChild(fb);root.appendChild(box);
    });
    root.appendChild(score);
  });
})();
