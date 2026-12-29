// A small, local canvas implementation of the linked-dot effect.
(() => {
  const canvas = document.getElementById('particles');
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const root = document.documentElement;
  let width, height, reach, color, pointer, frame, last = 0;
  let points = [];

  function point(x = Math.random()*width, y = Math.random()*height) {
    const angle = Math.random()*Math.PI*2;
    const speed = 9 + Math.random()*16;
    return {x, y, dx:Math.cos(angle)*speed, dy:Math.sin(angle)*speed, r:1 + Math.random()*1.7};
  }

  function draw(dt) {
    ctx.clearRect(0,0,width,height);
    ctx.strokeStyle = ctx.fillStyle = color;
    ctx.lineWidth = 0.9;
    for (const p of points) {
      if (pointer && dt) {
        const x = p.x-pointer.x, y = p.y-pointer.y;
        const dist = Math.hypot(x,y) || 1;
        if (dist < 115) {
          const push = (115-dist)*dt*3/dist;
          p.x += x*push;
          p.y += y*push;
        }
      }
      p.x += p.dx*dt;
      p.y += p.dy*dt;
      if (p.x < 0 || p.x > width) p.dx *= -1;
      if (p.y < 0 || p.y > height) p.dy *= -1;
      p.x = Math.max(0,Math.min(width,p.x));
      p.y = Math.max(0,Math.min(height,p.y));
    }
    for (let i=0; i<points.length; i++) {
      const p = points[i];
      for (let j=0; j<i; j++) {
        const q = points[j];
        const distance = (p.x-q.x)**2+(p.y-q.y)**2;
        if (distance >= reach*reach) continue;
        ctx.globalAlpha = 0.38*(1-Math.sqrt(distance)/reach);
        ctx.beginPath();
        ctx.moveTo(p.x,p.y);
        ctx.lineTo(q.x,q.y);
        ctx.stroke();
      }
      ctx.globalAlpha = 0.72;
      ctx.beginPath();
      ctx.arc(p.x,p.y,p.r,0,Math.PI*2);
      ctx.fill();
    }
  }

  function tick(now) {
    if (now-last >= 32) {
      draw(Math.min(now-last,70)/1000);
      last = now;
    }
    frame = requestAnimationFrame(tick);
  }
  function refresh() {
    cancelAnimationFrame(frame);
    color = getComputedStyle(root).getPropertyValue('--focus').trim();
    pointer = null;
    draw(0);
    if (!document.hidden && !reduce.matches) frame = requestAnimationFrame(tick);
  }
  function resize() {
    width = canvas.clientWidth;
    height = canvas.clientHeight;
    const scale = Math.min(devicePixelRatio,1.5);
    canvas.width = Math.round(width*scale);
    canvas.height = Math.round(height*scale);
    ctx.setTransform(scale,0,0,scale,0,0);
    const count = Math.min(108,Math.max(28,Math.round(width*height/11800)));
    reach = Math.min(215,Math.max(125,Math.sqrt(width*height/count)*1.68));
    points = Array.from({length:count},()=>point());
    refresh();
  }
  window.addEventListener('pointermove', e => {
    if (!reduce.matches && e.pointerType === 'mouse') pointer = {x:e.clientX,y:e.clientY};
  }, {passive:true});
  document.addEventListener('pointerleave', () => {pointer = null;});
  window.addEventListener('click', e => {
    if (reduce.matches || !e.detail || e.target.closest('a,button,dialog,.gallery')) return;
    points.splice(0,3);
    for (let i=0; i<3; i++) points.push(point(e.clientX,e.clientY));
  });
  window.addEventListener('resize', resize);
  document.addEventListener('visibilitychange',refresh);
  reduce.addEventListener('change',refresh);
  new MutationObserver(refresh).observe(root,{attributes:true,attributeFilter:['data-theme']});
  resize();
})();
