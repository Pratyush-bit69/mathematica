/* ==========================================================================
   EDUCATION SHOULD BE FREE — Interactive 3D Knowledge Orrery & Physics/Math Stage
   5 live WebGL modes: Knowledge Orrery, Math Torus Knot, GR Gravity Well,
   Quantum Orbital Cloud, and Twin Lorenz Strange Attractor.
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

  const MODES = {
    orrery: {
      eq: "Knowledge Orrery · Click any 3D Discipline Node to Explore",
      link: "#subjects",
      linkText: "Explore All Subjects →",
      paramLabel: "Orbit Speed",
      min: 0, max: 2.5, step: 0.1, val: 1.0
    },
    math: {
      eq: "r(u) = (R + cos 3u) eᵣ(2u) · Parametric Manifold",
      link: "mathematics.html",
      linkText: "Open Mathematics →",
      paramLabel: "Harmonic p",
      min: 1, max: 5, step: 0.5, val: 3.0
    },
    relativity: {
      eq: "ds² = −(1 − rₛ/r)c²dt² + (1 − rₛ/r)⁻¹dr² + r²dΩ²",
      link: "physics-reader.html#ch29",
      linkText: "Read Ch. 29 · General Relativity →",
      paramLabel: "Mass Warp M",
      min: 0.4, max: 2.2, step: 0.1, val: 1.2
    },
    quantum: {
      eq: "ψₙₗₘ(r,θ,φ) = Rₙₗ(r) Yₗᵐ(θ,φ) · iℏ∂ₜ|ψ⟩ = Ĥ|ψ⟩",
      link: "physics-reader.html#ch19",
      linkText: "Read Ch. 19 · Atomic Quantum Mechanics →",
      paramLabel: "Wave Phase",
      min: 0.5, max: 3.0, step: 0.1, val: 1.5
    },
    chaos: {
      eq: "ẋ = σ(y − x),  ẏ = x(ρ − z) − y,  ż = xy − βz",
      link: "physics-reader.html#ch9",
      linkText: "Read Ch. 9 · Chaos & Fluids →",
      paramLabel: "Rayleigh ρ",
      min: 18, max: 36, step: 1, val: 28
    }
  };

  function fallback2D(canvas) {
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    let t = 0;
    function draw() {
      const r = canvas.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.max(300, Math.round(r.width * dpr));
      canvas.height = Math.max(300, Math.round(r.height * dpr));
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const w = r.width, h = r.height, cx = w / 2, cy = h / 2;
      ctx.clearRect(0, 0, w, h);
      const dark = isDark();
      ctx.strokeStyle = dark ? "rgba(118,175,226,0.35)" : "rgba(27,77,126,0.28)";
      for (let i = 1; i <= 3; i++) {
        ctx.beginPath();
        ctx.ellipse(cx, cy, i * 65, i * 28, i * 0.3 + t * 0.15, 0, Math.PI * 2);
        ctx.stroke();
      }
      ctx.fillStyle = dark ? "#e06755" : "#b33224";
      ctx.beginPath();
      ctx.arc(cx + Math.cos(t) * 65, cy + Math.sin(t) * 28, 8, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = dark ? "#76afe2" : "#1b4d7e";
      ctx.beginPath();
      ctx.arc(cx + Math.cos(t * 0.7 + 2) * 130, cy + Math.sin(t * 0.7 + 2) * 56, 9, 0, Math.PI * 2);
      ctx.fill();
      t += 0.015;
      if (!reduced) requestAnimationFrame(draw);
    }
    draw();
  }

  function initPortal3D() {
    const canvas = document.getElementById("portalCanvas");
    if (!canvas) return;
    if (!canWebGL()) {
      fallback2D(canvas);
      return;
    }

    const stage = canvas.closest(".portal-stage") || canvas.parentElement;
    const tooltip = document.getElementById("portalTooltip");
    const eqEl = document.getElementById("portalEq");
    const linkEl = document.getElementById("portalEqLink");
    const paramSlider = document.getElementById("portalParam");
    const paramLabel = document.getElementById("portalParamLabel");
    const paramVal = document.getElementById("portalParamVal");
    const pauseBtn = document.getElementById("portalPause");
    const resetBtn = document.getElementById("portalReset");

    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({
        canvas: canvas,
        antialias: true,
        alpha: true,
        powerPreference: "high-performance"
      });
    } catch (e) {
      fallback2D(canvas);
      return;
    }

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.outputEncoding = THREE.sRGBEncoding;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.24;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(36, 1.25, 0.1, 120);
    camera.position.set(0, 1.65, 8.85);
    camera.lookAt(0, 0.18, 0);

    const root = new THREE.Group();
    root.position.y = 0.42;
    scene.add(root);

    // Rich deep-space knowledge starfield with multi-hue depth
    const STAR_N = 460;
    const starPos = new Float32Array(STAR_N * 3);
    const starCol = new Float32Array(STAR_N * 3);
    const starPalette = [
      new THREE.Color(0x93c5fd),
      new THREE.Color(0xf8fafc),
      new THREE.Color(0xfca5a5),
      new THREE.Color(0x6ee7b7),
      new THREE.Color(0xfde68a)
    ];
    for (let i = 0; i < STAR_N; i++) {
      const th = Math.random() * Math.PI * 2;
      const ph = Math.acos(2 * Math.random() - 1);
      const rad = 4.6 + Math.random() * 7.8;
      starPos[i * 3] = rad * Math.sin(ph) * Math.cos(th);
      starPos[i * 3 + 1] = rad * Math.cos(ph) * 0.72;
      starPos[i * 3 + 2] = rad * Math.sin(ph) * Math.sin(th);
      const sc = starPalette[i % starPalette.length];
      starCol[i * 3] = sc.r;
      starCol[i * 3 + 1] = sc.g;
      starCol[i * 3 + 2] = sc.b;
    }
    // Soft circular star texture so WebGL points render as round luminous pinpoints
    function makeGlowTex(innerRgba, outerRgba) {
      const c = document.createElement("canvas");
      c.width = 64; c.height = 64;
      const g = c.getContext("2d");
      const grad = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      grad.addColorStop(0, innerRgba);
      grad.addColorStop(0.35, outerRgba);
      grad.addColorStop(1, "rgba(0,0,0,0)");
      g.fillStyle = grad;
      g.fillRect(0, 0, 64, 64);
      const tex = new THREE.CanvasTexture(c);
      return tex;
    }
    const starTex = makeGlowTex("rgba(255,255,255,1)", "rgba(180,215,255,0.45)");

    const starGeo = new THREE.BufferGeometry();
    starGeo.setAttribute("position", new THREE.BufferAttribute(starPos, 3));
    starGeo.setAttribute("color", new THREE.BufferAttribute(starCol, 3));
    const starMat = new THREE.PointsMaterial({
      size: 0.14,
      map: starTex,
      vertexColors: true,
      transparent: true,
      opacity: 0.88,
      blending: THREE.AdditiveBlending,
      depthWrite: false
    });
    const stars = new THREE.Points(starGeo, starMat);
    root.add(stars);

    /* ================================================= MODE 1: ORRERY */
    const orreryGroup = new THREE.Group();
    root.add(orreryGroup);

    // Core luminous harmonic shader sphere (always obsidian cosmos lit)
    const coreUniforms = {
      uTime: { value: 0 },
      uDark: { value: 1.0 }
    };
    const coreMat = new THREE.ShaderMaterial({
      uniforms: coreUniforms,
      vertexShader: /* glsl */ `
        varying vec3 vNorm;
        varying vec3 vPos;
        varying vec2 vUv;
        void main() {
          vUv = uv;
          vNorm = normalize(normalMatrix * normal);
          vec4 wp = modelMatrix * vec4(position, 1.0);
          vPos = wp.xyz;
          gl_Position = projectionMatrix * viewMatrix * wp;
        }
      `,
      fragmentShader: /* glsl */ `
        uniform float uTime;
        uniform float uDark;
        varying vec3 vNorm;
        varying vec3 vPos;
        varying vec2 vUv;
        void main() {
          vec3 N = normalize(vNorm);
          vec3 V = normalize(cameraPosition - vPos);
          float NoV = max(dot(N, V), 0.0);
          float fres = pow(1.0 - NoV, 2.2);
          float lat = abs(fract(vUv.y * 12.0 - 0.5) - 0.5);
          float lon = abs(fract(vUv.x * 24.0 - 0.5) - 0.5);
          float grid = 1.0 - smoothstep(0.015, 0.055, min(lat, lon));
          vec3 deep = vec3(0.05, 0.09, 0.19);
          vec3 mid  = vec3(0.16, 0.38, 0.78);
          float pulse = 0.5 + 0.5 * sin(uTime * 1.5 + vUv.y * 6.2831);
          vec3 base = mix(deep, mid, 0.35 + 0.35 * NoV);
          float key = max(dot(N, normalize(vec3(-1.4, 2.2, 2.5))), 0.0);
          float spec = pow(max(dot(N, normalize(normalize(vec3(-1.4, 2.2, 2.5)) + V)), 0.0), 40.0);
          vec3 rim = mix(vec3(0.32, 0.68, 1.0), vec3(0.98, 0.45, 0.38), pulse * 0.45);
          vec3 col = base * (0.55 + 0.65 * key) + rim * fres * 1.35 + vec3(0.95, 0.98, 1.0) * spec * 0.55;
          col = mix(col, vec3(0.68, 0.86, 1.0), grid * (0.28 + 0.32 * fres));
          gl_FragColor = vec4(col, 1.0);
        }
      `
    });
    const coreSphere = new THREE.Mesh(new THREE.SphereGeometry(0.64, 48, 48), coreMat);
    orreryGroup.add(coreSphere);

    // Silky radial volumetric atmospheric aura behind core (zero hard edge)
    const auraTex = makeGlowTex("rgba(96,165,250,0.58)", "rgba(59,130,246,0.16)");
    const coreHalo = new THREE.Sprite(
      new THREE.SpriteMaterial({
        map: auraTex,
        transparent: true,
        blending: THREE.AdditiveBlending,
        depthWrite: false,
        opacity: 0.9
      })
    );
    coreHalo.scale.set(2.8, 2.8, 1);
    orreryGroup.add(coreHalo);

    // Luminous astrolabe orbital rings
    const ringSpecs = [
      { r: 1.52, tiltX: 0.32, tiltZ: 0.18, colorLight: 0xf46755, colorDark: 0xf46755 },
      { r: 2.28, tiltX: -0.26, tiltZ: -0.22, colorLight: 0x60a5fa, colorDark: 0x60a5fa },
      { r: 3.02, tiltX: 0.18, tiltZ: -0.30, colorLight: 0x34d399, colorDark: 0x34d399 }
    ];
    const orbitalRings = ringSpecs.map(function (rs) {
      const m = new THREE.Mesh(
        new THREE.TorusGeometry(rs.r, 0.011, 14, 140),
        new THREE.MeshBasicMaterial({
          color: rs.colorDark,
          transparent: true,
          opacity: 0.52,
          blending: THREE.AdditiveBlending
        })
      );
      m.rotation.set(Math.PI / 2 + rs.tiltX, 0, rs.tiltZ);
      m.userData.spec = rs;
      orreryGroup.add(m);
      return m;
    });

    // Interactive Discipline Nodes
    const clickTargets = [];
    const planets = [];

    function addNode(opts) {
      const grp = new THREE.Group();
      const mesh = new THREE.Mesh(opts.geo, opts.mat);
      grp.add(mesh);
      if (opts.ringGeo) {
        const ring = new THREE.Mesh(opts.ringGeo, opts.ringMat);
        ring.rotation.x = Math.PI * 0.42;
        grp.add(ring);
      }
      // Invisible larger hit sphere for effortless hover & click
      const hit = new THREE.Mesh(
        new THREE.SphereGeometry(opts.hitRadius || 0.45, 16, 16),
        new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false })
      );
      hit.userData.nodeMeta = opts.meta;
      grp.add(hit);
      clickTargets.push(hit);

      orreryGroup.add(grp);
      planets.push({ grp: grp, mesh: mesh, opts: opts });
    }

    // Mathematics Node (Orbit 1)
    addNode({
      orbitR: 1.52, speed: 0.52, phase: 0.5, tiltX: 0.32, tiltZ: 0.18,
      geo: new THREE.TorusKnotGeometry(0.21, 0.065, 96, 18, 2, 3),
      mat: new THREE.MeshStandardMaterial({
        color: 0xf46755, emissive: 0x7f1d1d, emissiveIntensity: 0.55,
        roughness: 0.22, metalness: 0.48
      }),
      hitRadius: 0.48,
      meta: { title: "Mathematics", sub: "36 Chapters · 17 Plates · Math Lab", href: "mathematics.html" }
    });

    // Physics Node (Orbit 2)
    addNode({
      orbitR: 2.28, speed: -0.36, phase: 2.7, tiltX: -0.26, tiltZ: -0.22,
      geo: new THREE.SphereGeometry(0.23, 36, 36),
      mat: new THREE.MeshStandardMaterial({
        color: 0x3b82f6, emissive: 0x1e3a8a, emissiveIntensity: 0.55,
        roughness: 0.2, metalness: 0.52
      }),
      ringGeo: new THREE.TorusGeometry(0.38, 0.016, 12, 72),
      ringMat: new THREE.MeshBasicMaterial({ color: 0x34d399, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending }),
      hitRadius: 0.52,
      meta: { title: "Physics (Zero to Hero)", sub: "63 Chapters · 32 Plates · Physics Lab", href: "physics.html" }
    });

    // Upcoming Discipline Nodes (Orbit 3)
    [
      { phase: 0.8, title: "Computer Science & AI", sub: "Coming Soon · Free Forever", col: 0x34d399, geo: new THREE.OctahedronGeometry(0.14) },
      { phase: 2.4, title: "Chemistry", sub: "Coming Soon · Free Forever", col: 0xf59e0b, geo: new THREE.DodecahedronGeometry(0.13) },
      { phase: 4.1, title: "Biology & Neuroscience", sub: "Coming Soon · Free Forever", col: 0xa78bfa, geo: new THREE.IcosahedronGeometry(0.13) },
      { phase: 5.5, title: "Economics & Finance", sub: "Coming Soon · Free Forever", col: 0x94a3b8, geo: new THREE.BoxGeometry(0.18, 0.18, 0.18) }
    ].forEach(function (u) {
      addNode({
        orbitR: 3.02, speed: 0.22, phase: u.phase, tiltX: 0.18, tiltZ: -0.30,
        geo: u.geo,
        mat: new THREE.MeshStandardMaterial({
          color: u.col, emissive: u.col, emissiveIntensity: 0.3,
          roughness: 0.3, metalness: 0.4, transparent: true, opacity: 0.92
        }),
        hitRadius: 0.36,
        meta: { title: u.title, sub: u.sub, href: "#upcoming" }
      });
    });

    // Subtle luminous spacetime lattice under the orrery
    const gridGeo = new THREE.PlaneGeometry(8.5, 8.5, 30, 30);
    const gp = gridGeo.attributes.position;
    for (let i = 0; i < gp.count; i++) {
      const gx = gp.getX(i), gy = gp.getY(i);
      const r = Math.sqrt(gx * gx + gy * gy + 0.55);
      gp.setZ(i, -1.05 / r);
    }
    gridGeo.computeVertexNormals();
    const orreryGrid = new THREE.Mesh(
      gridGeo,
      new THREE.MeshBasicMaterial({ color: 0x60a5fa, wireframe: true, transparent: true, opacity: 0.13 })
    );
    orreryGrid.rotation.x = -Math.PI / 2;
    orreryGrid.position.y = -1.18;
    orreryGroup.add(orreryGrid);

    const amb = new THREE.AmbientLight(0xdbeafe, 0.65);
    const dir1 = new THREE.DirectionalLight(0xfff5e6, 1.35);
    dir1.position.set(4, 6, 5);
    const dir2 = new THREE.DirectionalLight(0x60a5fa, 0.95);
    dir2.position.set(-5, -2, 4);
    const dir3 = new THREE.PointLight(0xf46755, 0.9, 14);
    dir3.position.set(2, -1.5, 3);
    scene.add(amb, dir1, dir2, dir3);

    /* =================================== MODES 2-4: PARAMETRIC GLSL SURFACE */
    const surfUniforms = {
      uTime: { value: 0 },
      uMode: { value: 0 }, // 0=math, 1=relativity, 2=quantum
      uParam: { value: 3.0 },
      uDark: { value: 1.0 },
      uAccent: { value: new THREE.Color(0xf46755) },
      uSec: { value: new THREE.Color(0x3b82f6) }
    };

    const surfVS = /* glsl */ `
      uniform float uTime;
      uniform float uMode;
      uniform float uParam;
      varying vec3 vNormal;
      varying vec3 vWorldPos;
      varying vec2 vUv;
      varying float vElev;
      const float PI = 3.14159265359;

      vec3 evalP(vec2 uv, float m, float t, float p) {
        if (m < 0.5) {
          // Math Torus Knot (2, p)
          float u = uv.x * 2.0 * PI;
          float v = uv.y * 2.0 * PI;
          float q = floor(p + 0.5);
          float R = 1.48 + 0.52 * cos(q * u + t * 0.25);
          vec3 c = vec3(R * cos(2.0 * u), 0.75 * sin(q * u + t * 0.25), R * sin(2.0 * u));
          float u2 = u + 0.01;
          float R2 = 1.48 + 0.52 * cos(q * u2 + t * 0.25);
          vec3 c2 = vec3(R2 * cos(2.0 * u2), 0.75 * sin(q * u2 + t * 0.25), R2 * sin(2.0 * u2));
          vec3 T = normalize(c2 - c);
          vec3 N = normalize(cross(T, vec3(0.0, 1.0, 0.05)));
          vec3 B = cross(T, N);
          return c + (N * cos(v) + B * sin(v)) * 0.34;
        }
        if (m < 1.5) {
          // General Relativity Flamm's Paraboloid / Gravity Well
          float rad = 0.42 + uv.x * 2.55;
          float ang = uv.y * 2.0 * PI;
          float well = -1.65 * p / (rad + 0.18) + 0.42 + 0.05 * sin(rad * 6.0 - t * 2.4);
          return vec3(rad * cos(ang), well, rad * sin(ang));
        }
        // Quantum Spherical Harmonic Y_3^2 Orbital
        float th = uv.y * PI;
        float ph = uv.x * 2.0 * PI;
        float rad = 1.25 + 0.65 * pow(abs(sin(th)), 1.6) * cos(3.0 * ph + t * p * 0.6)
                         + 0.35 * (3.0 * cos(th) * cos(th) - 1.0);
        rad = max(0.32, rad);
        return vec3(rad * sin(th) * cos(ph), rad * cos(th), rad * sin(th) * sin(ph));
      }

      void main() {
        vUv = uv;
        vec3 pos = evalP(uv, uMode, uTime, uParam);
        float e = 0.004;
        vec3 pu = evalP(uv + vec2(e, 0.0), uMode, uTime, uParam);
        vec3 pv = evalP(uv + vec2(0.0, e), uMode, uTime, uParam);
        vec3 N = normalize(cross(pu - pos, pv - pos));
        vElev = pos.y;
        vNormal = normalize(normalMatrix * N);
        vec4 wp = modelMatrix * vec4(pos, 1.0);
        vWorldPos = wp.xyz;
        gl_Position = projectionMatrix * viewMatrix * wp;
      }
    `;

    const surfFS = /* glsl */ `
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
        float fres = pow(1.0 - NoV, 2.3);
        vec3 L1 = normalize(vec3(-2.4, 3.6, 3.2));
        float d1 = max(dot(N, L1), 0.0);
        float spec = pow(max(dot(N, normalize(L1 + V)), 0.0), 42.0);
        float gu = abs(fract(vUv.x * 22.0 - 0.5) - 0.5) / max(0.002, fwidth(vUv.x * 22.0));
        float gv = abs(fract(vUv.y * 22.0 - 0.5) - 0.5) / max(0.002, fwidth(vUv.y * 22.0));
        float grid = 1.0 - min(min(gu, gv), 1.0);
        float h = clamp((vElev + 1.4) / 2.8, 0.0, 1.0);
        vec3 lBase = mix(vec3(0.92, 0.90, 0.86), mix(uSec, uAccent, h), 0.32);
        vec3 dBase = mix(vec3(0.09, 0.12, 0.18), mix(uSec, uAccent, h), 0.48);
        vec3 col = mix(lBase, dBase, uDark) * (0.48 + 0.58 * d1);
        col += mix(uAccent, vec3(1.0), 0.35) * fres * mix(0.32, 0.65, uDark);
        col += vec3(1.0) * spec * mix(0.45, 0.72, uDark);
        vec3 lc = mix(vec3(0.12, 0.14, 0.18), vec3(0.95, 0.93, 0.88), uDark);
        col = mix(col, lc, grid * 0.18);
        gl_FragColor = vec4(col, 0.98);
      }
    `;

    const surfMesh = new THREE.Mesh(
      new THREE.PlaneGeometry(1, 1, 96, 96),
      new THREE.ShaderMaterial({
        vertexShader: surfVS,
        fragmentShader: surfFS,
        uniforms: surfUniforms,
        side: THREE.DoubleSide,
        transparent: true,
        extensions: { derivatives: true }
      })
    );
    surfMesh.visible = false;
    root.add(surfMesh);

    // Relativity Black Hole & Photon Ring
    const bhGroup = new THREE.Group();
    const bhSphere = new THREE.Mesh(
      new THREE.SphereGeometry(0.44, 32, 32),
      new THREE.MeshBasicMaterial({ color: 0x050608 })
    );
    const photonRing = new THREE.Mesh(
      new THREE.TorusGeometry(0.56, 0.024, 16, 80),
      new THREE.MeshBasicMaterial({ color: 0xdfab4e, transparent: true, opacity: 0.92 })
    );
    photonRing.rotation.x = Math.PI / 2;
    bhGroup.add(bhSphere, photonRing);
    bhGroup.position.y = -0.55;
    bhGroup.visible = false;
    root.add(bhGroup);

    // Quantum Probability Point Cloud
    const Q_N = 650;
    const qArr = new Float32Array(Q_N * 3);
    for (let i = 0; i < Q_N; i++) {
      const th = Math.acos(2 * Math.random() - 1);
      const ph = Math.random() * Math.PI * 2;
      const r = 1.6 + Math.random() * 1.4;
      qArr[i * 3] = r * Math.sin(th) * Math.cos(ph);
      qArr[i * 3 + 1] = r * Math.cos(th);
      qArr[i * 3 + 2] = r * Math.sin(th) * Math.sin(ph);
    }
    const qGeo = new THREE.BufferGeometry();
    qGeo.setAttribute("position", new THREE.BufferAttribute(qArr, 3));
    const qCloud = new THREE.Points(qGeo, new THREE.PointsMaterial({
      color: 0xa892f5,
      size: 0.13,
      map: starTex,
      transparent: true,
      opacity: 0.85,
      blending: THREE.AdditiveBlending,
      depthWrite: false
    }));
    qCloud.visible = false;
    root.add(qCloud);

    /* ======================================== MODE 5: TWIN LORENZ ATTRACTOR */
    const LORENZ_N = 2000;
    const lGroup = new THREE.Group();
    lGroup.visible = false;
    root.add(lGroup);

    function makeLorenzRibbon(eps, colorHex) {
      const pos = new Float32Array(LORENZ_N * 3);
      const geo = new THREE.BufferGeometry();
      geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
      const line = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: colorHex, transparent: true, opacity: 0.85 }));
      const head = new THREE.Mesh(new THREE.SphereGeometry(0.075, 16, 16), new THREE.MeshBasicMaterial({ color: colorHex }));
      lGroup.add(line, head);
      return { pos: pos, geo: geo, line: line, head: head, eps: eps };
    }
    const lorA = makeLorenzRibbon(0.0, 0x1b4d7e);
    const lorB = makeLorenzRibbon(0.02, 0xb33224);

    function rebuildLorenz(rho) {
      [lorA, lorB].forEach(function (rb) {
        let x = 0.1 + rb.eps, y = 0, z = 0;
        for (let i = 0; i < LORENZ_N; i++) {
          const dx = 10 * (y - x), dy = x * (rho - z) - y, dz = x * y - (8 / 3) * z;
          x += dx * 0.008; y += dy * 0.008; z += dz * 0.008;
          rb.pos[i * 3] = x * 0.105;
          rb.pos[i * 3 + 1] = (z - rho * 0.85) * 0.105;
          rb.pos[i * 3 + 2] = y * 0.105;
        }
        rb.geo.attributes.position.needsUpdate = true;
      });
    }
    rebuildLorenz(28);

    /* =================================================== STATE & INTERACTION */
    let activeMode = "orrery";
    let paramValNow = 1.0;
    let paused = false;
    let rotX = 0.18, rotY = -0.32;
    let targetRotX = 0.18, targetRotY = -0.32;
    let dragging = false, didDrag = false, px = 0, py = 0;
    let hoveredMeta = null;

    const raycaster = new THREE.Raycaster();
    const pointer = new THREE.Vector2(-99, -99);

    function applyThemeColors() {
      // Observatory viewport is always deep-space obsidian for dramatic museum lighting
      coreUniforms.uDark.value = 1.0;
      surfUniforms.uDark.value = 1.0;
      orbitalRings.forEach(function (r) {
        r.material.color.setHex(r.userData.spec.colorDark);
      });
      orreryGrid.material.color.setHex(0x60a5fa);
      orreryGrid.material.opacity = 0.14;
      starMat.opacity = 0.78;
      lorA.line.material.color.setHex(0x60a5fa);
      lorA.head.material.color.setHex(0x93c5fd);
      lorB.line.material.color.setHex(0xf46755);
      lorB.head.material.color.setHex(0xfca5a5);
    }

    function setMode(m) {
      activeMode = MODES[m] ? m : "orrery";
      const cfg = MODES[activeMode];
      paramValNow = cfg.val;

      if (eqEl) eqEl.textContent = cfg.eq;
      if (linkEl) {
        linkEl.href = cfg.link;
        linkEl.textContent = cfg.linkText;
      }
      if (paramSlider && paramLabel && paramVal) {
        paramLabel.textContent = cfg.paramLabel;
        paramSlider.min = cfg.min;
        paramSlider.max = cfg.max;
        paramSlider.step = cfg.step;
        paramSlider.value = cfg.val;
        paramVal.textContent = String(cfg.val);
      }

      orreryGroup.visible = activeMode === "orrery";
      surfMesh.visible = activeMode === "math" || activeMode === "relativity" || activeMode === "quantum";
      bhGroup.visible = activeMode === "relativity";
      qCloud.visible = activeMode === "quantum";
      lGroup.visible = activeMode === "chaos";

      if (activeMode === "math") {
        surfUniforms.uMode.value = 0;
        surfUniforms.uAccent.value.setHex(0xb33224);
        surfUniforms.uSec.value.setHex(0x1b4d7e);
      } else if (activeMode === "relativity") {
        surfUniforms.uMode.value = 1;
        surfUniforms.uAccent.value.setHex(0xdfab4e);
        surfUniforms.uSec.value.setHex(0x1b4d7e);
      } else if (activeMode === "quantum") {
        surfUniforms.uMode.value = 2;
        surfUniforms.uAccent.value.setHex(0x5b3cc4);
        surfUniforms.uSec.value.setHex(0x1d6b59);
      }
      surfUniforms.uParam.value = paramValNow;

      document.querySelectorAll(".portal-mode-btn").forEach(function (b) {
        const on = b.getAttribute("data-portal-mode") === activeMode;
        b.classList.toggle("on", on);
        b.setAttribute("aria-selected", on ? "true" : "false");
      });
    }

    document.querySelectorAll(".portal-mode-btn").forEach(function (b) {
      b.addEventListener("click", function () {
        setMode(b.getAttribute("data-portal-mode"));
      });
    });

    if (paramSlider) {
      paramSlider.addEventListener("input", function () {
        paramValNow = parseFloat(paramSlider.value);
        if (paramVal) paramVal.textContent = String(paramValNow);
        surfUniforms.uParam.value = paramValNow;
        if (activeMode === "chaos") rebuildLorenz(paramValNow);
      });
    }

    if (pauseBtn) {
      pauseBtn.addEventListener("click", function () {
        paused = !paused;
        pauseBtn.textContent = paused ? "Play" : "Pause";
      });
    }
    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        targetRotX = 0.18;
        targetRotY = -0.32;
      });
    }

    canvas.addEventListener("pointerdown", function (e) {
      dragging = true;
      didDrag = false;
      px = e.clientX;
      py = e.clientY;
    });
    window.addEventListener("pointermove", function (e) {
      const rect = canvas.getBoundingClientRect();
      if (rect.width > 0 && rect.height > 0) {
        pointer.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
        pointer.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
      }
      if (dragging) {
        const dx = e.clientX - px, dy = e.clientY - py;
        if (Math.abs(dx) > 3 || Math.abs(dy) > 3) didDrag = true;
        targetRotY += dx * 0.008;
        targetRotX = Math.max(-0.9, Math.min(0.9, targetRotX + dy * 0.008));
        px = e.clientX;
        py = e.clientY;
      }
    });
    window.addEventListener("pointerup", function () {
      dragging = false;
    });

    canvas.addEventListener("click", function () {
      if (didDrag || activeMode !== "orrery" || !hoveredMeta) return;
      if (hoveredMeta.href && hoveredMeta.href.charAt(0) === "#") {
        const el = document.querySelector(hoveredMeta.href);
        if (el) el.scrollIntoView({ behavior: "smooth" });
      } else if (hoveredMeta.href) {
        location.href = hoveredMeta.href;
      }
    });

    document.addEventListener("themechange", applyThemeColors);

    function resize() {
      const r = stage.getBoundingClientRect();
      const w = Math.max(300, Math.round(r.width));
      const h = Math.max(300, Math.round(r.height));
      renderer.setSize(w, h, false);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
    }
    if (window.ResizeObserver) new ResizeObserver(resize).observe(stage);
    window.addEventListener("resize", resize);
    resize();

    let inView = true;
    if (window.IntersectionObserver) {
      new IntersectionObserver(function (entries) {
        inView = entries[0].isIntersecting;
      }, { threshold: 0.05 }).observe(stage);
    }

    setMode("orrery");
    applyThemeColors();

    let simTime = 0;
    let lastTs = performance.now();

    function animate(now) {
      requestAnimationFrame(animate);
      const dt = Math.min(0.05, (now - lastTs) / 1000);
      lastTs = now;
      if (!inView || document.hidden) return;

      if (!paused && !reduced) {
        const speedMul = activeMode === "orrery" ? paramValNow : 1.0;
        simTime += dt * speedMul;
        if (!dragging) targetRotY += dt * 0.14;
      }

      rotX += (targetRotX - rotX) * 0.08;
      rotY += (targetRotY - rotY) * 0.08;
      root.rotation.x = rotX;
      root.rotation.y = rotY;

      coreUniforms.uTime.value = simTime;
      surfUniforms.uTime.value = simTime;
      stars.rotation.y = simTime * 0.025;

      if (activeMode === "orrery") {
        coreSphere.rotation.y = simTime * 0.25;
        planets.forEach(function (p) {
          const ang = p.opts.phase + simTime * p.opts.speed;
          const x = Math.cos(ang) * p.opts.orbitR;
          const z = Math.sin(ang) * p.opts.orbitR;
          const v = new THREE.Vector3(x, 0, z);
          v.applyEuler(new THREE.Euler(p.opts.tiltX, 0, p.opts.tiltZ));
          p.grp.position.copy(v);
          p.mesh.rotation.y += dt * 0.9;
          p.mesh.rotation.x += dt * 0.4;
        });

        // Raycast hover check for clickable discipline nodes
        raycaster.setFromCamera(pointer, camera);
        const hits = raycaster.intersectObjects(clickTargets, false);
        if (hits.length && pointer.x > -1 && pointer.x < 1) {
          hoveredMeta = hits[0].object.userData.nodeMeta;
          canvas.style.cursor = dragging ? "grabbing" : "pointer";
          if (tooltip && hoveredMeta) {
            const p3 = hits[0].object.getWorldPosition(new THREE.Vector3()).project(camera);
            const sx = ((p3.x + 1) / 2) * stage.clientWidth;
            const sy = ((-p3.y + 1) / 2) * stage.clientHeight;
            tooltip.style.left = Math.max(85, Math.min(stage.clientWidth - 85, sx)) + "px";
            tooltip.style.top = Math.max(55, sy) + "px";
            tooltip.innerHTML = "<b>" + hoveredMeta.title + "</b><span>" + hoveredMeta.sub + "</span>";
            tooltip.classList.add("show");
          }
        } else {
          hoveredMeta = null;
          canvas.style.cursor = dragging ? "grabbing" : "grab";
          if (tooltip) tooltip.classList.remove("show");
        }
      } else {
        if (tooltip) tooltip.classList.remove("show");
        if (activeMode === "quantum") qCloud.rotation.y = simTime * 0.22;
        if (activeMode === "chaos") {
          const idx = Math.floor((simTime * 110) % (LORENZ_N - 1)) * 3;
          lorA.head.position.set(lorA.pos[idx], lorA.pos[idx + 1], lorA.pos[idx + 2]);
          lorB.head.position.set(lorB.pos[idx], lorB.pos[idx + 1], lorB.pos[idx + 2]);
        }
      }

      renderer.render(scene, camera);
    }

    requestAnimationFrame(animate);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", initPortal3D);
  else initPortal3D();
})();
