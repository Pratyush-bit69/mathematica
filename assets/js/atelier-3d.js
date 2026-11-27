/* ==========================================================================
   MATHEMATICA — Original 3D Mathematical Observatory & Orrery Engine
   Built exclusively for MATHEMATICA (Three.js + Custom GLSL Shaders):
   1. THE MANIFOLD FOUNDRY (Dark Observatory):
      Real-time interactive 3D mathematical surfaces morphing across all 5 Volumes:
      - Vol I:   (3,5) Torus Knot + Principal Eigenvector Frame
      - Vol II:  Enneper Minimal Surface / Saddle + Contour Iso-Lines
      - Vol III: 3D Spherical Harmonics Y_l^m(theta, phi)
      - Vol IV:  Non-Convex Loss Landscape + Live 3D Adam/SGD Particle Swarm
      - Vol V:   Lorenz Strange Attractor + Translucent Phase Manifold
      With drag-to-orbit, live k/omega parameter sliders & 3 shader modes!
   2. THE MATHEMATICAL ORRERY (Light Atelier):
      Three switchable, interactive PBR 3D museum instruments:
      - Armillary Astrolabe (5 concentric brushed-brass/cobalt/vermilion/emerald/obsidian
        rings representing Volumes I–V around a faceted golden Axiom Core)
      - Kepler Nested Platonic Solids (Dodecahedron → Tetrahedron duality)
      - Live Deformable 3D SVD Tensor Lattice + Principal Singular Vectors
      With drag-to-orbit inertia, layer isolation & Z-axis Explode!
   3. BESPOKE MINI MATHEMATICAL VISUALIZERS inside each Volume Telemetry Card
   4. HERO GEODESIC HOPF CONSTELLATION (subtle interactive 3D ambient backdrop)
   ========================================================================== */
