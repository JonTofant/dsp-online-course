/* ==========================================================================
   DSP interactive demos — modern replacements for the dead Flash/Java applets.
   Pure vanilla JS + Canvas.  Real DSP maths (convolution, correlation, DFT,
   frequency response, windowed-sinc FIR design) so every plot is genuine.
   Demos: convolution, correlation, polezero, sampling, dft, filter
   ========================================================================== */
(function () {
  "use strict";

  /* ----------------------------------------------------------- i18n ------- */
  var STR = {
    en: {
      play: "Play", pause: "Pause", reset: "Reset", step: "Step", position: "Position n",
      signalX: "Signal x[n]", signalH: "Signal h[n]", output: "Output y[n] = (x ∗ h)[n]",
      product: "x[k]·h[n−k]  (shaded = current sum)", flipped: "h[n−k] (flipped & shifted)",
      addPole: "Add pole", addZero: "Add zero", clear: "Clear", magnitude: "Magnitude |H(e^jω)|",
      phase: "Phase ∠H(e^jω)", zplane: "z-plane", dragHint: "Drag the poles (×) and zeros (○) around the z-plane.",
      poles: "poles", zeros: "zeros", freqIn: "Input frequency", sampleRate: "Sampling rate ƒs",
      reconstruct: "Show reconstruction", continuous: "Continuous signal", samples: "Samples",
      alias: "Perceived (aliased) signal", aliasing: "⚠ Aliasing! ƒ &gt; ƒs/2 (Nyquist). The samples fit a lower-frequency sine.",
      noAlias: "✓ ƒ &lt; ƒs/2 — sampling is above the Nyquist rate, no aliasing.",
      nyquist: "Nyquist ƒs/2", sequence: "Input sequence", length: "Length N", magSpec: "DFT magnitude |X[k]|",
      phaseSpec: "DFT phase ∠X[k]", shift: "Circular shift", filterType: "Filter type",
      lowpass: "Low-pass", highpass: "High-pass", bandpass: "Band-pass", bandstop: "Band-stop",
      cutoff: "Cut-off ƒc", cutoff2: "Upper cut-off", order: "Filter order (taps)", window: "Window",
      impulse: "Impulse response h[n]", magdb: "Magnitude response (dB)",
      rectangular: "Rectangular", hamming: "Hamming", hann: "Hann", blackman: "Blackman",
      shape: "Shape", sine: "Sine", ramp: "Ramp", pulse: "Rectangular pulse", delta: "Unit impulse",
      triangle: "Triangle", expo: "Decaying exp.", samplesN: "n", amp: "amplitude"
    },
    sl: {
      play: "Predvajaj", pause: "Ustavi", reset: "Ponastavi", step: "Korak", position: "Pozicija n",
      signalX: "Signal x[n]", signalH: "Signal h[n]", output: "Izhod y[n] = (x ∗ h)[n]",
      product: "x[k]·h[n−k]  (senčeno = trenutna vsota)", flipped: "h[n−k] (zrcaljen in zamaknjen)",
      addPole: "Dodaj pol", addZero: "Dodaj ničlo", clear: "Počisti", magnitude: "Amplituda |H(e^jω)|",
      phase: "Faza ∠H(e^jω)", zplane: "z-ravnina", dragHint: "Povlecite pole (×) in ničle (○) po z-ravnini.",
      poles: "poli", zeros: "ničle", freqIn: "Vhodna frekvenca", sampleRate: "Frekvenca vzorčenja ƒs",
      reconstruct: "Prikaži rekonstrukcijo", continuous: "Zvezni signal", samples: "Vzorci",
      alias: "Zaznani (aliasni) signal", aliasing: "⚠ Aliasing! ƒ &gt; ƒs/2 (Nyquist). Vzorci ustrezajo nižji frekvenci.",
      noAlias: "✓ ƒ &lt; ƒs/2 — vzorčenje je nad Nyquistovo mejo, ni aliasinga.",
      nyquist: "Nyquist ƒs/2", sequence: "Vhodno zaporedje", length: "Dolžina N", magSpec: "Amplituda DFT |X[k]|",
      phaseSpec: "Faza DFT ∠X[k]", shift: "Krožni zamik", filterType: "Tip filtra",
      lowpass: "Nizko-prepustni", highpass: "Visoko-prepustni", bandpass: "Pasovno-prepustni", bandstop: "Pasovno-zaporni",
      cutoff: "Mejna frekv. ƒc", cutoff2: "Zgornja meja", order: "Red filtra (koef.)", window: "Okno",
      impulse: "Impulzni odziv h[n]", magdb: "Amplitudni odziv (dB)",
      rectangular: "Pravokotno", hamming: "Hamming", hann: "Hann", blackman: "Blackman",
      shape: "Oblika", sine: "Sinus", ramp: "Rampa", pulse: "Pravokotni impulz", delta: "Enotski impulz",
      triangle: "Trikotnik", expo: "Padajoča eksp.", samplesN: "n", amp: "amplituda"
    },
    mk: {
      play: "Пушти", pause: "Пауза", reset: "Ресетирај", step: "Чекор", position: "Позиција n",
      signalX: "Сигнал x[n]", signalH: "Сигнал h[n]", output: "Излез y[n] = (x ∗ h)[n]",
      product: "x[k]·h[n−k]  (засенчено = тековна сума)", flipped: "h[n−k] (превртен и поместен)",
      addPole: "Додај пол", addZero: "Додај нула", clear: "Исчисти", magnitude: "Амплитуда |H(e^jω)|",
      phase: "Фаза ∠H(e^jω)", zplane: "z-рамнина", dragHint: "Влечете ги половите (×) и нулите (○) по z-рамнината.",
      poles: "полови", zeros: "нули", freqIn: "Влезна фреквенција", sampleRate: "Фреквенција на семплирање ƒs",
      reconstruct: "Прикажи реконструкција", continuous: "Континуиран сигнал", samples: "Семпли",
      alias: "Перцепиран (алијас) сигнал", aliasing: "⚠ Алијасинг! ƒ &gt; ƒs/2 (Никвист). Семплите одговараат на пониска фреквенција.",
      noAlias: "✓ ƒ &lt; ƒs/2 — семплирањето е над Никвистовата граница, нема алијасинг.",
      nyquist: "Никвист ƒs/2", sequence: "Влезна секвенца", length: "Должина N", magSpec: "Амплитуда DFT |X[k]|",
      phaseSpec: "Фаза DFT ∠X[k]", shift: "Кружно поместување", filterType: "Тип на филтер",
      lowpass: "Ниско-пропусен", highpass: "Високо-пропусен", bandpass: "Опсег-пропусен", bandstop: "Опсег-запорен",
      cutoff: "Гранична фр. ƒc", cutoff2: "Горна граница", order: "Ред на филтер (коеф.)", window: "Прозорец",
      impulse: "Импулсен одзив h[n]", magdb: "Амплитуден одзив (dB)",
      rectangular: "Правоаголно", hamming: "Hamming", hann: "Hann", blackman: "Blackman",
      shape: "Облик", sine: "Синус", ramp: "Рампа", pulse: "Правоаголен импулс", delta: "Единечен импулс",
      triangle: "Триаголник", expo: "Опаѓачка експ.", samplesN: "n", amp: "амплитуда"
    }
  };
  function lang() {
    var l = (document.documentElement.lang || "en").slice(0, 2).toLowerCase();
    return STR[l] ? l : "en";
  }
  function t(key) { var d = STR[lang()]; return (d && d[key]) || STR.en[key] || key; }

  /* --------------------------------------------------------- theme -------- */
  function cssv(name, fallback) {
    var v = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
    return v || fallback;
  }
  function palette() {
    var dark = (document.documentElement.getAttribute("data-theme") === "dark") ||
      (!document.documentElement.getAttribute("data-theme") &&
        window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
    return {
      dark: dark,
      ink: dark ? "#e7ecf6" : "#1c2333",
      soft: dark ? "#9aa7c2" : "#55607a",
      grid: dark ? "rgba(255,255,255,.07)" : "rgba(20,30,60,.07)",
      axis: dark ? "rgba(255,255,255,.35)" : "rgba(20,30,60,.35)",
      surface: dark ? "#111827" : "#ffffff",
      panel: dark ? "#0f1626" : "#f6f8fc",
      orange: "#ff8a00",
      orange2: "#ffb454",
      navy: dark ? "#7aa2ff" : "#16266b",
      green: "#12b886",
      red: "#e8590c",
      purple: dark ? "#b197fc" : "#6741d9"
    };
  }

  /* --------------------------------------------------------- Axes --------- */
  // Simple 2-D plotting box in device-independent pixels.
  function Axes(ctx, box, xr, yr) {
    this.ctx = ctx; this.box = box; this.xr = xr; this.yr = yr;
  }
  Axes.prototype.mx = function (x) {
    return this.box.x + (x - this.xr[0]) / (this.xr[1] - this.xr[0]) * this.box.w;
  };
  Axes.prototype.my = function (y) {
    return this.box.y + this.box.h - (y - this.yr[0]) / (this.yr[1] - this.yr[0]) * this.box.h;
  };
  Axes.prototype.frame = function (title, p) {
    var c = this.ctx, b = this.box;
    c.save();
    c.fillStyle = p.panel;
    roundRect(c, b.x, b.y, b.w, b.h, 10); c.fill();
    // grid
    c.strokeStyle = p.grid; c.lineWidth = 1;
    var i, gx;
    for (i = 0; i <= 8; i++) {
      gx = b.x + b.w * i / 8;
      c.beginPath(); c.moveTo(gx, b.y); c.lineTo(gx, b.y + b.h); c.stroke();
    }
    for (i = 0; i <= 4; i++) {
      var gy = b.y + b.h * i / 4;
      c.beginPath(); c.moveTo(b.x, gy); c.lineTo(b.x + b.w, gy); c.stroke();
    }
    // zero axes
    c.strokeStyle = p.axis; c.lineWidth = 1.2;
    if (this.yr[0] < 0 && this.yr[1] > 0) {
      var y0 = this.my(0);
      c.beginPath(); c.moveTo(b.x, y0); c.lineTo(b.x + b.w, y0); c.stroke();
    }
    if (this.xr[0] < 0 && this.xr[1] > 0) {
      var x0 = this.mx(0);
      c.beginPath(); c.moveTo(x0, b.y); c.lineTo(x0, b.y + b.h); c.stroke();
    }
    // border
    c.strokeStyle = p.grid; c.lineWidth = 1;
    roundRect(c, b.x, b.y, b.w, b.h, 10); c.stroke();
    // title
    if (title) {
      c.fillStyle = p.soft; c.font = "600 12px " + FONT;
      c.textAlign = "left"; c.textBaseline = "top";
      c.fillText(title, b.x + 4, b.y - 17);
    }
    c.restore();
  };
  Axes.prototype.clip = function () {
    var c = this.ctx, b = this.box; c.save();
    roundRect(c, b.x, b.y, b.w, b.h, 10); c.clip();
  };
  Axes.prototype.unclip = function () { this.ctx.restore(); };
  // discrete stem plot; data = array of {n, v} or values with x=index
  Axes.prototype.stems = function (pts, color, r) {
    var c = this.ctx, y0 = this.my(0);
    c.save();
    c.strokeStyle = color; c.fillStyle = color; c.lineWidth = 2;
    pts.forEach(function (pt) {
      var x = this.mx(pt.x), y = this.my(pt.y);
      c.beginPath(); c.moveTo(x, y0); c.lineTo(x, y); c.stroke();
      c.beginPath(); c.arc(x, y, r || 3.2, 0, 7); c.fill();
    }, this);
    c.restore();
  };
  Axes.prototype.bars = function (pts, color, alpha) {
    var c = this.ctx, y0 = this.my(0);
    var bw = Math.max(2, (this.box.w / (this.xr[1] - this.xr[0])) * 0.5);
    c.save(); c.globalAlpha = alpha == null ? 1 : alpha; c.fillStyle = color;
    pts.forEach(function (pt) {
      var x = this.mx(pt.x), y = this.my(pt.y);
      c.fillRect(x - bw / 2, Math.min(y, y0), bw, Math.abs(y - y0));
    }, this);
    c.restore();
  };
  Axes.prototype.path = function (pts, color, w) {
    var c = this.ctx; c.save();
    c.strokeStyle = color; c.lineWidth = w || 2; c.lineJoin = "round";
    c.beginPath();
    pts.forEach(function (pt, i) {
      var x = this.mx(pt.x), y = this.my(pt.y);
      if (i === 0) c.moveTo(x, y); else c.lineTo(x, y);
    }, this);
    c.stroke(); c.restore();
  };
  Axes.prototype.dots = function (pts, color, r) {
    var c = this.ctx; c.save(); c.fillStyle = color;
    pts.forEach(function (pt) {
      c.beginPath(); c.arc(this.mx(pt.x), this.my(pt.y), r || 3, 0, 7); c.fill();
    }, this);
    c.restore();
  };

  function roundRect(c, x, y, w, h, r) {
    c.beginPath();
    c.moveTo(x + r, y);
    c.arcTo(x + w, y, x + w, y + h, r);
    c.arcTo(x + w, y + h, x, y + h, r);
    c.arcTo(x, y + h, x, y, r);
    c.arcTo(x, y, x + w, y, r);
    c.closePath();
  }
  var FONT = 'system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif';

  /* ---- hi-dpi canvas host -------------------------------------------------*/
  function fitCanvas(canvas, cssW, cssH) {
    var dpr = Math.max(1, Math.min(2.5, window.devicePixelRatio || 1));
    canvas.width = Math.round(cssW * dpr);
    canvas.height = Math.round(cssH * dpr);
    canvas.style.aspectRatio = cssW + " / " + cssH;
    var ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.__cssW = cssW; ctx.__cssH = cssH;
    return ctx;
  }

  /* ---- small control-builder helpers -------------------------------------*/
  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function slider(label, min, max, step, val, oninput) {
    var wrap = el("div", "ctrl");
    var lab = el("label");
    lab.innerHTML = label + ' <span class="val"></span>';
    var span = lab.querySelector(".val");
    var input = el("input"); input.type = "range";
    input.min = min; input.max = max; input.step = step; input.value = val;
    var fmt = function (v) { return (step < 1 ? (+v).toFixed(2) : v); };
    span.textContent = fmt(val);
    input.addEventListener("input", function () { span.textContent = fmt(input.value); oninput(+input.value); });
    wrap.appendChild(lab); wrap.appendChild(input);
    wrap.setValue = function (v) { input.value = v; span.textContent = fmt(v); };
    return wrap;
  }
  function select(label, opts, val, onchange) {
    var wrap = el("div", "ctrl");
    wrap.appendChild(el("label", null, label));
    var sel = el("select");
    opts.forEach(function (o) {
      var op = el("option"); op.value = o.v; op.textContent = o.t;
      if (o.v === val) op.selected = true; sel.appendChild(op);
    });
    sel.addEventListener("change", function () { onchange(sel.value); });
    wrap.appendChild(sel); wrap.sel = sel; return wrap;
  }
  function checkbox(label, val, onchange) {
    var wrap = el("label", "chk");
    var input = el("input"); input.type = "checkbox"; input.checked = val;
    input.addEventListener("change", function () { onchange(input.checked); });
    wrap.appendChild(input); wrap.appendChild(document.createTextNode(" " + label));
    return wrap;
  }
  function button(label, cls, onclick) {
    var b = el("button", "btn" + (cls ? " " + cls : ""), label);
    b.addEventListener("click", onclick); return b;
  }

  // builds the standard stage: {head desc}, controls column, canvas, readout
  function stage(root, opts) {
    root.innerHTML = "";
    var stg = el("div", "demo-stage");
    var head = el("div", "demo-head");
    head.appendChild(el("h2", null, opts.title));
    if (opts.desc) head.appendChild(el("p", null, opts.desc));
    var body = el("div", "demo-body");
    var controls = el("div", "demo-controls");
    var cwrap = el("div", "demo-canvas-wrap");
    var canvas = el("canvas");
    cwrap.appendChild(canvas);
    body.appendChild(controls); body.appendChild(cwrap);
    stg.appendChild(head); stg.appendChild(body);
    var readout = el("div", "demo-readout");
    stg.appendChild(readout);
    root.appendChild(stg);
    return { controls: controls, canvas: canvas, readout: readout };
  }

  /* ===================================================================== *
   *  SIGNAL LIBRARY (shared by convolution / correlation / dft)
   * ===================================================================== */
  function makeSignal(shape, N) {
    var a = [];
    for (var n = 0; n < N; n++) {
      var v = 0;
      switch (shape) {
        case "delta": v = n === 0 ? 1 : 0; break;
        case "pulse": v = n < Math.max(2, Math.round(N / 3)) ? 1 : 0; break;
        case "ramp": v = n < N ? (1 - n / N) : 0; break;
        case "triangle":
          var m = (N - 1) / 2; v = 1 - Math.abs(n - m) / m; break;
        case "expo": v = Math.pow(0.7, n); break;
        case "sine": v = Math.sin(2 * Math.PI * n / (N)) ; break;
        default: v = 1;
      }
      a.push(v);
    }
    return a;
  }
  function convolve(x, h) {
    var y = new Array(x.length + h.length - 1).fill(0);
    for (var n = 0; n < x.length; n++)
      for (var k = 0; k < h.length; k++) y[n + k] += x[n] * h[k];
    return y;
  }

  /* ===================================================================== *
   *  1. CONVOLUTION
   * ===================================================================== */
  function demoConvolution(root) {
    var p, Lx = 6, Lh = 5, shapeX = "pulse", shapeH = "triangle";
    var x = makeSignal(shapeX, Lx), h = makeSignal(shapeH, Lh);
    var y = convolve(x, h);
    var nMax = x.length + h.length - 2;
    var pos = 0, playing = false, raf = null, acc = 0;

    var ui = stage(root, { title: t("output"), desc: t("dragHint") && "" });
    var _pd = root.querySelector(".demo-head p"); if (_pd) _pd.remove();
    root.querySelector(".demo-head h2").textContent = "y[n] = (x ∗ h)[n]";

    var shapes = [
      { v: "pulse", t: t("pulse") }, { v: "triangle", t: t("triangle") },
      { v: "ramp", t: t("ramp") }, { v: "expo", t: t("expo") }, { v: "delta", t: t("delta") }
    ];
    ui.controls.appendChild(select(t("signalX"), shapes, shapeX, function (v) {
      shapeX = v; x = makeSignal(v, Lx); recompute(); }));
    ui.controls.appendChild(select(t("signalH"), shapes, shapeH, function (v) {
      shapeH = v; h = makeSignal(v, Lh); recompute(); }));
    var posSlider = slider(t("position") + " ", 0, nMax, 1, 0, function (v) {
      pos = v; playing = false; playBtn.textContent = "▶ " + t("play"); draw(); });
    ui.controls.appendChild(posSlider);
    var row = el("div", "ctrl-row");
    var playBtn = button("▶ " + t("play"), "primary", toggle);
    row.appendChild(playBtn);
    row.appendChild(button(t("reset"), "", function () { pos = 0; playing = false; playBtn.textContent = "▶ " + t("play"); posSlider.setValue(0); draw(); }));
    ui.controls.appendChild(row);
    ui.controls.appendChild(el("div", "hint", t("product")));

    function recompute() {
      y = convolve(x, h); nMax = x.length + h.length - 2;
      pos = Math.min(pos, nMax); draw();
    }
    function toggle() {
      playing = !playing;
      playBtn.textContent = (playing ? "❚❚ " + t("pause") : "▶ " + t("play"));
      if (playing) { last = performance.now(); loop(); }
    }
    var last = 0;
    function loop() {
      if (!playing) return;
      var now = performance.now(); acc += (now - last); last = now;
      if (acc > 620) { acc = 0; pos++; if (pos > nMax) { pos = 0; } posSlider.setValue(pos); }
      draw();
      raf = requestAnimationFrame(loop);
    }

    function draw() {
      p = palette();
      var W = 640, H = 460, ctx = fitCanvas(ui.canvas, W, H);
      ctx.clearRect(0, 0, W, H);
      var pad = 44, colW = W - pad - 14, rowH = 96, gap = 26;
      var xr = [-1, nMax + 1];
      // Row 1: x[k] and flipped/shifted h[n-k]
      var a1 = new Axes(ctx, { x: pad, y: 22, w: colW, h: rowH }, xr, [-1.15, 1.15]);
      a1.frame(t("signalX") + "  &  " + t("flipped"), p);
      a1.clip();
      a1.stems(x.map(function (v, i) { return { x: i, y: v }; }), p.navy, 3);
      // h[n-k]: value at index k is h[pos-k]
      var hf = [];
      for (var k = -1; k <= nMax + 1; k++) {
        var idx = pos - k;
        if (idx >= 0 && idx < h.length) hf.push({ x: k, y: h[idx] });
      }
      a1.stems(hf, p.orange, 3);
      a1.unclip();

      // Row 2: product x[k]*h[pos-k]
      var a2 = new Axes(ctx, { x: pad, y: 22 + rowH + gap + 18, w: colW, h: rowH }, xr, [-1.15, 1.15]);
      a2.frame(t("product"), p);
      a2.clip();
      var prod = [], sum = 0;
      for (var kk = 0; kk < x.length; kk++) {
        var j = pos - kk;
        if (j >= 0 && j < h.length) { var pv = x[kk] * h[j]; prod.push({ x: kk, y: pv }); sum += pv; }
      }
      a2.bars(prod, p.green, 0.55);
      a2.stems(prod, p.green, 3);
      a2.unclip();

      // Row 3: output y[n] with current sample highlighted
      var a3 = new Axes(ctx, { x: pad, y: 22 + 2 * (rowH + gap) + 30, w: colW, h: rowH + 8 },
        xr, yRange(y));
      a3.frame(t("output"), p);
      a3.clip();
      a3.stems(y.slice(0, pos + 1).map(function (v, i) { return { x: i, y: v }; }), p.soft, 3);
      // current point emphasised
      a3.stems([{ x: pos, y: y[pos] }], p.orange, 5.5);
      a3.unclip();

      ui.readout.innerHTML = "n = <b>" + pos + "</b> &nbsp; y[" + pos + "] = Σ x[k]·h[" + pos +
        "−k] = <b>" + y[pos].toFixed(3) + "</b>";
    }
    function yRange(arr) {
      var mx = Math.max(1, Math.max.apply(null, arr.map(Math.abs)));
      return [-mx * 1.15, mx * 1.15];
    }

    draw();
    return {
      redraw: draw,
      stop: function () { playing = false; if (raf) cancelAnimationFrame(raf); playBtn.textContent = "▶ " + t("play"); }
    };
  }

  /* ===================================================================== *
   *  2. CORRELATION  (cross-correlation, sliding without flip)
   * ===================================================================== */
  function demoCorrelation(root) {
    var p, Lx = 8, Ly = 5, shapeX = "pulse", shapeY = "pulse";
    var x = makeSignal(shapeX, Lx), sig = makeSignal(shapeY, Ly);
    var lagMin = -(Ly - 1), lagMax = Lx - 1;
    var lag = 0, playing = false, raf = null, acc = 0, last = 0;

    var ui = stage(root, { title: "r_xy[ℓ] = Σ x[n]·y[n−ℓ]", desc: "" });
    var _pd = root.querySelector(".demo-head p"); if (_pd) _pd.remove();

    var shapes = [
      { v: "pulse", t: t("pulse") }, { v: "triangle", t: t("triangle") },
      { v: "ramp", t: t("ramp") }, { v: "sine", t: t("sine") }, { v: "expo", t: t("expo") }
    ];
    ui.controls.appendChild(select(t("signalX"), shapes, shapeX, function (v) { shapeX = v; x = makeSignal(v, Lx); recompute(); }));
    ui.controls.appendChild(select("y[n]", shapes, shapeY, function (v) { shapeY = v; sig = makeSignal(v, Ly); recompute(); }));
    var lagS = slider("ℓ ", lagMin, lagMax, 1, 0, function (v) { lag = v; playing = false; playBtn.textContent = "▶ " + t("play"); draw(); });
    ui.controls.appendChild(lagS);
    var row = el("div", "ctrl-row");
    var playBtn = button("▶ " + t("play"), "primary", toggle);
    row.appendChild(playBtn);
    row.appendChild(button(t("reset"), "", function () { lag = 0; playing = false; playBtn.textContent = "▶ " + t("play"); lagS.setValue(0); draw(); }));
    ui.controls.appendChild(row);
    ui.controls.appendChild(el("div", "hint", t("product")));

    function corrAt(l) {
      var s = 0; for (var n = 0; n < x.length; n++) { var j = n - l; if (j >= 0 && j < sig.length) s += x[n] * sig[j]; } return s;
    }
    function fullCorr() { var arr = []; for (var l = lagMin; l <= lagMax; l++) arr.push({ x: l, y: corrAt(l) }); return arr; }
    function recompute() { lagMin = -(sig.length - 1); lagMax = x.length - 1; lag = Math.max(lagMin, Math.min(lagMax, lag)); draw(); }
    function toggle() { playing = !playing; playBtn.textContent = playing ? "❚❚ " + t("pause") : "▶ " + t("play"); if (playing) { lag = lagMin; last = performance.now(); loop(); } }
    function loop() {
      if (!playing) return; var now = performance.now(); acc += now - last; last = now;
      if (acc > 560) { acc = 0; lag++; if (lag > lagMax) lag = lagMin; lagS.setValue(lag); }
      draw(); raf = requestAnimationFrame(loop);
    }

    function draw() {
      p = palette();
      var W = 640, H = 460, ctx = fitCanvas(ui.canvas, W, H);
      ctx.clearRect(0, 0, W, H);
      var pad = 44, colW = W - pad - 14, rowH = 96, gap = 26;
      var xr = [lagMin - 1, lagMax + 1];
      var a1 = new Axes(ctx, { x: pad, y: 22, w: colW, h: rowH }, xr, [-1.15, 1.15]);
      a1.frame(t("signalX") + " (x[n]) & y[n−ℓ]", p); a1.clip();
      a1.stems(x.map(function (v, i) { return { x: i, y: v }; }), p.navy, 3);
      var yf = []; for (var n = lagMin - 1; n <= lagMax + 1; n++) { var j = n - lag; if (j >= 0 && j < sig.length) yf.push({ x: n, y: sig[j] }); }
      a1.stems(yf, p.orange, 3); a1.unclip();

      var a2 = new Axes(ctx, { x: pad, y: 22 + rowH + gap + 18, w: colW, h: rowH }, xr, [-1.15, 1.15]);
      a2.frame(t("product"), p); a2.clip();
      var prod = []; for (var m = 0; m < x.length; m++) { var jj = m - lag; if (jj >= 0 && jj < sig.length) prod.push({ x: m, y: x[m] * sig[jj] }); }
      a2.bars(prod, p.green, 0.55); a2.stems(prod, p.green, 3); a2.unclip();

      var full = fullCorr();
      var a3 = new Axes(ctx, { x: pad, y: 22 + 2 * (rowH + gap) + 30, w: colW, h: rowH + 8 }, xr, yRange(full.map(function (o) { return o.y; })));
      a3.frame("r_xy[ℓ]", p); a3.clip();
      a3.stems(full.filter(function (o) { return o.x <= lag; }), p.soft, 3);
      a3.stems([{ x: lag, y: corrAt(lag) }], p.orange, 5.5); a3.unclip();

      ui.readout.innerHTML = "ℓ = <b>" + lag + "</b> &nbsp; r_xy[" + lag + "] = <b>" + corrAt(lag).toFixed(3) + "</b>";
    }
    function yRange(a) { var mx = Math.max(1, Math.max.apply(null, a.map(Math.abs))); return [-mx * 1.15, mx * 1.15]; }

    draw();
    return { redraw: draw, stop: function () { playing = false; if (raf) cancelAnimationFrame(raf); playBtn.textContent = "▶ " + t("play"); } };
  }

  /* ===================================================================== *
   *  3. POLE-ZERO  (draggable, live frequency response)
   * ===================================================================== */
  function demoPoleZero(root) {
    var p;
    // stored as complex {re,im}; conjugate partner auto-added for realness
    var poles = [{ re: 0.6, im: 0.5 }, { re: 0.6, im: -0.5 }];
    var zeros = [{ re: -0.8, im: 0 }];
    var drag = null;

    var ui = stage(root, { title: t("zplane") + " → H(e^jω)", desc: t("dragHint") });
    var row = el("div", "ctrl-row");
    row.appendChild(button("＋ " + t("addPole"), "", function () { poles.push({ re: 0.3, im: 0.3 }); draw(); }));
    row.appendChild(button("＋ " + t("addZero"), "", function () { zeros.push({ re: 0.3, im: -0.3 }); draw(); }));
    ui.controls.appendChild(row);
    ui.controls.appendChild(button(t("clear"), "", function () { poles = []; zeros = []; draw(); }));
    ui.controls.appendChild(el("div", "hint",
      "× = " + t("poles") + " · ○ = " + t("zeros") + "<br>" + t("dragHint") +
      " <b>Double-click</b> to remove."));

    // geometry of z-plane box
    var zbox;
    function toScreen(c) { return { x: zbox.cx + c.re * zbox.r, y: zbox.cy - c.im * zbox.r }; }
    function toZ(px, py) { return { re: (px - zbox.cx) / zbox.r, im: -(py - zbox.cy) / zbox.r }; }

    // frequency response magnitude & phase
    function response(w) {
      var znum = { re: 0, im: 0 }; // product of (e^jw - z)
      var re = Math.cos(w), im = Math.sin(w);
      var num = { re: 1, im: 0 }, den = { re: 1, im: 0 };
      zeros.forEach(function (z) { num = cmul(num, { re: re - z.re, im: im - z.im }); });
      poles.forEach(function (pl) { den = cmul(den, { re: re - pl.re, im: im - pl.im }); });
      var H = cdiv(num, den);
      return { mag: Math.hypot(H.re, H.im), ph: Math.atan2(H.im, H.re) };
    }
    function cmul(a, b) { return { re: a.re * b.re - a.im * b.im, im: a.re * b.im + a.im * b.re }; }
    function cdiv(a, b) { var d = b.re * b.re + b.im * b.im || 1e-9; return { re: (a.re * b.re + a.im * b.im) / d, im: (a.im * b.re - a.re * b.im) / d }; }

    function draw() {
      p = palette();
      var W = 660, H = 440, ctx = fitCanvas(ui.canvas, W, H);
      ctx.clearRect(0, 0, W, H);
      // left: z-plane square
      var side = Math.min(300, H - 40);
      zbox = { cx: 20 + side / 2, cy: 20 + side / 2, r: side / 2 * 0.82, x: 20, y: 20, side: side };
      var a = new Axes(ctx, { x: 20, y: 20, w: side, h: side }, [-1.5, 1.5], [-1.5, 1.5]);
      a.frame(t("zplane"), p);
      // unit circle
      ctx.save();
      ctx.strokeStyle = p.orange; ctx.lineWidth = 1.6; ctx.setLineDash([5, 4]);
      ctx.beginPath(); ctx.arc(zbox.cx, zbox.cy, zbox.r, 0, 7); ctx.stroke();
      ctx.setLineDash([]);
      // markers
      zeros.forEach(function (z) { drawMarker(ctx, toScreen(z), "o", p.navy); });
      poles.forEach(function (pl) { drawMarker(ctx, toScreen(pl), "x", p.red); });
      ctx.restore();

      // right: magnitude (top) + phase (bottom)
      var rx = 20 + side + 26, rw = W - rx - 14;
      var samples = 220, mags = [], phs = [], maxMag = 0.001;
      for (var i = 0; i <= samples; i++) {
        var w = Math.PI * i / samples;
        var r = response(w); mags.push(r.mag); phs.push(r.ph);
        if (r.mag < 40) maxMag = Math.max(maxMag, r.mag);
      }
      var am = new Axes(ctx, { x: rx, y: 26, w: rw, h: 170 }, [0, 1], [0, maxMag * 1.1]);
      am.frame(t("magnitude"), p); am.clip();
      am.path(mags.map(function (v, i) { return { x: i / samples, y: Math.min(v, maxMag * 1.1) }; }), p.orange, 2.4);
      am.unclip();
      labelAxisW(ctx, am, p);
      var apx = new Axes(ctx, { x: rx, y: 26 + 170 + 40, w: rw, h: 150 }, [0, 1], [-Math.PI, Math.PI]);
      apx.frame(t("phase") + "  (−π…π)", p); apx.clip();
      apx.path(phs.map(function (v, i) { return { x: i / samples, y: v }; }), p.purple, 2.2);
      apx.unclip();
      labelAxisW(ctx, apx, p);

      ui.readout.innerHTML = poles.length + " " + t("poles") + " · " + zeros.length + " " + t("zeros") +
        " &nbsp; H(z) = Π(z−zₖ) / Π(z−pₖ)";
    }
    function labelAxisW(ctx, ax, p) {
      ctx.save(); ctx.fillStyle = p.soft; ctx.font = "11px " + FONT; ctx.textAlign = "center"; ctx.textBaseline = "top";
      ["0", "π/2", "π"].forEach(function (s, i) { ctx.fillText(s, ax.mx(i / 2), ax.box.y + ax.box.h + 4); });
      ctx.fillText("ω", ax.box.x + ax.box.w, ax.box.y + ax.box.h + 4); ctx.restore();
    }
    function drawMarker(ctx, s, kind, color) {
      ctx.save(); ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = 2.4;
      if (kind === "x") {
        ctx.beginPath(); ctx.moveTo(s.x - 7, s.y - 7); ctx.lineTo(s.x + 7, s.y + 7);
        ctx.moveTo(s.x + 7, s.y - 7); ctx.lineTo(s.x - 7, s.y + 7); ctx.stroke();
      } else {
        ctx.beginPath(); ctx.arc(s.x, s.y, 7, 0, 7); ctx.stroke();
      }
      ctx.restore();
    }

    // interaction
    function hit(px, py) {
      var all = poles.map(function (o, i) { return { o: o, arr: poles, i: i }; })
        .concat(zeros.map(function (o, i) { return { o: o, arr: zeros, i: i }; }));
      for (var k = 0; k < all.length; k++) {
        var s = toScreen(all[k].o);
        if (Math.hypot(s.x - px, s.y - py) < 12) return all[k];
      }
      return null;
    }
    function evtPos(e) {
      var rect = ui.canvas.getBoundingClientRect();
      var scaleX = ui.canvas.getContext("2d").__cssW / rect.width;
      var cx = (e.touches ? e.touches[0].clientX : e.clientX) - rect.left;
      var cy = (e.touches ? e.touches[0].clientY : e.clientY) - rect.top;
      return { x: cx * scaleX, y: cy * scaleX };
    }
    ui.canvas.addEventListener("pointerdown", function (e) {
      var pt = evtPos(e); var h = hit(pt.x, pt.y);
      if (h) { drag = h; ui.canvas.setPointerCapture(e.pointerId); }
    });
    ui.canvas.addEventListener("pointermove", function (e) {
      if (!drag) return; var pt = evtPos(e); var z = toZ(pt.x, pt.y);
      drag.o.re = Math.max(-1.5, Math.min(1.5, z.re));
      drag.o.im = Math.max(-1.5, Math.min(1.5, z.im));
      draw();
    });
    ui.canvas.addEventListener("pointerup", function () { drag = null; });
    ui.canvas.addEventListener("dblclick", function (e) {
      var pt = evtPos(e); var h = hit(pt.x, pt.y);
      if (h) { h.arr.splice(h.i, 1); draw(); }
    });

    draw();
    return { redraw: draw, stop: function () { drag = null; } };
  }

  /* ===================================================================== *
   *  4. SAMPLING / ALIASING
   * ===================================================================== */
  function demoSampling(root) {
    var p, f = 3, fs = 20, showRecon = true;
    var ui = stage(root, { title: t("continuous") + " → " + t("samples"), desc: "" });
    var _pd = root.querySelector(".demo-head p"); if (_pd) _pd.remove();
    var fS = slider(t("freqIn") + " ƒ (Hz) ", 1, 18, 0.5, f, function (v) { f = v; draw(); });
    var fsS = slider(t("sampleRate") + " (Hz) ", 4, 40, 1, fs, function (v) { fs = v; draw(); });
    ui.controls.appendChild(fS); ui.controls.appendChild(fsS);
    ui.controls.appendChild(checkbox(t("reconstruct"), showRecon, function (v) { showRecon = v; draw(); }));
    var noticeBox = el("div", "hint"); ui.controls.appendChild(noticeBox);

    function draw() {
      p = palette();
      var W = 660, H = 380, ctx = fitCanvas(ui.canvas, W, H);
      ctx.clearRect(0, 0, W, H);
      var pad = 40, T = 1; // one second window
      var a = new Axes(ctx, { x: pad, y: 26, w: W - pad - 16, h: H - 70 }, [0, T], [-1.25, 1.25]);
      a.frame(t("continuous") + " ƒ=" + f + "Hz · ƒs=" + fs + "Hz", p);
      a.clip();
      // continuous original
      var orig = []; for (var i = 0; i <= 600; i++) { var x = T * i / 600; orig.push({ x: x, y: Math.sin(2 * Math.PI * f * x) }); }
      a.path(orig, p.navy, 2);
      // samples
      var samp = []; var ns = Math.floor(fs * T);
      for (var k = 0; k <= ns; k++) { var xt = k / fs; if (xt <= T) samp.push({ x: xt, y: Math.sin(2 * Math.PI * f * xt) }); }
      a.stems(samp, p.orange, 4);
      // aliased / reconstructed frequency (apparent)
      var fa = aliasFreq(f, fs);
      if (showRecon) {
        var rec = []; for (var j = 0; j <= 600; j++) { var xr = T * j / 600; rec.push({ x: xr, y: Math.sin(2 * Math.PI * fa.f * xr + fa.ph) }); }
        a.path(rec, p.red, 2);
      }
      a.unclip();
      // legend
      legend(ctx, a.box.x + 8, a.box.y + a.box.h - 54, [
        [p.navy, t("continuous") + " (" + f + " Hz)"],
        [p.orange, t("samples") + " (" + fs + " Hz)"],
        showRecon ? [p.red, t("alias") + " (" + fa.f.toFixed(1) + " Hz)"] : null
      ], p);

      var aliasing = f > fs / 2 + 1e-9;
      noticeBox.innerHTML = aliasing ? t("aliasing") : t("noAlias");
      noticeBox.style.color = aliasing ? p.red : p.green;
      ui.readout.innerHTML = t("nyquist") + " = <b>" + (fs / 2) + " Hz</b> &nbsp;·&nbsp; " +
        (aliasing ? "apparent ƒ ≈ <b>" + fa.f.toFixed(2) + " Hz</b>" : "no aliasing");
    }
    function aliasFreq(f, fs) {
      // fold frequency into [0, fs/2]
      var fmod = f % fs; if (fmod > fs / 2) { return { f: fs - fmod, ph: Math.PI }; }
      return { f: fmod, ph: 0 };
    }
    function legend(ctx, x, y, items, p) {
      ctx.save(); ctx.font = "12px " + FONT; ctx.textBaseline = "middle";
      items.filter(Boolean).forEach(function (it, i) {
        var yy = y + i * 17;
        ctx.strokeStyle = it[0]; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, yy); ctx.lineTo(x + 22, yy); ctx.stroke();
        ctx.fillStyle = p.ink; ctx.textAlign = "left"; ctx.fillText(it[1], x + 28, yy);
      });
      ctx.restore();
    }
    draw();
    return { redraw: draw, stop: function () {} };
  }

  /* ===================================================================== *
   *  5. DFT PROPERTIES
   * ===================================================================== */
  function demoDFT(root) {
    var p, N = 16, shape = "sine", shiftK = 0, k0 = 2;
    var ui = stage(root, { title: "DFT: x[n] → X[k]", desc: "" });
    var _pd = root.querySelector(".demo-head p"); if (_pd) _pd.remove();
    var shapes = [
      { v: "sine", t: t("sine") }, { v: "pulse", t: t("pulse") }, { v: "triangle", t: t("triangle") },
      { v: "delta", t: t("delta") }, { v: "ramp", t: t("ramp") }, { v: "expo", t: t("expo") }
    ];
    ui.controls.appendChild(select(t("shape"), shapes, shape, function (v) { shape = v; draw(); }));
    var Ns = slider(t("length") + " ", 8, 32, 1, N, function (v) { N = v; shiftK = Math.min(shiftK, N - 1); draw(); });
    ui.controls.appendChild(Ns);
    var shiftS = slider(t("shift") + " (n₀) ", 0, N - 1, 1, 0, function (v) { shiftK = v; draw(); });
    ui.controls.appendChild(shiftS);
    ui.controls.appendChild(el("div", "hint", "A circular time-shift changes only the phase, never the magnitude — watch |X[k]| stay fixed while ∠X[k] tilts."));

    function signal() {
      var a = [];
      for (var n = 0; n < N; n++) {
        var m = (n - shiftK + N * 4) % N, v = 0;
        switch (shape) {
          case "sine": v = Math.sin(2 * Math.PI * k0 * m / N); break;
          case "pulse": v = m < Math.max(2, Math.round(N / 4)) ? 1 : 0; break;
          case "triangle": var c = (N - 1) / 2; v = 1 - Math.abs(m - c) / c; break;
          case "delta": v = m === 0 ? 1 : 0; break;
          case "ramp": v = 1 - m / N; break;
          case "expo": v = Math.pow(0.8, m); break;
        }
        a.push(v);
      }
      return a;
    }
    function dft(x) {
      var re = [], im = [];
      for (var k = 0; k < x.length; k++) {
        var sr = 0, si = 0;
        for (var n = 0; n < x.length; n++) { var ang = -2 * Math.PI * k * n / x.length; sr += x[n] * Math.cos(ang); si += x[n] * Math.sin(ang); }
        re.push(sr); im.push(si);
      }
      return { re: re, im: im };
    }
    function draw() {
      p = palette();
      var W = 660, H = 440, ctx = fitCanvas(ui.canvas, W, H);
      ctx.clearRect(0, 0, W, H);
      var x = signal(), X = dft(x);
      var pad = 40, colW = W - pad - 14, rowH = 108, gap = 30;
      var a1 = new Axes(ctx, { x: pad, y: 24, w: colW, h: rowH }, [-1, N], [-1.15, 1.15]);
      a1.frame(t("sequence") + " x[n]", p); a1.clip();
      a1.stems(x.map(function (v, i) { return { x: i, y: v }; }), p.navy, 3.2); a1.unclip();

      var mag = X.re.map(function (r, i) { return Math.hypot(r, X.im[i]); });
      var mmax = Math.max(1, Math.max.apply(null, mag));
      var a2 = new Axes(ctx, { x: pad, y: 24 + rowH + gap, w: colW, h: rowH }, [-1, N], [0, mmax * 1.12]);
      a2.frame(t("magSpec"), p); a2.clip();
      a2.stems(mag.map(function (v, i) { return { x: i, y: v }; }), p.orange, 3.2); a2.unclip();

      var ph = X.re.map(function (r, i) { return Math.abs(mag[i]) < 1e-6 ? 0 : Math.atan2(X.im[i], r); });
      var a3 = new Axes(ctx, { x: pad, y: 24 + 2 * (rowH + gap), w: colW, h: rowH }, [-1, N], [-Math.PI, Math.PI]);
      a3.frame(t("phaseSpec") + "  (−π…π)", p); a3.clip();
      a3.stems(ph.map(function (v, i) { return { x: i, y: v }; }), p.purple, 3.2); a3.unclip();

      ui.readout.innerHTML = "N = <b>" + N + "</b> · " + t("shift") + " n₀ = <b>" + shiftK + "</b>";
    }
    draw();
    return { redraw: draw, stop: function () {} };
  }

  /* ===================================================================== *
   *  6. FIR FILTER DESIGN  (windowed-sinc)
   * ===================================================================== */
  function demoFilter(root) {
    var p, type = "lowpass", fc = 0.25, fc2 = 0.4, M = 40, win = "hamming";
    var ui = stage(root, { title: "FIR — " + t("window") + " design", desc: "" });
    var _pd = root.querySelector(".demo-head p"); if (_pd) _pd.remove();
    ui.controls.appendChild(select(t("filterType"), [
      { v: "lowpass", t: t("lowpass") }, { v: "highpass", t: t("highpass") },
      { v: "bandpass", t: t("bandpass") }, { v: "bandstop", t: t("bandstop") }
    ], type, function (v) { type = v; fc2ctrl.style.display = (v === "bandpass" || v === "bandstop") ? "" : "none"; draw(); }));
    var fcS = slider(t("cutoff") + " (×π) ", 0.05, 0.9, 0.01, fc, function (v) { fc = v; draw(); });
    ui.controls.appendChild(fcS);
    var fc2ctrl = slider(t("cutoff2") + " (×π) ", 0.1, 0.95, 0.01, fc2, function (v) { fc2 = v; draw(); });
    fc2ctrl.style.display = "none";
    ui.controls.appendChild(fc2ctrl);
    ui.controls.appendChild(slider(t("order") + " ", 8, 80, 2, M, function (v) { M = v; draw(); }));
    ui.controls.appendChild(select(t("window"), [
      { v: "rect", t: t("rectangular") }, { v: "hann", t: t("hann") },
      { v: "hamming", t: t("hamming") }, { v: "blackman", t: t("blackman") }
    ], win, function (v) { win = v; draw(); }));

    function windowFn(n, N) {
      var a = 2 * Math.PI * n / (N - 1);
      switch (win) {
        case "hann": return 0.5 - 0.5 * Math.cos(a);
        case "hamming": return 0.54 - 0.46 * Math.cos(a);
        case "blackman": return 0.42 - 0.5 * Math.cos(a) + 0.08 * Math.cos(2 * a);
        default: return 1;
      }
    }
    function sinc(x) { return x === 0 ? 1 : Math.sin(Math.PI * x) / (Math.PI * x); }
    function design() {
      var N = M + 1, h = [], mid = (N - 1) / 2;
      for (var n = 0; n < N; n++) {
        var k = n - mid, v;
        // normalized cutoff expressed as a fraction of π (Nyquist = 1)
        var f1 = fc, f2 = fc2;
        if (type === "lowpass") v = f1 * sinc(f1 * k);
        else if (type === "highpass") v = sinc(k) - f1 * sinc(f1 * k);
        else if (type === "bandpass") v = f2 * sinc(f2 * k) - f1 * sinc(f1 * k);
        else v = sinc(k) - (f2 * sinc(f2 * k) - f1 * sinc(f1 * k));
        v *= windowFn(n, N);
        h.push(v);
      }
      return h;
    }
    function freqResp(h) {
      var pts = 300, out = [];
      for (var i = 0; i <= pts; i++) {
        var w = Math.PI * i / pts, re = 0, im = 0;
        for (var n = 0; n < h.length; n++) { re += h[n] * Math.cos(-w * n); im += h[n] * Math.sin(-w * n); }
        var mag = Math.hypot(re, im);
        out.push({ x: i / pts, y: 20 * Math.log10(mag + 1e-6) });
      }
      return out;
    }
    function draw() {
      p = palette();
      var W = 660, H = 430, ctx = fitCanvas(ui.canvas, W, H);
      ctx.clearRect(0, 0, W, H);
      var h = design(), fr = freqResp(h);
      var pad = 44, colW = W - pad - 16;
      var hmax = Math.max.apply(null, h.map(Math.abs)) || 1;
      var a1 = new Axes(ctx, { x: pad, y: 24, w: colW, h: 150 }, [-1, h.length], [-hmax * 1.15, hmax * 1.15]);
      a1.frame(t("impulse") + " (" + h.length + " taps)", p); a1.clip();
      a1.stems(h.map(function (v, i) { return { x: i, y: v }; }), p.orange, 3); a1.unclip();

      var a2 = new Axes(ctx, { x: pad, y: 24 + 150 + 42, w: colW, h: 170 }, [0, 1], [-80, 10]);
      a2.frame(t("magdb"), p); a2.clip();
      // passband guide line at 0 dB and -3
      a2.path(fr.map(function (o) { return { x: o.x, y: Math.max(-80, o.y) }; }), p.navy, 2.2);
      a2.unclip();
      // cutoff markers
      ctx.save(); ctx.strokeStyle = p.red; ctx.setLineDash([4, 4]); ctx.lineWidth = 1.3;
      [fc, (type === "bandpass" || type === "bandstop") ? fc2 : null].forEach(function (f) {
        if (f == null) return; var xx = a2.mx(f);
        ctx.beginPath(); ctx.moveTo(xx, a2.box.y); ctx.lineTo(xx, a2.box.y + a2.box.h); ctx.stroke();
      });
      ctx.setLineDash([]); ctx.restore();
      ctx.save(); ctx.fillStyle = p.soft; ctx.font = "11px " + FONT; ctx.textAlign = "center"; ctx.textBaseline = "top";
      ["0", "0.25π", "0.5π", "0.75π", "π"].forEach(function (s, i) { ctx.fillText(s, a2.mx(i / 4), a2.box.y + a2.box.h + 4); });
      ctx.restore();

      ui.readout.innerHTML = t("filterType") + ": <b>" + t(type) + "</b> · " + t("window") + ": <b>" + t(win === "rect" ? "rectangular" : win) +
        "</b> · " + h.length + " taps";
    }
    draw();
    return { redraw: draw, stop: function () {} };
  }

  /* ===================================================================== *
   *  REGISTRY & LIFECYCLE
   * ===================================================================== */
  var FACTORY = {
    convolution: demoConvolution,
    correlation: demoCorrelation,
    polezero: demoPoleZero,
    sampling: demoSampling,
    dft: demoDFT,
    filter: demoFilter
  };
  var instances = {};

  function build(id) {
    var root = document.querySelector('[data-demo="' + id + '"]');
    if (!root || !FACTORY[id]) return;
    if (instances[id]) { instances[id].stop && instances[id].stop(); }
    instances[id] = FACTORY[id](root);
  }

  window.DSPDemos = {
    activate: function (id) {
      // stop others (halt animations off-screen)
      Object.keys(instances).forEach(function (k) { if (k !== id && instances[k] && instances[k].stop) instances[k].stop(); });
      if (!instances[id]) build(id); else instances[id].redraw && instances[id].redraw();
    },
    init: function () {
      // build the first / hash-selected one; others build lazily on activate
      var hash = (location.hash || "").replace("#", "");
      if (hash && FACTORY[hash]) build(hash);
    }
  };

  // redraw current on theme change
  window.addEventListener("themechange", function () {
    Object.keys(instances).forEach(function (k) { if (instances[k] && instances[k].redraw) instances[k].redraw(); });
  });
  // responsive redraw
  var rt;
  window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () {
    Object.keys(instances).forEach(function (k) { var vis = document.querySelector('[data-tab-panel][data-tab-panel]'); if (instances[k] && instances[k].redraw) instances[k].redraw(); });
  }, 180); });

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", window.DSPDemos.init);
  else window.DSPDemos.init();
})();
