/* ==========================================================================
   PHYSICA — Interactive 3D Physics Sculptures (WebGL)
   6 selectable real-time forms across General Relativity, Quantum, QFT, EM, Waves & Qubits.
   ========================================================================== */
(function () {
  "use strict";

  const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function canWebGL() {
    if (!window.THREE) return false;
    try {
      const c = document.createElement("canvas");
      return !!(c.getContext("webgl2") || c.getContext("webgl"));
    } catch (e) { return false; }
  }

  function isDark() {
    return document.documentElement.getAttribute("data-theme") === "dark";
  }

  const FORMS = [
    { eq: "ds² = −(1 − rₛ/r)c²dt² + (1 − rₛ/r)⁻¹dr² + r²dΩ²", href: "physics-reader.html#ch29", link: "Read Ch. 29 · General Relativity →", acc: 0xdfab4e, sec: 0x1b4d7e },
    { eq: "ψ₃,₂,₀(r,θ,φ) ∝ r² e^(−r/3a₀) (3 cos²θ − 1)", href: "physics-reader.html#ch19", link: "Read Ch. 19 · Atomic Orbitals →", acc: 0x5b3cc4, sec: 0x1d6b59 },
    { eq: "V(φ) = −μ²|φ|² + λ|φ|⁴  (Spontaneous Symmetry Breaking)", href: "physics-reader.html#ch32", link: "Read Ch. 32 · Standard Model →", acc: 0xb33224, sec: 0x1b4d7e },
    { eq: "∇ × B = μ₀J + μ₀ε₀∂ₜE  (Dipole & Toroidal Flux)", href: "physics-reader.html#ch14", link: "Read Ch. 14 · Magnetostatics →", acc: 0x1b4d7e, sec: 0x1d6b59 },
    { eq: "u(r,θ,t) = Jₘ(kₘₙ r) cos(mθ) cos(ωₘₙ t)", href: "physics-reader.html#ch8", link: "Read Ch. 8 · Wave Physics →", acc: 0x1d6b59, sec: 0x1b4d7e },
    { eq: "|ψ⟩ = cos(θ/2)|0⟩ + e^(iφ) sin(θ/2)|1⟩  (Bloch Qubit)", href: "physics-reader.html#ch22", link: "Read Ch. 22 · Quantum Info →", acc: 0xb33224, sec: 0x5b3cc4 }
  ];

  function init() {
    const canvas = document.getElementById("physShowcaseCanvas");
    if (!canvas || !canWebGL()) return;
    const stage = canvas.closest(".showcase-stage") || canvas.parentElement;

    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true, powerPreference: "high-performance" });
    } catch (e) { return; }

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.outputEncoding = THREE.sRGBEncoding;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(36, 1.15, 0.1, 100);
    camera.position.set(0, 0.6, 7.1);
    camera.lookAt(0, 0, 0);

    const root = new THREE.Group();
    scene.add(root);

    const vs = /* glsl */ `
      uniform float uTime;
      uniform float uMode;
      varying vec3 vNormal;
      varying vec3 vWorldPos;
      varying vec2 vUv;
      varying float vElev;
      const float PI = 3.14159265359;

      vec3 evalF(vec2 uv, float m, float t) {
        if (m < 0.5) {
          // 0: Flamm's Paraboloid Gravity Well
          float r = 0.42 + uv.x * 2.35;
          float a = uv.y * 2.0 * PI;
          float y = -1.65 / (r + 0.15) + 0.58 + 0.04 * sin(r * 5.0 - t * 2.0);
          return vec3(r * cos(a), y, r * sin(a));
        }
        if (m < 1.5) {
          // 1: Hydrogen 3d_z2 Orbital Lobe
          float th = uv.y * PI;
          float ph = uv.x * 2.0 * PI;
          float y30 = abs(3.0 * cos(th) * cos(th) - 1.0);
          float r = 0.25 + 1.15 * y30 * (1.0 + 0.08 * sin(t * 2.0 + th * 4.0));
          return vec3(r * sin(th) * cos(ph), r * cos(th), r * sin(th) * sin(ph));
        }
        if (m < 2.5) {
          // 2: Higgs Mexican-Hat Potential V(phi)
          float r = uv.x * 2.15;
          float a = uv.y * 2.0 * PI;
          float y = -1.35 * r * r + 0.36 * r * r * r * r + 0.45 + 0.06 * sin(a * 2.0 + t * 1.4) * r;
          return vec3(r * cos(a), y, r * sin(a));
        }
        if (m < 3.5) {
          // 3: Magnetic Dipole Toroidal Field Surface
          float u = uv.x * 2.0 * PI;
          float v = uv.y * 2.0 * PI;
          float R = 1.15 + 0.85 * sin(v) * sin(v);
          vec3 p = vec3(R * cos(u), 0.95 * cos(v) * sin(v), R * sin(u));
          return p * 1.1;
        }
        if (m < 4.5) {
          // 4: Standing Membrane Wave Mode
          float x = (uv.x - 0.5) * 3.5;
          float z = (uv.y - 0.5) * 3.5;
          float y = 0.62 * sin(x * 2.2) * sin(z * 2.2) * cos(t * 2.2) * exp(-(x * x + z * z) * 0.08);
          return vec3(x, y, z);
        }
        // 5: Bloch Sphere
        float th = uv.y * PI;
        float ph = uv.x * 2.0 * PI;
        float rad = 1.48 + 0.04 * sin(th * 6.0 + t * 1.6) * cos(ph * 4.0);
        return vec3(rad * sin(th) * cos(ph), rad * cos(th), rad * sin(th) * sin(ph));
      }

      void main() {
        vUv = uv;
        vec3 p = evalF(uv, uMode, uTime);
        float e = 0.004;
        vec3 pu = evalF(uv + vec2(e, 0.0), uMode, uTime);
        vec3 pv = evalF(uv + vec2(0.0, e), uMode, uTime);
        vec3 N = normalize(cross(pu - p, pv - p));
        vElev = p.y;
        vNormal = normalize(normalMatrix * N);
        vec4 wp = modelMatrix * vec4(p, 1.0);
        vWorldPos = wp.xyz;
        gl_Position = projectionMatrix * viewMatrix * wp;
      }
    `;

    const fs = /* glsl */ `
      uniform float uDark;
      uniform vec3 uAccent;
      uniform vec3 uSec;
      varying vec3 vNormal;
      varying vec3 vWorldPos;
      varying vec2 vUv;
      varying float vElev;

      void main() {
        vec3 N = normalize(vNormal);
        if (!gl_FrontFacing) N = -N;
        vec3 V = normalize(cameraPosition - vWorldPos);
        float NoV = clamp(dot(N, V), 0.0, 1.0);
        float fres = pow(1.0 - NoV, 2.4);
        vec3 L1 = normalize(vec3(-2.5, 3.4, 3.5));
        float d1 = max(dot(N, L1), 0.0);
        float spec = pow(max(dot(N, normalize(L1 + V)), 0.0), 42.0);
        float gu = abs(fract(vUv.x * 22.0 - 0.5) - 0.5) / max(0.002, fwidth(vUv.x * 22.0));
        float gv = abs(fract(vUv.y * 22.0 - 0.5) - 0.5) / max(0.002, fwidth(vUv.y * 22.0));
        float grid = 1.0 - min(min(gu, gv), 1.0);
        float h = clamp((vElev + 1.3) / 2.6, 0.0, 1.0);
        vec3 lb = mix(vec3(0.92, 0.90, 0.86), mix(uSec, uAccent, h), 0.30);
        vec3 db = mix(vec3(0.09, 0.11, 0.17), mix(uSec, uAccent, h), 0.46);
        vec3 col = mix(lb, db, uDark) * (0.48 + 0.56 * d1);
        col += mix(uAccent, vec3(1.0), 0.35) * fres * mix(0.30, 0.58, uDark);
        col += vec3(1.0) * spec * mix(0.45, 0.72, uDark);
        vec3 lc = mix(vec3(0.12, 0.14, 0.18), vec3(0.95, 0.93, 0.88), uDark);
        col = mix(col, lc, grid * 0.16);
        gl_FragColor = vec4(col, 0.98);
      }
    `;

    const uniforms = {
      uTime: { value: 0 },
      uMode: { value: 0 },
      uDark: { value: 1.0 },
      uAccent: { value: new THREE.Color(FORMS[0].acc) },
      uSec: { value: new THREE.Color(FORMS[0].sec) }
    };

    const mesh = new THREE.Mesh(
      new THREE.PlaneGeometry(1, 1, 96, 96),
      new THREE.ShaderMaterial({
        vertexShader: vs, fragmentShader: fs, uniforms: uniforms,
        side: THREE.DoubleSide, transparent: true, extensions: { derivatives: true }
      })
    );
    root.add(mesh);

    // Qubit vector arrow for Bloch sphere mode
    const qubitGroup = new THREE.Group();
    const arrowShaft = new THREE.Mesh(
      new THREE.CylinderGeometry(0.03, 0.03, 1.45, 12),
      new THREE.MeshBasicMaterial({ color: 0xb33224 })
    );
    arrowShaft.position.y = 0.72;
    const arrowTip = new THREE.Mesh(
      new THREE.ConeGeometry(0.09, 0.24, 16),
      new THREE.MeshBasicMaterial({ color: 0xb33224 })
    );
    arrowTip.position.y = 1.5;
    qubitGroup.add(arrowShaft, arrowTip);
    qubitGroup.visible = false;
    root.add(qubitGroup);

    const eqEl = document.getElementById("physScEq");
    const linkEl = document.getElementById("physScLink");

    function setForm(idx) {
      const f = FORMS[idx] || FORMS[0];
      uniforms.uMode.value = idx;
      uniforms.uAccent.value.setHex(f.acc);
      uniforms.uSec.value.setHex(f.sec);
      qubitGroup.visible = idx === 5;
      if (eqEl) eqEl.textContent = f.eq;
      if (linkEl) {
        linkEl.href = f.href;
        linkEl.textContent = f.link;
      }
      document.querySelectorAll("[data-phys-sc]").forEach(function (b) {
        const on = +b.getAttribute("data-phys-sc") === idx;
        b.classList.toggle("on", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
    }

    document.querySelectorAll("[data-phys-sc]").forEach(function (b) {
      b.addEventListener("click", function () {
        setForm(+b.getAttribute("data-phys-sc"));
      });
    });

    let rotX = 0.26, rotY = -0.35, tRotX = 0.26, tRotY = -0.35;
    let drag = false, px = 0, py = 0;
    canvas.addEventListener("pointerdown", function (e) { drag = true; px = e.clientX; py = e.clientY; });
    window.addEventListener("pointermove", function (e) {
      if (!drag) return;
      tRotY += (e.clientX - px) * 0.008;
      tRotX = Math.max(-1.0, Math.min(1.0, tRotX + (e.clientY - py) * 0.008));
      px = e.clientX; py = e.clientY;
    });
    window.addEventListener("pointerup", function () { drag = false; });

    document.addEventListener("themechange", function () {
      uniforms.uDark.value = 1.0;
    });

    function resize() {
      const r = stage.getBoundingClientRect();
      const w = Math.max(260, Math.round(r.width));
      const h = Math.max(260, Math.round(r.height));
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    }
    if (window.ResizeObserver) new ResizeObserver(resize).observe(stage);
    window.addEventListener("resize", resize);
    resize();

    let inView = true;
    if (window.IntersectionObserver) {
      new IntersectionObserver(function (entries) { inView = entries[0].isIntersecting; }, { threshold: 0.05 }).observe(stage);
    }

    setForm(0);
    let t = 0, last = performance.now();

    function frame(now) {
      requestAnimationFrame(frame);
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      if (!inView || document.hidden) return;
      if (!reduced) {
        t += dt;
        if (!drag) tRotY += dt * 0.22;
      }
      rotX += (tRotX - rotX) * 0.08;
      rotY += (tRotY - rotY) * 0.08;
      root.rotation.set(rotX, rotY, 0);
      uniforms.uTime.value = t;
      if (qubitGroup.visible) {
        qubitGroup.rotation.z = 0.55 + 0.35 * Math.sin(t * 0.8);
        qubitGroup.rotation.y = t * 1.4;
      }
      renderer.render(scene, camera);
    }
    requestAnimationFrame(frame);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