(function () {
  "use strict";

  const reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const wireframeTargets = [];
  let wireframeGlobal = false;
  let totalVertices = 0;

  function canWebGL() {
    if (!window.THREE) return false;
    try {
      const c = document.createElement("canvas");
      return !!(c.getContext("webgl2") || c.getContext("webgl"));
    } catch (e) {
      return false;
    }
  }

  function createStudioEnv(renderer, darkMode) {
    const pmrem = new THREE.PMREMGenerator(renderer);
    pmrem.compileEquirectangularShader();
    const s = new THREE.Scene();
    s.background = new THREE.Color(darkMode ? 0x0b0e18 : 0x1c202c);

    const panels = [
      { pos: [0, 10, 2], rot: [Math.PI / 2, 0, 0], size: [20, 20], col: 0xfff8ee },
      { pos: [-11, 3, 5], rot: [0, Math.PI / 2, 0], size: [14, 12], col: 0xb6d6ff },
      { pos: [11, 2, 4], rot: [0, -Math.PI / 2, 0], size: [14, 12], col: 0xffd2b3 },
      { pos: [0, -10, 0], rot: [-Math.PI / 2, 0, 0], size: [18, 18], col: darkMode ? 0x1e2845 : 0xcbd2e0 }
    ];
    panels.forEach(function (p) {
      const m = new THREE.Mesh(
        new THREE.PlaneGeometry(p.size[0], p.size[1]),
        new THREE.MeshBasicMaterial({ color: p.col, side: THREE.DoubleSide })
      );
      m.position.set(p.pos[0], p.pos[1], p.pos[2]);
      m.rotation.set(p.rot[0], p.rot[1], p.rot[2]);
      s.add(m);
    });

    const rt = pmrem.fromScene(s, 0.04);
    pmrem.dispose();
    return rt.texture;
  }

  /* ========================================================================
     SCENE 1: THE 3D MANIFOLD FOUNDRY (Dark Obsidian Observatory)
     Real-time GLSL parametric mathematics across Volumes I – V
     ======================================================================== */
  function initManifoldFoundry() {
    const canvas = document.getElementById("foundryCanvas");
    if (!canvas || !canWebGL()) return;

    const stage = canvas.closest(".foundry-stage") || canvas.parentElement;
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
    renderer.toneMappingExposure = 1.12;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(38, 1.25, 0.1, 100);
    camera.position.set(0, 0.25, 7.8);

    // Subtle spherical observatory coordinate reticle cage in background
    const cageGroup = new THREE.Group();
    const cageMat = new THREE.LineBasicMaterial({
      color: 0x4f6899,
      transparent: true,
      opacity: 0.16
    });
    for (let i = 0; i < 3; i++) {
      const pts = [];
      for (let a = 0; a <= 96; a++) {
        const th = (a / 96) * Math.PI * 2;
        pts.push(new THREE.Vector3(Math.cos(th) * 3.15, Math.sin(th) * 3.15, 0));
      }
      const g = new THREE.BufferGeometry().setFromPoints(pts);
      const l = new THREE.Line(g, cageMat);
      if (i === 1) l.rotation.x = Math.PI / 2;
      if (i === 2) l.rotation.y = Math.PI / 2;
      cageGroup.add(l);
    }
    scene.add(cageGroup);

    // Master rotating showcase group
    const root = new THREE.Group();
    scene.add(root);

    // Custom GLSL Curvature-Mapped Spectral & Contour Iso-Line Shader
    const surfaceVS = /* glsl */ `
      uniform float uTime;
      uniform float uMode;     // 0=TorusKnot, 1=Enneper/Saddle, 2=SphericalHarmonic, 3=LossSurface, 4=KleinManifold
      uniform float uParamK;   // Harmonic / Curvature control (0.5 .. 3.0)
      uniform float uParamW;   // Phase / Flow speed (0.2 .. 2.5)
      varying vec3 vNormal;
      varying vec3 vWorldPos;
      varying vec2 vUv;
      varying float vHeight;

      const float PI = 3.14159265359;

      // Evaluate parametric mathematical surface at (u, v) in [0, 1] x [0, 1]
      vec3 evalSurface(vec2 uv, float mode, float k, float t) {
        if (mode < 0.5) {
          // VOL I: (p, q) Torus Knot Tube with breathing harmonic twist
          float u = uv.x * 2.0 * PI;
          float v = uv.y * 2.0 * PI;
          float p = 2.0;
          float q = floor(k + 2.0); // 3, 4, or 5
          float rTube = 0.42 + 0.08 * sin(u * 4.0 + t * 1.4);
          float R = 1.42 + 0.52 * cos(q * u + t * 0.25);
          vec3 c = vec3(
            R * cos(p * u),
            0.78 * sin(q * u + t * 0.25),
            R * sin(p * u)
          );
          // Numerical Frenet frame along knot
          float du = 0.01;
          float u2 = u + du;
          float R2 = 1.42 + 0.52 * cos(q * u2 + t * 0.25);
          vec3 c2 = vec3(R2 * cos(p * u2), 0.78 * sin(q * u2 + t * 0.25), R2 * sin(p * u2));
          vec3 T = normalize(c2 - c);
          vec3 N = normalize(cross(T, vec3(0.0, 1.0, 0.05)));
          vec3 B = cross(T, N);
          return c + (N * cos(v) + B * sin(v)) * rTube;
        }
        if (mode < 1.5) {
          // VOL II: Minimal Enneper + Hyperbolic Wave Saddle Surface
          float x = (uv.x - 0.5) * 3.4;
          float z = (uv.y - 0.5) * 3.4;
          float r2 = x * x + z * z;
          float saddle = (x * x - z * z) * (0.28 + 0.10 * k);
          float wave = 0.34 * sin(sqrt(r2 + 0.01) * (1.8 + k * 0.7) - t * 1.4) * exp(-r2 * 0.16);
          float y = saddle * exp(-r2 * 0.08) + wave;
          return vec3(x * 1.08, y * 1.15, z * 1.08);
        }
        if (mode < 2.5) {
          // VOL III: 3D Spherical Harmonics Y_l^m(theta, phi)
          float theta = uv.y * PI;
          float phi = uv.x * 2.0 * PI;
          float l = 2.0 + k * 1.3;
          float m = 2.0 + floor(k);
          float h1 = pow(abs(sin(theta)), 1.4) * cos(m * phi + t * 0.85);
          float h2 = cos(l * theta - t * 0.55) * 0.65;
          float rad = 1.48 + 0.56 * h1 + 0.34 * h2;
          rad = max(0.35, rad);
          return vec3(
            rad * sin(theta) * cos(phi),
            rad * cos(theta),
            rad * sin(theta) * sin(phi)
          );
        }
        if (mode < 3.5) {
          // VOL IV: Non-Convex Deep Learning Loss Landscape / Volatility Manifold
          float x = (uv.x - 0.5) * 3.8;
          float z = (uv.y - 0.5) * 3.8;
          float bowl = 0.16 * (x * x + z * z);
          float peaks = 0.55 * sin(x * (1.35 + 0.35 * k) + t * 0.45) * cos(z * (1.35 + 0.35 * k) - t * 0.35);
          float well1 = -0.82 * exp(-((x - 0.75)*(x - 0.75) + (z + 0.55)*(z + 0.55)) * 1.4);
          float well2 = -0.58 * exp(-((x + 0.85)*(x + 0.85) + (z - 0.65)*(z - 0.65)) * 1.6);
          float y = (bowl + peaks + well1 + well2) * 0.92 - 0.15;
          return vec3(x, y, z);
        }
        // VOL V: Figure-8 Klein Immersion Manifold (wrapping Lorenz Chaos inside!)
        float u = uv.x * 2.0 * PI;
        float v = uv.y * 2.0 * PI;
        float r = 1.45 + (0.42 + 0.14 * k) * (cos(u * 0.5) * sin(v) - sin(u * 0.5) * sin(2.0 * v));
        float x = r * cos(u);
        float z = r * sin(u);
        float y = (0.68 + 0.14 * k) * (sin(u * 0.5) * sin(v) + cos(u * 0.5) * sin(2.0 * v));
        // Subtle phase breathing
        y += 0.08 * sin(u * 2.0 + t);
        return vec3(x * 0.96, y * 1.28, z * 0.96);
      }

      void main() {
        vUv = uv;
        float t = uTime * uParamW;
        vec3 pos = evalSurface(uv, uMode, uParamK, t);

        // Analytical finite-difference partial derivatives -> exact differential normal!
        float eps = 0.004;
        vec3 pu = evalSurface(uv + vec2(eps, 0.0), uMode, uParamK, t);
        vec3 pv = evalSurface(uv + vec2(0.0, eps), uMode, uParamK, t);
        vec3 N = normalize(cross(pu - pos, pv - pos));

        vHeight = pos.y;
        vNormal = normalize(normalMatrix * N);
        vec4 wp = modelMatrix * vec4(pos, 1.0);
        vWorldPos = wp.xyz;
        gl_Position = projectionMatrix * viewMatrix * wp;
      }
    `;

    const surfaceFS = /* glsl */ `
      uniform float uTime;
      uniform float uStyle;    // 0=Spectral Glass, 1=Iso-Contour Atlas, 2=Glowing Wire/Lattice
      uniform vec3 uPrimary;
      uniform vec3 uSecondary;
      uniform vec3 uAccent;
      uniform float uOpacity;
      varying vec3 vNormal;
      varying vec3 vWorldPos;
      varying vec2 vUv;
      varying float vHeight;

      void main() {
        vec3 N = normalize(vNormal);
        if (!gl_FrontFacing) N = -N;
        vec3 V = normalize(cameraPosition - vWorldPos);
        float NoV = clamp(dot(N, V), 0.0, 1.0);
        float fresnel = pow(1.0 - NoV, 2.3);

        // Studio three-point lighting
        vec3 L1 = normalize(vec3(-2.6, 3.2, 3.4));
        vec3 L2 = normalize(vec3(3.4, -1.5, 2.2));
        vec3 L3 = normalize(vec3(0.0, 4.0, -2.8));

        float diff1 = max(dot(N, L1), 0.0);
        float diff2 = max(dot(N, L2), 0.0);
        float spec1 = pow(max(dot(N, normalize(L1 + V)), 0.0), 54.0);
        float spec2 = pow(max(dot(N, normalize(L2 + V)), 0.0), 26.0);

        // Curvature / elevation palette blend
        float hNorm = clamp((vHeight + 1.45) / 2.9, 0.0, 1.0);
        vec3 baseCol = mix(uSecondary, uPrimary, smoothstep(0.12, 0.88, hNorm));

        // Crisp parametric coordinate grid & elevation iso-contours
        float gridU = abs(fract(vUv.x * 24.0 - 0.5) - 0.5) / fwidth(vUv.x * 24.0);
        float gridV = abs(fract(vUv.y * 24.0 - 0.5) - 0.5) / fwidth(vUv.y * 24.0);
        float gridLine = 1.0 - min(min(gridU, gridV), 1.0);

        float iso = abs(fract(vHeight * 5.2 - 0.5) - 0.5) / max(0.001, fwidth(vHeight * 5.2));
        float isoLine = 1.0 - min(iso, 1.0);

        vec3 col;
        float alpha = uOpacity;

        if (uStyle < 0.5) {
          // MODE 0: Spectral Glass — deep jewel-obsidian glass with crisp curvature luminescence
          vec3 darkCore = vec3(0.02, 0.028, 0.052);
          col = mix(darkCore, baseCol * 0.54, 0.26 + 0.52 * diff1);
          col += uSecondary * diff2 * 0.28;
          col += mix(uPrimary, uAccent, fresnel) * fresnel * 0.68;
          col += uAccent * isoLine * 0.22;
          col += vec3(0.82, 0.90, 1.0) * gridLine * 0.09;
          col += vec3(1.0, 0.96, 0.88) * spec1 * 0.82;
          col += uAccent * spec2 * 0.36;
        } else if (uStyle < 1.5) {
          // MODE 1: Contour Iso-Lines — luminous topographic mathematical atlas
          col = vec3(0.022, 0.028, 0.052) + baseCol * (0.16 + 0.26 * diff1);
          col += mix(uAccent, vec3(1.0, 0.95, 0.82), 0.30) * isoLine * 0.82;
          col += uPrimary * gridLine * 0.28;
          col += uAccent * fresnel * 0.48;
        } else {
          // MODE 2: Geodesic Lattice — glowing transparent wireframe hologram
          col = mix(uSecondary, uAccent, fresnel) * 0.32;
          col += mix(uPrimary, uAccent, hNorm) * gridLine * 1.15;
          col += vec3(1.0) * isoLine * 0.45;
          alpha = clamp(0.16 + gridLine * 0.78 + fresnel * 0.42, 0.14, 0.96);
        }

        gl_FragColor = vec4(col, alpha);
      }
    `;

    const VOL_CONFIGS = [
      {
        name: "Vol. I · Torus Knot & Eigenspace",
        eq: "r(u) = (R + cos(qu))e_r(pu),   Av = λv",
        primary: 0xf08c3a, secondary: 0x2a4f9e, accent: 0xffd166,
        opacity: 0.96, defaultK: 1.0, defaultW: 1.0
      },
      {
        name: "Vol. II · Minimal Saddle & Gradient Flow",
        eq: "z(x,y) = (x² − y²)e^{−r²/12} + A sin(kr − ωt)",
        primary: 0x38bdf8, secondary: 0x1d4ed8, accent: 0xf4b942,
        opacity: 0.94, defaultK: 1.4, defaultW: 1.15
      },
      {
        name: "Vol. III · 3D Spherical Harmonics Yₗᵐ",
        eq: "r(θ,φ) = R₀ + c₁|sin θ| cos(mφ) + c₂ cos(ℓθ)",
        primary: 0xe65344, secondary: 0x4338ca, accent: 0xffbe55,
        opacity: 0.96, defaultK: 1.7, defaultW: 1.0
      },
      {
        name: "Vol. IV · Non-Convex Loss Surface + Adam Swarm",
        eq: "θ_{t+1} = θ_t − η · m̂_t / (√v̂_t + ε)",
        primary: 0x34d399, secondary: 0x1e3a8a, accent: 0xfbbf24,
        opacity: 0.92, defaultK: 1.3, defaultW: 0.85
      },
      {
        name: "Vol. V · Klein Manifold & Lorenz Strange Attractor",
        eq: "dx/dt = σ(y−x),  dy/dt = x(ρ−z)−y,  dz/dt = xy−βz",
        primary: 0xc084fc, secondary: 0x1d4ed8, accent: 0xf97316,
        opacity: 0.42, defaultK: 1.2, defaultW: 0.9
      }
    ];

    const surfUniforms = {
      uTime: { value: 0 },
      uMode: { value: 0 },
      uParamK: { value: 1.0 },
      uParamW: { value: 1.0 },
      uStyle: { value: 0 },
      uPrimary: { value: new THREE.Color(VOL_CONFIGS[0].primary) },
      uSecondary: { value: new THREE.Color(VOL_CONFIGS[0].secondary) },
      uAccent: { value: new THREE.Color(VOL_CONFIGS[0].accent) },
      uOpacity: { value: 0.96 }
    };

    const surfGeo = new THREE.PlaneGeometry(1, 1, 112, 112);
    totalVertices += surfGeo.attributes.position.count;
    const surfMat = new THREE.ShaderMaterial({
      vertexShader: surfaceVS,
      fragmentShader: surfaceFS,
      uniforms: surfUniforms,
      side: THREE.DoubleSide,
      transparent: true,
      extensions: { derivatives: true }
    });
    const surfMesh = new THREE.Mesh(surfGeo, surfMat);
    root.add(surfMesh);
    wireframeTargets.push(surfMat);

    /* ---- Volume-Specific 3D Overlay Companions ---- */
    // 1. Vol I: Glowing 3D Eigenvector Basis Arrows
    const eigenGroup = new THREE.Group();
    [
      { dir: [1, 0, 0], col: 0xff6b57 },
      { dir: [0, 1, 0], col: 0xffd166 },
      { dir: [0, 0, 1], col: 0x5cc8ff }
    ].forEach(function (ax) {
      const d = new THREE.Vector3(ax.dir[0], ax.dir[1], ax.dir[2]);
      const arr = new THREE.ArrowHelper(d, new THREE.Vector3(0, 0, 0), 2.35, ax.col, 0.24, 0.13);
      eigenGroup.add(arr);
    });
    root.add(eigenGroup);

    // 2. Vol IV: Live 3D Adam / SGD Optimizer Swarm racing on the Loss Surface
    const SWARM_N = 90;
    const swarmPts = new Float32Array(SWARM_N * 3);
    const swarmState = [];
    for (let i = 0; i < SWARM_N; i++) {
      const a = (i / SWARM_N) * Math.PI * 2;
      const r = 0.6 + (i % 7) * 0.2;
      swarmState.push({
        x: Math.cos(a) * r,
        z: Math.sin(a) * r,
        vx: 0, vz: 0,
        seed: i * 1.37
      });
    }
    const swarmGeo = new THREE.BufferGeometry();
    swarmGeo.setAttribute("position", new THREE.BufferAttribute(swarmPts, 3));
    const swarmMat = new THREE.PointsMaterial({
      color: 0xffd166,
      size: 0.11,
      transparent: true,
      opacity: 0.95,
      blending: THREE.AdditiveBlending,
      depthWrite: false
    });
    const swarmMesh = new THREE.Points(swarmGeo, swarmMat);
    swarmMesh.visible = false;
    root.add(swarmMesh);

    // 3. Vol V: Real-time Integrated 3D Lorenz Strange Attractor Ribbon!
    const LORENZ_N = 1800;
    const lorenzPos = new Float32Array(LORENZ_N * 3);
    const lorenzCol = new Float32Array(LORENZ_N * 3);
    let lx = 0.1, ly = 0.0, lz = 0.0;
    const dtL = 0.0085;
    const cStart = new THREE.Color(0x38bdf8);
    const cMid = new THREE.Color(0xc084fc);
    const cEnd = new THREE.Color(0xff7b3b);
    const tmpC = new THREE.Color();
    for (let i = 0; i < LORENZ_N; i++) {
      const dx = 10 * (ly - lx);
      const dy = lx * (28 - lz) - ly;
      const dz = lx * ly - (8 / 3) * lz;
      lx += dx * dtL;
      ly += dy * dtL;
      lz += dz * dtL;
      lorenzPos[i * 3] = lx * 0.095;
      lorenzPos[i * 3 + 1] = (lz - 24) * 0.095;
      lorenzPos[i * 3 + 2] = ly * 0.095;
      const frac = i / LORENZ_N;
      if (frac < 0.5) tmpC.copy(cStart).lerp(cMid, frac * 2);
      else tmpC.copy(cMid).lerp(cEnd, (frac - 0.5) * 2);
      lorenzCol[i * 3] = tmpC.r;
      lorenzCol[i * 3 + 1] = tmpC.g;
      lorenzCol[i * 3 + 2] = tmpC.b;
    }
    const lorenzGeo = new THREE.BufferGeometry();
    lorenzGeo.setAttribute("position", new THREE.BufferAttribute(lorenzPos, 3));
    lorenzGeo.setAttribute("color", new THREE.BufferAttribute(lorenzCol, 3));
    const lorenzLine = new THREE.Line(
      lorenzGeo,
      new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.95 })
    );
    lorenzLine.visible = false;
    root.add(lorenzLine);

    // Glowing tracer head orbiting the Lorenz attractor
    const tracerHead = new THREE.Mesh(
      new THREE.SphereGeometry(0.08, 16, 16),
      new THREE.MeshBasicMaterial({ color: 0xffffff })
    );
    tracerHead.visible = false;
    root.add(tracerHead);

    // Active mode + smooth state
    let modeIdx = 0;
    const tgtPrimary = new THREE.Color(VOL_CONFIGS[0].primary);
    const tgtSecondary = new THREE.Color(VOL_CONFIGS[0].secondary);
    const tgtAccent = new THREE.Color(VOL_CONFIGS[0].accent);
    let tgtOpacity = VOL_CONFIGS[0].opacity;

    const kSlider = document.getElementById("foundryParamK");
    const wSlider = document.getElementById("foundryParamW");
    const kVal = document.getElementById("foundryParamKVal");
    const wVal = document.getElementById("foundryParamWVal");
    const eqLabel = document.getElementById("foundryEq");
    const titleLabel = document.getElementById("foundryActiveName");

    function selectVolume(idx) {
      modeIdx = ((idx % 5) + 5) % 5;
      const cfg = VOL_CONFIGS[modeIdx];
      surfUniforms.uMode.value = modeIdx;
      tgtPrimary.setHex(cfg.primary);
      tgtSecondary.setHex(cfg.secondary);
      tgtAccent.setHex(cfg.accent);
      tgtOpacity = cfg.opacity;

      eigenGroup.visible = modeIdx === 0;
      swarmMesh.visible = modeIdx === 3;
      lorenzLine.visible = modeIdx === 4;
      tracerHead.visible = modeIdx === 4;

      if (eqLabel) eqLabel.textContent = cfg.eq;
      if (titleLabel) titleLabel.textContent = cfg.name;

      document.querySelectorAll("[data-foundry-vol]").forEach(function (el) {
        const vi = parseInt(el.getAttribute("data-foundry-vol"), 10);
        el.classList.toggle("is-active", vi === modeIdx);
      });
    }

    document.addEventListener("click", function (e) {
      if (e.target.closest(".fc-link")) return;
      const cardOrBtn = e.target.closest("[data-foundry-vol]");
      if (cardOrBtn) {
        selectVolume(parseInt(cardOrBtn.getAttribute("data-foundry-vol"), 10));
        return;
      }
      const stBtn = e.target.closest("[data-foundry-style]");
      if (stBtn) {
        const sv = parseInt(stBtn.getAttribute("data-foundry-style"), 10);
        surfUniforms.uStyle.value = sv;
        document.querySelectorAll("[data-foundry-style]").forEach(function (b) {
          b.classList.toggle("on", b === stBtn);
        });
      }
    });

    document.addEventListener("studio-card-focus", function (e) {
      if (e.detail && typeof e.detail.index === "number") {
        selectVolume(e.detail.index);
      }
    });

    if (kSlider) {
      kSlider.addEventListener("input", function () {
        const v = parseFloat(kSlider.value);
        surfUniforms.uParamK.value = v;
        if (kVal) kVal.textContent = v.toFixed(2);
      });
    }
    if (wSlider) {
      wSlider.addEventListener("input", function () {
        const v = parseFloat(wSlider.value);
        surfUniforms.uParamW.value = v;
        if (wVal) wVal.textContent = v.toFixed(2) + "×";
      });
    }

    // Drag-to-orbit physics on the 3D Observatory stage
    let dragging = false, lxPtr = 0, lyPtr = 0;
    let rotY = 0.45, rotX = 0.36, velY = 0, velX = 0;

    canvas.addEventListener("pointerdown", function (e) {
      dragging = true;
      lxPtr = e.clientX;
      lyPtr = e.clientY;
      canvas.setPointerCapture && canvas.setPointerCapture(e.pointerId);
      canvas.style.cursor = "grabbing";
    });
    window.addEventListener("pointermove", function (e) {
      if (!dragging) return;
      const dx = e.clientX - lxPtr;
      const dy = e.clientY - lyPtr;
      lxPtr = e.clientX;
      lyPtr = e.clientY;
      velY = dx * 0.0075;
      velX = dy * 0.006;
      rotY += velY;
      rotX = Math.max(-1.25, Math.min(1.25, rotX + velX));
    }, { passive: true });
    window.addEventListener("pointerup", function () {
      if (dragging) {
        dragging = false;
        canvas.style.cursor = "grab";
      }
    });

    function resize() {
      const w = canvas.clientWidth || (stage ? stage.clientWidth : 680);
      const h = canvas.clientHeight || (stage ? stage.clientHeight : 520);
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

    selectVolume(0);

    let last = performance.now();
    let lorenzCursor = 0;

    function animate(now) {
      requestAnimationFrame(animate);
      if (!visible) { last = now; return; }
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;

      if (!reduced) surfUniforms.uTime.value += dt;
      const t = surfUniforms.uTime.value * surfUniforms.uParamW.value;

      // Smooth palette transitions between Volumes
      const lerpF = Math.min(1, dt * 4.2);
      surfUniforms.uPrimary.value.lerp(tgtPrimary, lerpF);
      surfUniforms.uSecondary.value.lerp(tgtSecondary, lerpF);
      surfUniforms.uAccent.value.lerp(tgtAccent, lerpF);
      surfUniforms.uOpacity.value += (tgtOpacity - surfUniforms.uOpacity.value) * lerpF;

      if (!dragging) {
        velY *= 0.93;
        velX *= 0.93;
        rotY += velY + (reduced ? 0 : dt * 0.24);
        rotX += velX;
        const idealX = modeIdx === 3 || modeIdx === 1 ? 0.56 : 0.30;
        rotX += (idealX - rotX) * Math.min(1, dt * 1.4);
      }
      root.rotation.y = rotY;
      root.rotation.x = rotX;
      cageGroup.rotation.y = -rotY * 0.22;
      cageGroup.rotation.x = rotX * 0.18;

      // Update Vol IV 3D Optimizer Swarm on the live Loss Landscape
      if (modeIdx === 3 && !reduced) {
        const k = surfUniforms.uParamK.value;
        const posArr = swarmGeo.attributes.position.array;
        for (let i = 0; i < SWARM_N; i++) {
          const s = swarmState[i];
          // Numerical gradient of loss surface
          const eps = 0.05;
          function loss(x, z) {
            const bowl = 0.16 * (x * x + z * z);
            const peaks = 0.55 * Math.sin(x * (1.35 + 0.35 * k) + t * 0.45) * Math.cos(z * (1.35 + 0.35 * k) - t * 0.35);
            const w1 = -0.82 * Math.exp(-((x - 0.75) * (x - 0.75) + (z + 0.55) * (z + 0.55)) * 1.4);
            const w2 = -0.58 * Math.exp(-((x + 0.85) * (x + 0.85) + (z - 0.65) * (z - 0.65)) * 1.6);
            return (bowl + peaks + w1 + w2) * 0.92 - 0.15;
          }
          const gx = (loss(s.x + eps, s.z) - loss(s.x - eps, s.z)) / (2 * eps);
          const gz = (loss(s.x, s.z + eps) - loss(s.x, s.z - eps)) / (2 * eps);
          s.vx = s.vx * 0.86 - gx * dt * 1.45;
          s.vz = s.vz * 0.86 - gz * dt * 1.45;
          s.x += s.vx * dt * 2.2;
          s.z += s.vz * dt * 2.2;
          // Respawn particles that settle or wander out of bounds
          if (Math.hypot(s.vx, s.vz) < 0.025 || Math.abs(s.x) > 1.85 || Math.abs(s.z) > 1.85) {
            const ang = s.seed + t * 0.7;
            s.x = Math.cos(ang) * 1.55;
            s.z = Math.sin(ang) * 1.55;
            s.vx = 0; s.vz = 0;
          }
          posArr[i * 3] = s.x;
          posArr[i * 3 + 1] = loss(s.x, s.z) + 0.08;
          posArr[i * 3 + 2] = s.z;
        }
        swarmGeo.attributes.position.needsUpdate = true;
      }

      // Advance glowing Lorenz tracer along strange attractor
      if (modeIdx === 4 && !reduced) {
        lorenzCursor = (lorenzCursor + Math.max(1, Math.round(dt * 120))) % LORENZ_N;
        tracerHead.position.set(
          lorenzPos[lorenzCursor * 3],
          lorenzPos[lorenzCursor * 3 + 1],
          lorenzPos[lorenzCursor * 3 + 2]
        );
      }

      renderer.render(scene, camera);
    }
    requestAnimationFrame(animate);
  }

  /* ========================================================================
     SCENE 2: THE MATHEMATICAL ORRERY (Light Atelier Interactive 3D Museum Piece)
     Three original interactive PBR mathematical instruments:
     [0] Armillary Astrolabe (5 Nested Orbital Rings of Volumes I–V)
     [1] Kepler's Nested Platonic Solids (Dodecahedron → Tetrahedron)
     [2] 3D SVD Tensor Lattice & Principal Singular Vectors
     ======================================================================== */
  function initMathematicalOrrery() {
    const canvas = document.getElementById("orreryCanvas");
    if (!canvas || !canWebGL()) return;

    const wrap = canvas.closest(".orrery-stage") || canvas.parentElement;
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
    renderer.toneMappingExposure = 1.02;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(35, 1, 0.1, 100);
    camera.position.set(0, 0.25, 8.2);
    scene.environment = createStudioEnv(renderer, false);

    // Refined museum-atelier lighting
    const hemi = new THREE.HemisphereLight(0xfffdf8, 0xb8c0d4, 0.78);
    scene.add(hemi);
    const key = new THREE.DirectionalLight(0xfff7ea, 1.15);
    key.position.set(5, 8, 6);
    scene.add(key);
    const fill = new THREE.DirectionalLight(0xbad6ff, 0.48);
    fill.position.set(-6, 2, 5);
    scene.add(fill);
    const rim = new THREE.DirectionalLight(0xffcfb8, 0.42);
    rim.position.set(0, -5, -5);
    scene.add(rim);

    function pbrMat(hex, rough, metal, coat) {
      const m = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color(hex).convertSRGBToLinear(),
        roughness: rough,
        metalness: metal,
        clearcoat: coat || 0.35,
        clearcoatRoughness: 0.22,
        envMapIntensity: 0.65
      });
      wireframeTargets.push(m);
      return m;
    }

    const root = new THREE.Group();
    scene.add(root);

    /* ---------- INSTRUMENT A: 5-Volume Precision Armillary Astrolabe ---------- */
    const astrolabeGroup = new THREE.Group();
    root.add(astrolabeGroup);

    // 5 authentic fine-press & astronomical instrument pigments matching Volumes I–V
    const RING_SPECS = [
      { r: 2.38, tube: 0.082, col: 0x1e2433, metal: 0.78, rough: 0.22, label: "Vol. I · Pure & Linear Algebra — Sets, proofs, complex plane, matrices & eigenvalues." },
      { r: 2.02, tube: 0.078, col: 0xc23828, metal: 0.18, rough: 0.28, label: "Vol. II · Geometry & Calculus — Conics, limits, Riemann integration & ODEs." },
      { r: 1.66, tube: 0.074, col: 0x1f5c99, metal: 0.22, rough: 0.26, label: "Vol. III · Trig, 3D Vectors & Probability — Identities, spatial geometry & Bayes." },
      { r: 1.30, tube: 0.070, col: 0x1e7d67, metal: 0.20, rough: 0.28, label: "Vol. IV · AI, Optimization & Quant Finance — Transformers, AdamW, Itô & Black–Scholes." },
      { r: 0.94, tube: 0.066, col: 0xc9962a, metal: 0.85, rough: 0.18, label: "Vol. V · Manifolds, Lie Groups & Time Series — Galois theory, Stokes, PDEs & Kalman." }
    ];

    const armRings = [];
    const pinMat = pbrMat(0x20242e, 0.25, 0.85, 0.4);

    RING_SPECS.forEach(function (sp, idx) {
      const g = new THREE.Group();
      const mat = pbrMat(sp.col, sp.rough, sp.metal, 0.55);

      // Precision rectangular-chamfered astrolabe ring (flattened torus + engraved degree ticks)
      const torus = new THREE.Mesh(new THREE.TorusGeometry(sp.r, sp.tube, 24, 96), mat);
      torus.scale.set(1, 1, 1.55);
      g.add(torus);

      // Fine degree tick marks around the perimeter of every astrolabe ring
      const tickGeo = new THREE.BoxGeometry(0.025, 0.11, 0.04);
      const tickMat = pbrMat(idx === 4 ? 0x1a1e28 : 0xe8c775, 0.28, 0.75, 0.4);
      const numTicks = 12 + idx * 4;
      for (let k = 0; k < numTicks; k++) {
        const a = (k / numTicks) * Math.PI * 2;
        const tk = new THREE.Mesh(tickGeo, tickMat);
        tk.position.set(Math.cos(a) * (sp.r + sp.tube * 0.7), Math.sin(a) * (sp.r + sp.tube * 0.7), 0);
        tk.rotation.z = a + Math.PI / 2;
        g.add(tk);
      }

      // Orbiting proof pearl satellite mounted on each ring
      const pearl = new THREE.Mesh(
        new THREE.SphereGeometry(0.095, 20, 20),
        pbrMat(idx % 2 === 0 ? 0xf5d06c : 0xf4f1e8, 0.18, 0.55, 0.8)
      );
      pearl.position.set(sp.r, 0, 0);
      g.add(pearl);

      // Gimbal pivot axis pins linking adjacent rings
      if (idx > 0) {
        const pGeo = new THREE.CylinderGeometry(0.032, 0.032, 0.24, 12);
        const p1 = new THREE.Mesh(pGeo, pinMat);
        const p2 = new THREE.Mesh(pGeo, pinMat);
        if (idx % 2 === 1) {
          p1.position.set(0, sp.r + 0.16, 0);
          p2.position.set(0, -(sp.r + 0.16), 0);
        } else {
          p1.rotation.z = Math.PI / 2;
          p2.rotation.z = Math.PI / 2;
          p1.position.set(sp.r + 0.16, 0, 0);
          p2.position.set(-(sp.r + 0.16), 0, 0);
        }
        g.add(p1, p2);
      }

      astrolabeGroup.add(g);
      armRings.push({ group: g, mat: mat, spec: sp });
    });

    // Faceted Golden Axiom Core (Icosahedron + glowing inner meridian wireframe)
    const coreGroup = new THREE.Group();
    const coreMat = pbrMat(0xe5b23e, 0.16, 0.88, 0.9);
    const coreMesh = new THREE.Mesh(new THREE.IcosahedronGeometry(0.52, 0), coreMat);
    const coreWire = new THREE.Mesh(
      new THREE.IcosahedronGeometry(0.62, 0),
      new THREE.MeshBasicMaterial({ color: 0xb33224, wireframe: true, transparent: true, opacity: 0.45 })
    );
    coreGroup.add(coreMesh, coreWire);
    astrolabeGroup.add(coreGroup);

    /* ---------- INSTRUMENT B: Kepler's Nested Platonic Solids ---------- */
    const platonicGroup = new THREE.Group();
    platonicGroup.visible = false;
    root.add(platonicGroup);

    const PLATONIC_SPECS = [
      { geo: new THREE.DodecahedronGeometry(2.15, 0), col: 0x1b4d7e, wire: true, op: 0.32 },
      { geo: new THREE.IcosahedronGeometry(1.72, 0), col: 0xb33224, wire: false, op: 0.26 },
      { geo: new THREE.OctahedronGeometry(1.32, 0), col: 0x1d6b59, wire: false, op: 0.52 },
      { geo: new THREE.BoxGeometry(1.22, 1.22, 1.22), col: 0xd49b27, wire: false, op: 0.78 },
      { geo: new THREE.TetrahedronGeometry(0.76, 0), col: 0x171a22, wire: false, op: 1.0 }
    ];
    const platMeshes = [];
    PLATONIC_SPECS.forEach(function (ps) {
      const g = new THREE.Group();
      const m = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color(ps.col).convertSRGBToLinear(),
        roughness: 0.22,
        metalness: ps.op === 1.0 ? 0.75 : 0.12,
        clearcoat: 0.8,
        transparent: ps.op < 1.0,
        opacity: ps.op,
        side: THREE.DoubleSide
      });
      wireframeTargets.push(m);
      const mesh = new THREE.Mesh(ps.geo, m);
      const edges = new THREE.LineSegments(
        new THREE.EdgesGeometry(ps.geo),
        new THREE.LineBasicMaterial({ color: ps.col, transparent: true, opacity: 0.85 })
      );
      g.add(mesh, edges);
      platonicGroup.add(g);
      platMeshes.push(g);
    });

    /* ---------- INSTRUMENT C: Live Deformable 3D SVD Tensor Lattice ---------- */
    const svdGroup = new THREE.Group();
    svdGroup.visible = false;
    root.add(svdGroup);

    const svdGridGeo = new THREE.BoxGeometry(2.3, 2.3, 2.3, 4, 4, 4);
    const svdBasePos = svdGridGeo.attributes.position.array.slice();
    const svdMat = new THREE.MeshPhysicalMaterial({
      color: new THREE.Color(0x1b4d7e).convertSRGBToLinear(),
      roughness: 0.25,
      metalness: 0.1,
      transparent: true,
      opacity: 0.22,
      wireframe: false
    });
    const svdWire = new THREE.Mesh(
      svdGridGeo,
      new THREE.MeshBasicMaterial({ color: 0x1b4d7e, wireframe: true, transparent: true, opacity: 0.45 })
    );
    const svdSolid = new THREE.Mesh(svdGridGeo, svdMat);
    svdGroup.add(svdSolid, svdWire);

    const svdArrows = [
      new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 1.8, 0xb33224, 0.26, 0.14),
      new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(), 1.5, 0x1d6b59, 0.24, 0.13),
      new THREE.ArrowHelper(new THREE.Vector3(0, 0, 1), new THREE.Vector3(), 1.2, 0xc9962a, 0.22, 0.12)
    ];
    svdArrows.forEach(function (a) { svdGroup.add(a); });

    // State & UI controls
    let instrument = 0; // 0=Astrolabe, 1=Platonic, 2=SVD
    let exploded = false;
    let activeRing = -1;

    const INSTRUMENT_DESCS = [
      "<strong>Armillary Astrolabe</strong> — Five concentric orbital rings for Volumes I–V revolving around a golden Axiom Core. Drag to spin or click Explode to telescope all five volumes apart.",
      "<strong>Kepler's Platonic Duality</strong> — Dodecahedron, Icosahedron, Octahedron, Cube, and Tetrahedron nested by exact symmetry groups (A₅, S₄, A₄). Click Explode to separate the hierarchy.",
      "<strong>3D SVD Tensor Lattice</strong> — Watch a linear operator A = UΣVᵀ continuously shear, stretch, and align the 3D unit cube along its orthogonal singular axes σ₁u₁, σ₂u₂, σ₃u₃."
    ];

    function updateDesc(html) {
      const el = document.getElementById("orreryDesc");
      if (el) el.innerHTML = html;
    }

    document.addEventListener("click", function (e) {
      const instBtn = e.target.closest("[data-orrery-mode]");
      if (instBtn) {
        instrument = parseInt(instBtn.getAttribute("data-orrery-mode"), 10);
        astrolabeGroup.visible = instrument === 0;
        platonicGroup.visible = instrument === 1;
        svdGroup.visible = instrument === 2;
        activeRing = -1;
        document.querySelectorAll("[data-orrery-mode]").forEach(function (b) {
          b.classList.toggle("on", b === instBtn);
        });
        updateDesc(INSTRUMENT_DESCS[instrument]);
        velY += 0.09;
        return;
      }
      const expBtn = e.target.closest("[data-orrery-explode]");
      if (expBtn) {
        exploded = !exploded;
        expBtn.classList.toggle("on", exploded);
        expBtn.textContent = exploded ? "Collapse 3D" : "Explode 3D";
        return;
      }
      const ringBtn = e.target.closest("[data-orrery-ring]");
      if (ringBtn) {
        const ri = parseInt(ringBtn.getAttribute("data-orrery-ring"), 10);
        if (instrument !== 0) {
          instrument = 0;
          astrolabeGroup.visible = true;
          platonicGroup.visible = false;
          svdGroup.visible = false;
          document.querySelectorAll("[data-orrery-mode]").forEach(function (b) {
            b.classList.toggle("on", parseInt(b.getAttribute("data-orrery-mode"), 10) === 0);
          });
        }
        activeRing = activeRing === ri ? -1 : ri;
        document.querySelectorAll("[data-orrery-ring]").forEach(function (b) {
          b.classList.toggle("on", parseInt(b.getAttribute("data-orrery-ring"), 10) === activeRing);
        });
        updateDesc(activeRing >= 0 ? "<strong>" + RING_SPECS[activeRing].label.replace(" — ", "</strong> — ") : INSTRUMENT_DESCS[0]);
      }
    });

    // Pointer drag with silky rotational inertia
    let dragging = false, lx = 0, ly = 0;
    let rotY = -0.42, rotX = 0.24, velY = 0, velX = 0, hoverX = 0, hoverY = 0;

    canvas.addEventListener("pointerdown", function (e) {
      dragging = true;
      lx = e.clientX; ly = e.clientY;
      canvas.setPointerCapture && canvas.setPointerCapture(e.pointerId);
      canvas.style.cursor = "grabbing";
    });
    window.addEventListener("pointermove", function (e) {
      if (dragging) {
        const dx = e.clientX - lx;
        const dy = e.clientY - ly;
        lx = e.clientX; ly = e.clientY;
        velY = dx * 0.0085;
        velX = dy * 0.0065;
        rotY += velY;
        rotX = Math.max(-1.1, Math.min(1.1, rotX + velX));
      } else if (wrap) {
        const r = wrap.getBoundingClientRect();
        if (e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom) {
          hoverX = ((e.clientX - r.left) / Math.max(1, r.width)) * 2 - 1;
          hoverY = ((e.clientY - r.top) / Math.max(1, r.height)) * 2 - 1;
        }
      }
    }, { passive: true });
    window.addEventListener("pointerup", function () {
      if (dragging) { dragging = false; canvas.style.cursor = "grab"; }
    });
    if (wrap) wrap.addEventListener("pointerleave", function () { hoverX = 0; hoverY = 0; });

    function resize() {
      const w = canvas.clientWidth || 540;
      const h = canvas.clientHeight || 500;
      renderer.setSize(w, h, false);
      camera.aspect = w / Math.max(1, h);
      camera.updateProjectionMatrix();
      root.scale.setScalar(w < 420 ? 0.84 : 1.0);
    }
    resize();
    window.addEventListener("resize", resize);

    let visible = true;
    if (window.IntersectionObserver && wrap) {
      new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
      }, { threshold: 0.02 }).observe(wrap);
    }

    let t = 0, expVal = 0, last = performance.now();
    function animate(now) {
      requestAnimationFrame(animate);
      if (!visible) { last = now; return; }
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      if (!reduced) t += dt;

      if (!dragging) {
        velY *= 0.93;
        velX *= 0.93;
        rotY += velY;
        rotX += velX;
        const restY = -0.38 + hoverX * 0.38 + (reduced ? 0 : Math.sin(t * 0.35) * 0.16);
        const restX = 0.22 + hoverY * 0.24 + (reduced ? 0 : Math.cos(t * 0.3) * 0.09);
        rotY += (restY - rotY) * Math.min(1, dt * 1.8);
        rotX += (restX - rotX) * Math.min(1, dt * 1.8);
      }

      root.rotation.y = rotY;
      root.rotation.x = rotX;
      root.position.y = reduced ? 0 : Math.sin(t * 1.05) * 0.07;

      expVal += ((exploded ? 1.0 : 0.0) - expVal) * Math.min(1, dt * 6.0);

      // Animate Instrument A: Armillary Astrolabe
      if (instrument === 0) {
        armRings.forEach(function (item, i) {
          const speed = (i % 2 === 0 ? 1 : -1) * (0.28 + i * 0.14);
          const amp = exploded ? 0.14 : 1.0;
          item.group.rotation.x = Math.sin(t * speed + i * 0.9) * 0.62 * amp + i * 0.24 * (1 - expVal);
          item.group.rotation.y = Math.cos(t * speed * 0.8 + i) * 0.55 * amp;
          item.group.rotation.z = t * speed * 0.35;
          item.group.position.z = (i - 2) * 0.72 * expVal;

          const isSelected = activeRing === i;
          const dim = activeRing >= 0 && !isSelected;
          item.mat.opacity = dim ? 0.26 : 1.0;
          item.mat.transparent = dim;
          item.mat.emissive.setHex(isSelected ? item.spec.col : 0x000000);
          item.mat.emissiveIntensity = isSelected ? 0.35 : 0.0;
        });
        coreGroup.rotation.y = t * 0.6;
        coreGroup.rotation.x = t * 0.4;
        coreGroup.position.z = 2.0 * expVal;
      }

      // Animate Instrument B: Kepler Platonic Solids
      if (instrument === 1) {
        platMeshes.forEach(function (g, i) {
          const s = (i % 2 === 0 ? 1 : -1) * (0.22 + i * 0.13);
          g.rotation.x = t * s * 0.7;
          g.rotation.y = t * s;
          g.position.z = (i - 2) * 0.85 * expVal;
        });
      }

      // Animate Instrument C: Live 3D SVD Shear & Principal Axes
      if (instrument === 2) {
        const shear = 0.52 * Math.sin(t * 0.9) + (exploded ? 0.45 : 0);
        const sx = 1.25 + 0.25 * Math.cos(t * 0.7);
        const sy = 0.88 + 0.22 * Math.sin(t * 0.8);
        const sz = 0.95;
        const pos = svdGridGeo.attributes.position.array;
        for (let i = 0; i < pos.length; i += 3) {
          const bx = svdBasePos[i];
          const by = svdBasePos[i + 1];
          const bz = svdBasePos[i + 2];
          pos[i] = sx * bx + shear * by;
          pos[i + 1] = sy * by + shear * 0.45 * bz;
          pos[i + 2] = sz * bz;
        }
        svdGridGeo.attributes.position.needsUpdate = true;
        svdArrows[0].setDirection(new THREE.Vector3(sx, 0, 0).normalize());
        svdArrows[0].setLength(1.65 * sx, 0.25, 0.14);
        svdArrows[1].setDirection(new THREE.Vector3(shear, sy, 0).normalize());
        svdArrows[1].setLength(1.55 * Math.hypot(shear, sy), 0.23, 0.13);
        svdArrows[2].setDirection(new THREE.Vector3(0, shear * 0.45, sz).normalize());
        svdArrows[2].setLength(1.45 * Math.hypot(shear * 0.45, sz), 0.21, 0.12);
      }

      renderer.render(scene, camera);
    }
    requestAnimationFrame(animate);
  }

  /* ========================================================================
     SCENE 3: Bespoke Live Mathematical Mini-Plots inside the 5 Volume Cards
     (Each Volume gets its own authentic live mathematical instrument plot!)
     ======================================================================== */
  function initTelemetryPlots() {
    const canvases = document.querySelectorAll(".vol-mini-canvas");
    if (!canvases.length) return;

    const items = [];
    canvases.forEach(function (cv, idx) {
      const ctx = cv.getContext("2d");
      if (!ctx) return;
      items.push({ cv: cv, ctx: ctx, kind: cv.getAttribute("data-mini") || "eigen", idx: idx });
    });

    function draw(it, t) {
      const cv = it.cv;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = cv.clientWidth || 128;
      const h = cv.clientHeight || 88;
      if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) {
        cv.width = Math.round(w * dpr);
        cv.height = Math.round(h * dpr);
      }
      const ctx = it.ctx;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.clearRect(0, 0, w, h);

      const cx = w * 0.5, cy = h * 0.5;
      // Subtle axes
      ctx.strokeStyle = "rgba(255,255,255,0.09)";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(6, cy); ctx.lineTo(w - 6, cy);
      ctx.moveTo(cx, 6); ctx.lineTo(cx, h - 6);
      ctx.stroke();

      if (it.kind === "eigen") {
        // Rotating eigenvector ellipse & principal axes
        const ang = t * 0.55;
        ctx.save();
        ctx.translate(cx, cy);
        ctx.rotate(ang);
        ctx.strokeStyle = "#f08c3a";
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.ellipse(0, 0, w * 0.36, h * 0.22, 0, 0, Math.PI * 2);
        ctx.stroke();
        ctx.strokeStyle = "#ffd166";
        ctx.beginPath();
        ctx.moveTo(-w * 0.36, 0); ctx.lineTo(w * 0.36, 0);
        ctx.moveTo(0, -h * 0.22); ctx.lineTo(0, h * 0.22);
        ctx.stroke();
        ctx.restore();
      } else if (it.kind === "calculus") {
        // Animated integral area under damped wave
        ctx.beginPath();
        for (let i = 0; i <= 48; i++) {
          const f = i / 48;
          const x = 8 + f * (w - 16);
          const u = (f - 0.5) * 6;
          const y = cy - Math.sin(u + t * 1.4) * Math.exp(-u * u * 0.14) * (h * 0.38);
          if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.strokeStyle = "#38bdf8";
        ctx.lineWidth = 1.8;
        ctx.stroke();
        ctx.lineTo(w - 8, cy); ctx.lineTo(8, cy); ctx.closePath();
        ctx.fillStyle = "rgba(56, 189, 248, 0.16)";
        ctx.fill();
      } else if (it.kind === "harmonic") {
        // Polar rose harmonic Y_l^m cross-section
        ctx.beginPath();
        for (let i = 0; i <= 120; i++) {
          const a = (i / 120) * Math.PI * 2;
          const r = Math.min(w, h) * 0.42 * Math.abs(Math.cos(3 * a + t * 0.7));
          const x = cx + Math.cos(a) * r;
          const y = cy + Math.sin(a) * r;
          if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.strokeStyle = "#f97362";
        ctx.lineWidth = 1.6;
        ctx.stroke();
      } else if (it.kind === "descent") {
        // Concentric loss contours + animated Adam trajectory
        for (let r = 1; r <= 4; r++) {
          ctx.beginPath();
          ctx.ellipse(cx + 8, cy + 4, r * 14, r * 8, -0.3, 0, Math.PI * 2);
          ctx.strokeStyle = "rgba(52, 211, 153, " + (0.45 - r * 0.08).toFixed(2) + ")";
          ctx.lineWidth = 1;
          ctx.stroke();
        }
        const prog = (t * 0.45) % 1;
        ctx.beginPath();
        for (let i = 0; i <= 24; i++) {
          const s = (i / 24) * prog;
          const x = 14 + (cx + 8 - 14) * (1 - Math.exp(-3.4 * s));
          const y = 14 + (cy + 4 - 14) * (1 - Math.exp(-3.4 * s)) + Math.sin(s * 14) * (1 - s) * 8;
          if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.strokeStyle = "#fbbf24";
        ctx.lineWidth = 1.8;
        ctx.stroke();
      } else {
        // Lorenz twin-lobe butterfly phase portrait
        ctx.beginPath();
        let x = 0.1, y = 0, z = 0;
        const steps = 260;
        for (let i = 0; i < steps; i++) {
          const dx = 10 * (y - x), dy = x * (28 - z) - y, dz = x * y - 2.66 * z;
          x += dx * 0.012; y += dy * 0.012; z += dz * 0.012;
          const px = cx + (x * Math.cos(t * 0.35) - y * Math.sin(t * 0.35)) * 2.1;
          const py = h - 8 - z * 1.45;
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.strokeStyle = "#c084fc";
        ctx.lineWidth = 1.3;
        ctx.stroke();
      }
    }

    let t = 0, last = performance.now();
    function tick(now) {
      const dt = Math.min(0.05, (now - last) / 1000);
      last = now;
      if (!reduced) t += dt;
      items.forEach(function (it) { draw(it, t); });
      if (!reduced) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  /* ========================================================================
     SCENE 4: Hero Subtle Architectural Ambient Light Field
     Ultra-clean, zero-clutter studio silk contour (never fights typography!)
     ======================================================================== */
  function initHeroConstellation() {
    const canvas = document.getElementById("heroAmbientCanvas");
    if (!canvas || !canWebGL()) return;
    const hero = canvas.closest(".frontispiece") || canvas.parentElement;

    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({ canvas: canvas, antialias: true, alpha: true, powerPreference: "high-performance" });
    } catch (e) { return; }
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(40, 16 / 9, 0.1, 100);
    camera.position.set(0, 0, 10);

    function isDark() {
      return document.documentElement.getAttribute("data-theme") === "dark";
    }

    // One ultra-minimal, serene 3D sculptural wave-plane tucked softly in the background
    const geo = new THREE.PlaneGeometry(24, 14, 64, 36);
    const vs = /* glsl */ `
      uniform float uTime;
      uniform vec2 uMouse;
      varying vec2 vUv;
      varying float vElev;
      void main() {
        vUv = uv;
        vec3 p = position;
        float w1 = sin(p.x * 0.32 + uTime * 0.28) * cos(p.y * 0.28 - uTime * 0.2) * 0.65;
        float w2 = sin((p.x - p.y) * 0.22 - uTime * 0.18) * 0.35;
        float ptr = exp(-length(uv - (uMouse * 0.5 + 0.5)) * 3.2) * 0.45;
        p.z += w1 + w2 + ptr;
        vElev = p.z;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0);
      }
    `;
    const fs = /* glsl */ `
      uniform float uDark;
      varying vec2 vUv;
      varying float vElev;
      void main() {
        // Ultra-delicate topographic iso-contour ribbons — whisper quiet!
        float contour = abs(fract(vElev * 3.2 - 0.5) - 0.5) / max(0.002, fwidth(vElev * 3.2));
        float line = 1.0 - smoothstep(0.0, 1.35, contour);
        // Soft edge vignette so edges melt invisibly into the studio backdrop
        float vx = smoothstep(0.0, 0.28, vUv.x) * smoothstep(1.0, 0.72, vUv.x);
        float vy = smoothstep(0.0, 0.25, vUv.y) * smoothstep(1.0, 0.75, vUv.y);
        // Keep left text zone extra serene; let contours emerge gracefully toward right/center
        float textCalm = smoothstep(0.18, 0.68, vUv.x);
        float mask = vx * vy * (0.22 + 0.78 * textCalm);

        vec3 colDark = mix(vec3(0.42, 0.54, 0.78), vec3(0.88, 0.66, 0.42), smoothstep(-0.6, 0.7, vElev));
        vec3 colLight = mix(vec3(0.14, 0.26, 0.44), vec3(0.68, 0.22, 0.16), smoothstep(-0.6, 0.7, vElev));
        vec3 col = mix(colLight, colDark, uDark);

        float alpha = line * mask * mix(0.085, 0.115, uDark);
        gl_FragColor = vec4(col, alpha);
      }
    `;

    const uniforms = {
      uTime: { value: 0 },
      uMouse: { value: new THREE.Vector2(0, 0) },
      uDark: { value: isDark() ? 1.0 : 0.0 }
    };

    const mat = new THREE.ShaderMaterial({
      vertexShader: vs,
      fragmentShader: fs,
      uniforms: uniforms,
      transparent: true,
      depthWrite: false,
      extensions: { derivatives: true }
    });
    const mesh = new THREE.Mesh(geo, mat);
    mesh.position.set(0, 0, -2.5);
    scene.add(mesh);

    document.addEventListener("themechange", function () {
      uniforms.uDark.value = isDark() ? 1.0 : 0.0;
    });

    // Sync subtle border accent with active Hero Specimen Plate
    document.addEventListener("click", function (e) {
      const tab = e.target.closest(".plate-tab[data-plate]");
      if (!tab) return;
      const frame = document.querySelector(".plate-frame");
      if (frame) frame.setAttribute("data-active-plate", tab.getAttribute("data-plate"));
    });

    let mx = 0, my = 0, cx = 0, cy = 0;
    window.addEventListener("pointermove", function (e) {
      mx = (e.clientX / Math.max(1, window.innerWidth)) * 2 - 1;
      my = -((e.clientY / Math.max(1, window.innerHeight)) * 2 - 1);
    }, { passive: true });

    function resize() {
      const w = canvas.clientWidth || (hero ? hero.clientWidth : 1200);
      const h = canvas.clientHeight || (hero ? hero.clientHeight : 680);
      renderer.setSize(w, h, false);
      camera.aspect = w / Math.max(1, h);
      camera.updateProjectionMatrix();
    }
    resize();
    window.addEventListener("resize", resize);

    let visible = true;
    if (window.IntersectionObserver && hero) {
      new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
      }, { threshold: 0.01 }).observe(hero);
    }

    let last = performance.now();
    function tick(now) {
      requestAnimationFrame(tick);
      if (!visible) { last = now; return; }
      const dt = Math.max(0, Math.min(0.05, (now - last) / 1000));
      last = now;
      if (!reduced) uniforms.uTime.value += dt;
      cx += (mx - cx) * Math.min(1, dt * 2.5);
      cy += (my - cy) * Math.min(1, dt * 2.5);
      uniforms.uMouse.value.set(cx, cy);
      renderer.render(scene, camera);
    }
    requestAnimationFrame(tick);
  }

  /* Public API for Math X-Ray HUD */
  window.Atelier3D = {
    setWireframe: function (on) {
      wireframeGlobal = !!on;
      wireframeTargets.forEach(function (m) { m.wireframe = wireframeGlobal; });
    },
    isWireframe: function () { return wireframeGlobal; },
    sceneCount: function () { return 3; },
    vertexCount: function () { return totalVertices; }
  };

  function boot() {
    initManifoldFoundry();
    initMathematicalOrrery();
    initTelemetryPlots();
    initHeroConstellation();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
