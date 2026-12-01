/* ==========================================================================
   MATHEMATICA — Single Frameless Interactive 3D Mathematical Sculpture
   Lives directly on the page surface — seamlessly adapts to Light & Dark mode.
   Five clean, museum-grade mathematical forms for Volumes I – V.
   ========================================================================== */
(function () {
  "use strict";

  const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function canWebGL() {
    if (!window.THREE) return false;
    try {
      const c = document.createElement("canvas");
      return !!(c.getContext("webgl2") || c.getContext("webgl"));
    } catch (e) {
      return false;
    }
  }

  function isDark() {
    return document.documentElement.getAttribute("data-theme") === "dark";
  }

  function initShowcase() {
    const canvas = document.getElementById("showcaseCanvas");
    if (!canvas || !canWebGL()) return;

    const stage = canvas.closest(".showcase-stage") || canvas.parentElement;
    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({
        canvas: canvas,
        antialias: true,
        alpha: true,
        powerPreference: "high-performance"
      });
    } catch (e) {
      return;
    }

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.outputEncoding = THREE.sRGBEncoding;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.04;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(36, 1.15, 0.1, 100);
    camera.position.set(0, 0.2, 7.2);

    const root = new THREE.Group();
    scene.add(root);

    // Custom GLSL matte-porcelain / obsidian-ceramic mathematical surface shader
    const vs = /* glsl */ `
      uniform float uTime;
      uniform float uMode;
      varying vec3 vNormal;
      varying vec3 vWorldPos;
      varying vec2 vUv;
      varying float vElev;

      const float PI = 3.14159265359;

      vec3 evalSurf(vec2 uv, float mode, float t) {
        if (mode < 0.5) {
          // Vol I: (2, 3) Trefoil Torus Knot
          float u = uv.x * 2.0 * PI;
          float v = uv.y * 2.0 * PI;
          float R = 1.38 + 0.50 * cos(3.0 * u + t * 0.22);
          vec3 c = vec3(R * cos(2.0 * u), 0.72 * sin(3.0 * u + t * 0.22), R * sin(2.0 * u));
          float u2 = u + 0.01;
          float R2 = 1.38 + 0.50 * cos(3.0 * u2 + t * 0.22);
          vec3 c2 = vec3(R2 * cos(2.0 * u2), 0.72 * sin(3.0 * u2 + t * 0.22), R2 * sin(2.0 * u2));
          vec3 T = normalize(c2 - c);
          vec3 N = normalize(cross(T, vec3(0.0, 1.0, 0.05)));
          vec3 B = cross(T, N);
          return c + (N * cos(v) + B * sin(v)) * 0.36;
        }
        if (mode < 1.5) {
          // Vol II: Minimal Hyperbolic Saddle
          float x = (uv.x - 0.5) * 3.5;
          float z = (uv.y - 0.5) * 3.5;
          float r2 = x * x + z * z;
          float y = (x * x - z * z) * 0.36 * exp(-r2 * 0.07)
                  + 0.24 * sin(sqrt(r2 + 0.02) * 2.4 - t * 1.1) * exp(-r2 * 0.18);
          return vec3(x, y, z);
        }
        if (mode < 2.5) {
          // Vol III: 3D Spherical Harmonic Y_3^2
          float th = uv.y * PI;
          float ph = uv.x * 2.0 * PI;
          float rad = 1.48 + 0.46 * pow(abs(sin(th)), 1.5) * cos(3.0 * ph + t * 0.65)
                           + 0.28 * cos(4.0 * th - t * 0.45);
          rad = max(0.38, rad);
          return vec3(rad * sin(th) * cos(ph), rad * cos(th), rad * sin(th) * sin(ph));
        }
        // Vol IV: Non-Convex Loss Surface
        float x = (uv.x - 0.5) * 3.7;
        float z = (uv.y - 0.5) * 3.7;
        float bowl = 0.16 * (x * x + z * z);
        float waves = 0.46 * sin(x * 1.55 + t * 0.35) * cos(z * 1.55 - t * 0.28);
        float w1 = -0.78 * exp(-((x - 0.72)*(x - 0.72) + (z + 0.52)*(z + 0.52)) * 1.5);
        float y = (bowl + waves + w1) * 0.9 - 0.12;
        return vec3(x, y, z);
      }

      void main() {
        vUv = uv;
        vec3 p = evalSurf(uv, uMode, uTime);
        float eps = 0.004;
        vec3 pu = evalSurf(uv + vec2(eps, 0.0), uMode, uTime);
        vec3 pv = evalSurf(uv + vec2(0.0, eps), uMode, uTime);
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
      uniform vec3 uSecondary;
      varying vec3 vNormal;
      varying vec3 vWorldPos;
      varying vec2 vUv;
      varying float vElev;

      void main() {
        vec3 N = normalize(vNormal);
        if (!gl_FrontFacing) N = -N;
        vec3 V = normalize(cameraPosition - vWorldPos);
        float NoV = clamp(dot(N, V), 0.0, 1.0);
        float fresnel = pow(1.0 - NoV, 2.5);

        vec3 L1 = normalize(vec3(-2.5, 3.4, 3.6));
        vec3 L2 = normalize(vec3(3.2, -1.6, 2.4));
        float d1 = max(dot(N, L1), 0.0);
        float d2 = max(dot(N, L2), 0.0);
        float spec = pow(max(dot(N, normalize(L1 + V)), 0.0), 44.0);

        // Subtle engraved mathematical coordinate grid & elevation contours
        float gu = abs(fract(vUv.x * 20.0 - 0.5) - 0.5) / max(0.002, fwidth(vUv.x * 20.0));
        float gv = abs(fract(vUv.y * 20.0 - 0.5) - 0.5) / max(0.002, fwidth(vUv.y * 20.0));
        float grid = 1.0 - min(min(gu, gv), 1.0);

        float h = clamp((vElev + 1.35) / 2.7, 0.0, 1.0);

        // Clean architectural ceramic palette — calm in light mode, sculptural in dark mode
        vec3 lightBase = mix(vec3(0.92, 0.90, 0.86), mix(uSecondary, uAccent, h), 0.28);
        vec3 darkBase  = mix(vec3(0.09, 0.11, 0.16), mix(uSecondary, uAccent, h), 0.44);
        vec3 base = mix(lightBase, darkBase, uDark);

        vec3 col = base * (0.48 + 0.58 * d1) + uSecondary * d2 * 0.14;
        col += mix(uAccent, vec3(1.0), 0.35) * fresnel * mix(0.28, 0.56, uDark);
        col += vec3(1.0) * spec * mix(0.45, 0.72, uDark);

        // Delicate engraved coordinate hairlines
        vec3 lineCol = mix(vec3(0.12, 0.14, 0.18), vec3(0.95, 0.93, 0.88), uDark);
        col = mix(col, lineCol, grid * mix(0.14, 0.18, uDark));

        gl_FragColor = vec4(col, 0.98);
      }
    `;

    const VOLS = [
      { eq: "r(u) = (R + cos 3u) eᵣ(2u)", href: "reader.html#ch1", link: "Read Volume I →", acc: 0xb83227, sec: 0x1e4d7b },
      { eq: "z(x, y) = (x² − y²) e^(−r²/14)", href: "reader.html#ch5", link: "Read Volume II →", acc: 0x1e4d7b, sec: 0x1d6b59 },
      { eq: "r(θ, φ) = R₀ + c₁ sin θ cos 3φ + c₂ cos 4θ", href: "reader.html#ch8", link: "Read Volume III →", acc: 0xb83227, sec: 0x8f6315 },
      { eq: "θₜ₊₁ = θₜ − η · m̂ₜ / (√v̂ₜ + ε)", href: "reader.html#ch11", link: "Read Volume IV →", acc: 0x1d6b59, sec: 0x1e4d7b },
      { eq: "ẋ = σ(y − x),  ẏ = x(ρ − z) − y,  ż = xy − βz", href: "reader.html#ch23", link: "Read Volume V →", acc: 0xb83227, sec: 0x1e4d7b }
    ];

    const uniforms = {
      uTime: { value: 0 },
      uMode: { value: 0 },
      uDark: { value: isDark() ? 1.0 : 0.0 },
      uAccent: { value: new THREE.Color(VOLS[0].acc) },
      uSecondary: { value: new THREE.Color(VOLS[0].sec) }
    };

    const surfMesh = new THREE.Mesh(
      new THREE.PlaneGeometry(1, 1, 96, 96),
      new THREE.ShaderMaterial({
        vertexShader: vs,
        fragmentShader: fs,
        uniforms: uniforms,
        side: THREE.DoubleSide,
        transparent: true,
        extensions: { derivatives: true }
      })
    );
    root.add(surfMesh);

    // Vol V: Clean Sculptural 3D Lorenz Strange Attractor Ribbon
    const LORENZ_N = 1800;
    const lPos = new Float32Array(LORENZ_N * 3);
    const lCol = new Float32Array(LORENZ_N * 3);
    let lx = 0.1, ly = 0, lz = 0;
    const cA = new THREE.Color(), cB = new THREE.Color(), cTmp = new THREE.Color();
    for (let i = 0; i < LORENZ_N; i++) {
      const dx = 10 * (ly - lx), dy = lx * (28 - lz) - ly, dz = lx * ly - (8 / 3) * lz;
      lx += dx * 0.0085; ly += dy * 0.0085; lz += dz * 0.0085;
      lPos[i * 3] = lx * 0.105;
      lPos[i * 3 + 1] = (lz - 24) * 0.105;
      lPos[i * 3 + 2] = ly * 0.105;
    }
    const lGeo = new THREE.BufferGeometry();
    lGeo.setAttribute("position", new THREE.BufferAttribute(lPos, 3));
    lGeo.setAttribute("color", new THREE.BufferAttribute(lCol, 3));
    function paintLorenz() {
      cA.setHex(isDark() ? 0x76afe2 : 0x1b4d7e);
      cB.setHex(isDark() ? 0xe06755 : 0xb33224);
      for (let i = 0; i < LORENZ_N; i++) {
        cTmp.copy(cA).lerp(cB, i / LORENZ_N);
        lCol[i * 3] = cTmp.r; lCol[i * 3 + 1] = cTmp.g; lCol[i * 3 + 2] = cTmp.b;
      }
      lGeo.attributes.color.needsUpdate = true;
    }
    paintLorenz();
    const lorenzLine = new THREE.Line(lGeo, new THREE.LineBasicMaterial({ vertexColors: true }));
    lorenzLine.visible = false;
    root.add(lorenzLine);

    const tracer = new THREE.Mesh(
      new THREE.SphereGeometry(0.075, 16, 16),
      new THREE.MeshBasicMaterial({ color: 0xb83227 })
    );
    tracer.visible = false;
    root.add(tracer);

    // Vol IV: Minimal clean gradient-descent particles on loss surface
    const P_N = 45;
    const pArr = new Float32Array(P_N * 3);
    const pState = Array.from({ length: P_N }, function (_, i) {
      const a = (i / P_N) * Math.PI * 2;
      return { x: Math.cos(a) * 1.4, z: Math.sin(a) * 1.4, vx: 0, vz: 0, seed: i * 1.61 };
    });
    const pGeo = new THREE.BufferGeometry();
    pGeo.setAttribute("position", new THREE.BufferAttribute(pArr, 3));
    const pMat = new THREE.PointsMaterial({ color: 0xb83227, size: 0.095 });
    const pMesh = new THREE.Points(pGeo, pMat);
    pMesh.visible = false;
    root.add(pMesh);

    let mode = 0;
    const tgtAcc = new THREE.Color(VOLS[0].acc);
    const tgtSec = new THREE.Color(VOLS[0].sec);

    function setMode(idx) {
      mode = ((idx % 5) + 5) % 5;
      const v = VOLS[mode];
      uniforms.uMode.value = mode;
      tgtAcc.setHex(v.acc);
      tgtSec.setHex(v.sec);
      surfMesh.visible = mode < 4;
      pMesh.visible = mode === 3;
      lorenzLine.visible = mode === 4;
      tracer.visible = mode === 4;

      const eqEl = document.getElementById("scEq");
      const linkEl = document.getElementById("scLink");
      if (eqEl) eqEl.textContent = v.eq;
      if (linkEl) { linkEl.href = v.href; linkEl.textContent = v.link; }
      document.querySelectorAll("[data-sc-vol]").forEach(function (b) {
        const on = parseInt(b.getAttribute("data-sc-vol"), 10) === mode;
        b.classList.toggle("on", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
    }

    document.addEventListener("click", function (e) {
      const btn = e.target.closest("[data-sc-vol]");
      if (btn) setMode(parseInt(btn.getAttribute("data-sc-vol"), 10));
    });

    document.addEventListener("themechange", function () {
      uniforms.uDark.value = isDark() ? 1.0 : 0.0;
      paintLorenz();
      pMat.color.setHex(isDark() ? 0xf4c45a : 0xb83227);
      tracer.material.color.setHex(isDark() ? 0xf4c45a : 0xb83227);
    });

    // Smooth drag-to-orbit physics
    let dragging = false, lxP = 0, lyP = 0;
    let rotY = 0.4, rotX = 0.32, velY = 0, velX = 0;

    canvas.addEventListener("pointerdown", function (e) {
      dragging = true; lxP = e.clientX; lyP = e.clientY;
      canvas.setPointerCapture && canvas.setPointerCapture(e.pointerId);
      canvas.style.cursor = "grabbing";
    });
    window.addEventListener("pointermove", function (e) {
      if (!dragging) return;
      velY = (e.clientX - lxP) * 0.007;
      velX = (e.clientY - lyP) * 0.0055;
      lxP = e.clientX; lyP = e.clientY;
      rotY += velY;
      rotX = Math.max(-1.15, Math.min(1.15, rotX + velX));
    }, { passive: true });
    window.addEventListener("pointerup", function () {
      if (dragging) { dragging = false; canvas.style.cursor = "grab"; }
    });

    function resize() {
      const w = canvas.clientWidth || (stage ? stage.clientWidth : 640);
      const h = canvas.clientHeight || (stage ? stage.clientHeight : 480);
      renderer.setSize(w, h, false);
      camera.aspect = w / Math.max(1, h);
      camera.updateProjectionMatrix();
      root.scale.setScalar(w < 440 ? 0.82 : 1.0);
    }
    resize();
    window.addEventListener("resize", resize);

    let visible = true;
    if (window.IntersectionObserver && stage) {
      new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
      }, { threshold: 0.02 }).observe(stage);
    }

    setMode(0);
    let last = performance.now(), cursor = 0;

    function tick(now) {
      requestAnimationFrame(tick);
      if (!visible) { last = now; return; }
      const dt = Math.max(0, Math.min(0.05, (now - last) / 1000));
      last = now;
      if (!reduced) uniforms.uTime.value += dt;

      const lf = Math.min(1, dt * 4);
      uniforms.uAccent.value.lerp(tgtAcc, lf);
      uniforms.uSecondary.value.lerp(tgtSec, lf);

      if (!dragging) {
        velY *= 0.93; velX *= 0.93;
        rotY += velY + (reduced ? 0 : dt * 0.22);
        rotX += velX;
        const idealX = (mode === 1 || mode === 3) ? 0.52 : 0.26;
        rotX += (idealX - rotX) * Math.min(1, dt * 1.4);
      }
      root.rotation.y = rotY;
      root.rotation.x = rotX;

      if (mode === 3 && !reduced) {
        const t = uniforms.uTime.value;
        const pos = pGeo.attributes.position.array;
        function loss(x, z) {
          return (0.16 * (x * x + z * z)
            + 0.46 * Math.sin(x * 1.55 + t * 0.35) * Math.cos(z * 1.55 - t * 0.28)
            - 0.78 * Math.exp(-((x - 0.72) * (x - 0.72) + (z + 0.52) * (z + 0.52)) * 1.5)) * 0.9 - 0.12;
        }
        for (let i = 0; i < P_N; i++) {
          const s = pState[i];
          const gx = (loss(s.x + 0.05, s.z) - loss(s.x - 0.05, s.z)) / 0.1;
          const gz = (loss(s.x, s.z + 0.05) - loss(s.x, s.z - 0.05)) / 0.1;
          s.vx = s.vx * 0.86 - gx * dt * 1.4;
          s.vz = s.vz * 0.86 - gz * dt * 1.4;
          s.x += s.vx * dt * 2.0; s.z += s.vz * dt * 2.0;
          if (Math.hypot(s.vx, s.vz) < 0.025 || Math.abs(s.x) > 1.75 || Math.abs(s.z) > 1.75) {
            const a = s.seed + t * 0.6;
            s.x = Math.cos(a) * 1.48; s.z = Math.sin(a) * 1.48; s.vx = 0; s.vz = 0;
          }
          pos[i * 3] = s.x; pos[i * 3 + 1] = loss(s.x, s.z) + 0.07; pos[i * 3 + 2] = s.z;
        }
        pGeo.attributes.position.needsUpdate = true;
      }

      if (mode === 4 && !reduced) {
        cursor = (cursor + Math.max(1, Math.round(dt * 110))) % LORENZ_N;
        tracer.position.set(lPos[cursor * 3], lPos[cursor * 3 + 1], lPos[cursor * 3 + 2]);
      }

      renderer.render(scene, camera);
    }
    requestAnimationFrame(tick);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initShowcase);
  else initShowcase();
})();
