#!/usr/bin/env python3
"""Builds public/index.html (the gift page) from src/gift-template.html and prompt.md.
Run after editing the prompt: python3 build.py"""
import html, pathlib
root = pathlib.Path(__file__).parent
t = (root / 'src/gift-template.html').read_text()
prompt = (root / 'prompt.md').read_text().strip()
from universal import universal
prompt_u = universal(prompt)
(root / 'prompt-universal.md').write_text(prompt_u + '\n')

CSS = r'''<style>
/* Unwrap: a gift box on a starry night. Tap to lift the lid, sparkles, then the page. */
.unwrap{position:fixed;inset:0;z-index:100;background:radial-gradient(120% 80% at 50% 30%,#1a1f28 0%,#0c0e12 60%);color:#f3efe6;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:24px max(16px,env(safe-area-inset-left,0px)) calc(24px + env(safe-area-inset-bottom,0px));text-align:center;transition:opacity .7s ease,visibility .7s}
.unwrap.gone{opacity:0;visibility:hidden}
.u-stars{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.u-stars i{position:absolute;width:2px;height:2px;border-radius:50%;background:#f3efe6;opacity:.5}
.u-for{font-family:var(--serif);font-size:clamp(40px,11vw,64px);line-height:1;position:relative}
.u-for em{color:#e3b46a}
.u-sub{font-size:18px;color:#b3ada1;max-width:24ch;margin:0;position:relative}
.u-box{position:relative;width:min(230px,62vw);aspect-ratio:1/1.02;border:0;background:none;padding:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
.u-box:focus-visible{outline:3px solid #e3b46a;outline-offset:10px;border-radius:12px}
.u-box svg{width:100%;height:100%;overflow:visible;display:block}
.u-lid{transform-box:fill-box;transform-origin:50% 100%;transition:transform .9s cubic-bezier(.2,.9,.25,1),opacity .9s}
.u-glow{position:absolute;left:50%;top:44%;width:10px;height:10px;margin:-5px;border-radius:50%;background:radial-gradient(closest-side,rgba(246,220,168,.95),rgba(227,180,106,.4),transparent);opacity:0;transition:transform 1.1s ease-out,opacity 1.1s}
.u-hint{font-size:15px;font-weight:600;color:#e3b46a;letter-spacing:.04em;position:relative;min-height:48px;display:inline-flex;align-items:center;gap:8px;background:none;border:1px solid rgba(227,180,106,.45);border-radius:999px;padding:0 22px;cursor:pointer}
.u-skip{position:absolute;top:calc(14px + env(safe-area-inset-top,0px));right:16px;background:none;border:0;color:#9d9a92;font-size:15px;min-height:48px;padding:0 12px;cursor:pointer}
.spark{position:absolute;left:50%;top:44%;width:7px;height:7px;border-radius:50%;background:#f6dca8;pointer-events:none;opacity:0}
.opened .u-lid{transform:translateY(-120%) rotate(-16deg);opacity:0}
.opened .u-glow{transform:scale(60);opacity:1}
.opened .u-hint,.opened .u-sub{opacity:0;transition:opacity .3s}
@media (prefers-reduced-motion:no-preference){
  .u-box{animation:wiggle 3.2s ease-in-out 1.2s infinite}
  .u-stars i{animation:utw 4s ease-in-out infinite}
  .opened .u-box{animation:none}
  .spark{animation:fly 1.1s cubic-bezier(.15,.7,.3,1) forwards}
}
@keyframes wiggle{0%,82%,100%{transform:rotate(0)}86%{transform:rotate(-4deg)}90%{transform:rotate(4deg)}94%{transform:rotate(-2deg)}}
@keyframes utw{0%,100%{opacity:.1}50%{opacity:.75}}
@keyframes fly{0%{opacity:1;transform:translate(0,0) scale(1)}100%{opacity:0;transform:translate(var(--x),var(--y)) scale(.3)}}
@media (prefers-reduced-motion:reduce){.u-lid,.u-glow,.unwrap{transition:opacity .4s}.opened .u-lid{transform:none}}
.merry{font-family:var(--serif);font-size:22px;color:var(--accent);margin:14px 0 0}
</style>'''

