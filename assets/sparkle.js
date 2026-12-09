// Sparkle cursor. COLOUR: "random" (dreamy palette) or any CSS colour like "gold" or "#f0f"
var COLOUR = "random";
var PALETTE = ["#ff7ac8", "#a98bff", "#ffc94d", "#5fd6e6", "#ff9ecf", "#ffffff"];
var MAX = 180;

(function () {
  var canvas = document.getElementById("sparkle");
  var ctx = canvas.getContext("2d");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var parts = [], lx = -99, ly = -99;
  var touching = false, tx = 0, ty = 0, lastTouch = 0, running = false;

  function resize() {
    var d = window.devicePixelRatio || 1;
    canvas.width = innerWidth * d;
    canvas.height = innerHeight * d;
    ctx.setTransform(d, 0, 0, d, 0, 0);
  }
  resize();
  addEventListener("resize", resize);

  function colour() {
    return COLOUR === "random" ? PALETTE[Math.floor(Math.random() * PALETTE.length)] : COLOUR;
  }
  function spawn(x, y, jitter) {
    if (parts.length >= MAX) return;
    start();
    parts.push({
      x: x + (Math.random() - 0.5) * jitter, y: y + (Math.random() - 0.5) * jitter + 1,
      vx: (Math.random() - 0.5) * 0.8, vy: 0.8 + Math.random() * 2.5,
      life: 50 + Math.floor(Math.random() * 15), c: colour()
    });
  }

  // Mouse
  addEventListener("pointermove", function (e) {
    if (reduce || e.pointerType === "touch") return;
    if (Math.hypot(e.clientX - lx, e.clientY - ly) < 4) return;
    lx = e.clientX; ly = e.clientY;
    spawn(lx, ly, 0);
  });

  // Touch: sparkles keep flowing while a finger is down, even while scrolling
  function touchAt(e) {
    var t = e.touches[0];
    if (!t) return;
    touching = true; tx = t.clientX; ty = t.clientY; lastTouch = Date.now(); start();
  }
  function touchStop(e) { if (!e.touches || !e.touches.length) touching = false; }
  function stopAll() { touching = false; }
  addEventListener('pointerup', function (e) { if (e.pointerType === 'touch') stopAll(); }, { passive: true });
  addEventListener('pointercancel', stopAll, { passive: true });
  addEventListener('blur', stopAll);
  document.addEventListener('visibilitychange', stopAll);
  addEventListener('pagehide', stopAll);
  addEventListener('contextmenu', stopAll);
  addEventListener("touchstart", touchAt, { passive: true });
  addEventListener("touchmove", touchAt, { passive: true });
  addEventListener("touchend", touchStop, { passive: true });
  addEventListener("touchcancel", touchStop, { passive: true });

  function start() { if (!running) { running = true; requestAnimationFrame(frame); } }
  function frame() {
    if (touching && Date.now() - lastTouch > 1500) touching = false;
    if (touching && !reduce) { spawn(tx, ty, 14); spawn(tx, ty, 14); }
    ctx.clearRect(0, 0, innerWidth, innerHeight);
    for (var i = parts.length - 1; i >= 0; i--) {
      var p = parts[i];
      p.life--;
      if (p.life <= 0 || p.y > innerHeight) { parts.splice(i, 1); continue; }
      p.x += p.vx; p.y += p.vy;
      ctx.fillStyle = p.c;
      if (p.life > 28) {
        ctx.fillRect(p.x - 2.5, p.y - 0.5, 5, 1);
        ctx.fillRect(p.x - 0.5, p.y - 2.5, 1, 5);
      } else {
        var s = p.life > 14 ? 1.5 : 1;
        ctx.fillRect(p.x - s / 2, p.y - s / 2, s, s);
      }
    }
    if (parts.length || touching) requestAnimationFrame(frame); else { running = false; ctx.clearRect(0, 0, innerWidth, innerHeight); }
  }
})();
