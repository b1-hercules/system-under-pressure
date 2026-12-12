HEAD = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700;800&display=swap" rel="stylesheet">

</head>
<body>
'''

SHELL = r'''<template data-composition-id="sup-b28-@ID@" data-width="1080" data-height="1660">
<div data-composition-id="sup-b28-@ID@" data-width="1080" data-height="1660"
     style="position:relative;overflow:hidden;width:1080px;height:1660px;background:#090D12;">
  <div class="world" id="world">
    <div class="bp">BEAT @N@ / 7</div>
@BODY@
  </div>
</div>
<script>
(function(){
  var tl=gsap.timeline({paused:true});
  window.__timelines=window.__timelines||{};
  window.__timelines['sup-b28-@ID@']=tl;
  function R(sel,t,d,y){tl.fromTo(sel,{opacity:0,y:(y===undefined?18:y)},{opacity:1,y:0,duration:d||0.55,ease:'power3.out'},t);}
  function W(sel,t){tl.fromTo(sel,{opacity:0},{opacity:1,duration:0.6,ease:'power2.out'},t);}
  function INK(sel,t,d,from){tl.to(sel,{backgroundColor:'#D4B78A',opacity:1,duration:d||0.5,ease:'power2.out',
     stagger:{each:0.012,from:from||'start'}},t);}
  function DIM(sel,t,d){tl.to(sel,{backgroundColor:'#233240',opacity:1,duration:d||0.5,ease:'power2.inOut',
     stagger:{each:0.010,from:'start'}},t);}
  function LAB(sel,txt,color,size,left,top,t){tl.set(sel,{textContent:txt},t);
     tl.set(sel,{color:color,fontSize:size+'px',left:left,top:top},t);
     tl.fromTo(sel,{opacity:0,y:14},{opacity:1,y:0,duration:0.5,ease:'power2.out'},t);}
@TL@
  tl.play();
})();
</script>
</template>
</body>
</html>
'''

SHELL = r'''<template data-composition-id="sup-b28-@ID@" data-width="1080" data-height="1660">
<style>
  :root{--bg:#090D12;--ink:#D4B78A;--txt:#E8E8E8;--dim:#6C7F92;}
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0;border-radius:0;}
  html,body{width:1080px;height:1660px;overflow:hidden;background:#090D12;
            font-family:'JetBrains Mono',monospace;color:var(--txt);}
  .world{position:absolute;inset:0;width:1080px;height:1660px;}
  .plate{position:absolute;top:26px;left:64px;width:952px;}
  .eyebrow{font-size:19px;font-weight:700;letter-spacing:7px;color:var(--dim);text-transform:uppercase;}
  .giant{font-size:1px;font-weight:800;letter-spacing:-6px;line-height:0.94;color:var(--ink);
         margin-top:10px;white-space:nowrap;text-transform:uppercase;}
  .rule{height:2px;background:#233240;margin-top:22px;transform-origin:left center;}
  .fact{margin-top:20px;font-size:44px;font-weight:800;letter-spacing:-1px;line-height:1.15;}
  .fact .u{display:block;margin-top:8px;font-size:20px;font-weight:700;letter-spacing:4px;
           color:var(--dim);}
  .floor{position:absolute;top:452px;left:0;width:1080px;height:840px;}
  .flabel{position:absolute;left:64px;top:640px;font-size:26px;font-weight:700;letter-spacing:3px;
          color:#D4B78A;opacity:0;white-space:nowrap;text-transform:uppercase;}
  .fbar{position:absolute;left:64px;top:700px;width:952px;height:14px;background:#1C2936;opacity:0;}
  .fbar i{display:block;width:100%;height:100%;background:#6EB8A6;transform-origin:left center;}
  .bp{position:absolute;top:34px;right:64px;font-size:18px;letter-spacing:3px;color:#2C3D4E;font-weight:700;}
</style>

<div data-composition-id="sup-b28-@ID@" data-width="1080" data-height="1660"
     style="position:relative;overflow:hidden;width:1080px;height:1660px;background:#090D12;">
  <div class="world" id="world">
    <div class="bp">BEAT @N@ / 7</div>
@BODY@
  </div>
</div>
<script>
(function(){
  var tl=gsap.timeline({paused:true});
  window.__timelines=window.__timelines||{};
  window.__timelines['sup-b28-@ID@']=tl;
  function R(sel,t,d,y){tl.fromTo(sel,{opacity:0,y:(y===undefined?18:y)},{opacity:1,y:0,duration:d||0.55,ease:'power3.out'},t);}
  function W(sel,t){tl.fromTo(sel,{opacity:0},{opacity:1,duration:0.6,ease:'power2.out'},t);}
  function INK(sel,t,d,from){tl.to(sel,{backgroundColor:'#D4B78A',opacity:1,duration:d||0.5,ease:'power2.out',
     stagger:{each:0.012,from:from||'start'}},t);}
  function DIM(sel,t,d){tl.to(sel,{backgroundColor:'#233240',opacity:1,duration:d||0.5,ease:'power2.inOut',
     stagger:{each:0.010,from:'start'}},t);}
  function LAB(sel,txt,color,size,left,top,t){tl.set(sel,{textContent:txt},t);
     tl.set(sel,{color:color,fontSize:size+'px',left:left,top:top},t);
     tl.fromTo(sel,{opacity:0,y:14},{opacity:1,y:0,duration:0.5,ease:'power2.out'},t);}
@TL@
  tl.play();
})();
</script>
</template>
</body>
</html>
'''