HTML = r'''</head>
<body>
<div class="unwrap" id="unwrap" role="dialog" aria-modal="true" aria-labelledby="uFor">
  <div class="u-stars" id="uStars" aria-hidden="true"></div>
  <button class="u-skip" type="button" id="uSkip">Skip</button>
  <div class="u-for" id="uFor">For <em id="uName">You</em></div>
  <button class="u-box" type="button" id="uBox" aria-label="Unwrap your gift">
    <svg viewBox="0 0 200 204" aria-hidden="true">
      <defs>
        <linearGradient id="gb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14705f"/><stop offset="1" stop-color="#0b4a41"/></linearGradient>
        <linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a8571"/><stop offset="1" stop-color="#0f5c52"/></linearGradient>
        <linearGradient id="gr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c9963f"/><stop offset=".5" stop-color="#f6dca8"/><stop offset="1" stop-color="#c9963f"/></linearGradient>
      </defs>
      <rect x="22" y="86" width="156" height="114" rx="8" fill="url(#gb)"/>
      <rect x="88" y="86" width="24" height="114" fill="url(#gr)"/>
      <rect x="22" y="86" width="156" height="10" fill="#000" opacity=".18"/>
      <g class="u-lid">
        <rect x="12" y="58" width="176" height="34" rx="7" fill="url(#gl)"/>
        <rect x="88" y="58" width="24" height="34" fill="url(#gr)"/>
        <path d="M100 58c-8-22-40-34-46-16-5 15 26 18 46 16z" fill="none" stroke="url(#gr)" stroke-width="9" stroke-linejoin="round"/>
        <path d="M100 58c8-22 40-34 46-16 5 15-26 18-46 16z" fill="none" stroke="url(#gr)" stroke-width="9" stroke-linejoin="round"/>
        <circle cx="100" cy="57" r="8" fill="#f6dca8"/>
      </g>
    </svg>
    <span class="u-glow" id="uGlow"></span>
  </button>
  <p class="u-sub" id="uSub">A little something for the year ahead.</p>
  <button class="u-hint" type="button" id="uHint">Tap to Unwrap</button>
</div>
'''

JS = r'''<script>
(function(){
  var clean=function(v){return (v||'').replace(/[^A-Za-zÀ-ɏ' .-]/g,'').trim().slice(0,24)};
  var q=new URLSearchParams(location.search);
  var to=clean(q.get('to')), from=clean(q.get('from'));
  if(to){document.getElementById('uName').textContent=to;}
  if(from){document.getElementById('uSub').textContent='A little something for the year ahead, from '+from+'.';}
  var n=new Date(),mo=n.getMonth(),dy=n.getDate();var xmas=(mo===10&&dy>=15)||mo===11||(mo===0&&dy<=6);
  var ov=document.getElementById('unwrap');
  var seen=false;try{seen=localStorage.getItem('tn.unwrapped')==='1'}catch(e){}
  if((seen&&!to)||/[?&]returning/.test(location.search)){ov.remove();return}
  document.documentElement.style.overflow='hidden';
  var st=document.getElementById('uStars'),h='';
  for(var i=0;i<40;i++){h+='<i style="left:'+(Math.random()*100).toFixed(1)+'%;top:'+(Math.random()*100).toFixed(1)+'%;animation-delay:'+(Math.random()*4).toFixed(1)+'s"></i>'}
  st.innerHTML=h;
  var done=false;
  function reveal(){
    try{localStorage.setItem('tn.unwrapped','1')}catch(e){}
    ov.classList.add('gone');document.documentElement.style.overflow='';
    if(to){var m=document.createElement('p');m.className='merry';m.textContent=(xmas?'Merry Christmas, ':'For you, ')+to+'.';var h1=document.querySelector('h1');h1.parentNode.insertBefore(m,h1)}
    setTimeout(function(){ov.remove()},800);
    var b=document.getElementById('copyTop');if(b)b.focus({preventScroll:true});
  }
  function open(){
    if(done)return;done=true;
    ov.classList.add('opened');
    var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(!reduce){var box=document.getElementById('uBox');for(var i=0;i<26;i++){var s=document.createElement('span');s.className='spark';var a=Math.random()*Math.PI*2,d=90+Math.random()*160;s.style.setProperty('--x',(Math.cos(a)*d).toFixed(0)+'px');s.style.setProperty('--y',(Math.sin(a)*d-60).toFixed(0)+'px');s.style.animationDelay=(Math.random()*.25).toFixed(2)+'s';if(i%3===0)s.style.background='#ffffff';box.appendChild(s)}}
    setTimeout(reveal,reduce?500:1500);
  }
  document.getElementById('uBox').addEventListener('click',open);
  document.getElementById('uHint').addEventListener('click',open);
  document.getElementById('uSkip').addEventListener('click',function(){done=true;reveal()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!done){done=true;reveal()}});
  document.getElementById('uHint').focus({preventScroll:true});
})();
</script>'''

out = (t.replace('<!--PROMPT-->', html.escape(prompt, quote=False))
        .replace('<!--PROMPT_U-->', html.escape(prompt_u, quote=False))
        .replace('<!--UNWRAP_CSS-->', CSS)
        .replace('<!--UNWRAP_HTML-->', HTML)
        .replace('<!--UNWRAP_JS-->', JS))
for m in ['<!--PROMPT-->', '<!--PROMPT_U-->', '<!--UNWRAP']:
    assert m not in out, m
(root / 'public/index.html').write_text(out)
print('built public/index.html', len(out), 'bytes')

# Claude Skill: same prompt, plus a Plan Code validator, zipped for download.
import zipfile
sk = root / 'skill/truenorth'
(sk / 'references/prompt.md').write_text(prompt)
with zipfile.ZipFile(root / 'public/truenorth-skill.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(sk.rglob('*')):
        if f.is_file() and '__pycache__' not in f.parts:
            z.write(f, f.relative_to(sk.parent))
print('built public/truenorth-skill.zip')
