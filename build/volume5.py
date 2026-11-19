"""Volume V — Pure Mathematics, Discrete Structures, Geometry & Time Series (Chapters 23–30).

Adds the complete pure-mathematics, discrete-math, geometry, PDE/game-theory, and
financial time-series expansion seamlessly to MATHEMATICA's treatise data pipeline:
  Ch. 23 — Number Theory, Modular Arithmetic & Cryptography
  Ch. 24 — Abstract Algebra: Groups, Rings, Fields & Galois Theory
  Ch. 25 — Graph Theory, Network Flows & Discrete Structures  (+ Figure 13)
  Ch. 26 — Real Analysis, Metric Spaces & Functional Analysis
  Ch. 27 — Complex Analysis, Contour Integration & Conformal Mapping  (+ Figure 14)
  Ch. 28 — Topology, Differential Geometry & Lie Groups  (+ Figure 15)
  Ch. 29 — Partial Differential Equations & Game Theory
  Ch. 30 — Financial Time Series, State-Space Models & Kalman Filtering  (+ Figure 16)
"""
from enhancements import md_runs, para, display, sol, proof, verify


def bullet(text):
    return {"type": "bullet", "runs": md_runs(text)}


def tier(title):
    return {"type": "tier", "title": title}


def figure(num, src, caption):
    return {"type": "figure", "num": num, "src": src, "caption": md_runs(caption)}


def sym_table(title, columns, rows):
    return {
        "title": title,
        "columns": columns,
        "rows": [[md_runs(c) for c in row] for row in rows],
    }


def thm(num, title, statement_blocks, proof_title, proof_body):
    return [
        {"type": "theorem", "num": num, "title": title, "runs": []},
        *statement_blocks,
        proof(proof_title, proof_body),
    ]


def ex(num, title, q_text, sol_blocks):
    return [
        {"type": "example", "num": num, "title": title, "runs": []},
        {"type": "question", "label": "Question", "runs": md_runs(q_text)},
        *sol_blocks,
    ]


def prob(num, title, stmt_text, sol_text, extra_blocks=None):
    blocks = [
        {"type": "problem", "num": num, "title": title, "runs": md_runs(stmt_text)},
        sol(sol_text),
    ]
    if extra_blocks:
        blocks.extend(extra_blocks)
    return blocks


def make_chapter(num, title, intro_title, intro_body, st, sections):
    return {
        "num": num,
        "volume": 5,
        "title": title,
        "page": None,
        "intro": [],
        "introBox": {"title": intro_title, "runs": md_runs(intro_body)},
        "symbolTable": st,
        "sections": sections,
    }


# =========================================================================
# CHAPTER 23 — NUMBER THEORY, MODULAR ARITHMETIC & CRYPTOGRAPHY
# =========================================================================

def ch23():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"$a \equiv b \pmod{n}$",
             r"$a$ and $b$ leave the exact same remainder when divided by $n$ (equivalently $n \mid (a - b)$).",
             r"$29 \equiv 5 \pmod{12}$ because $29 - 5 = 24 = 2 \times 12$."],
            [r"$\gcd(a, b)$ & Bézout",
             r"Greatest common divisor of $a, b$; always expressible as an integer linear combination $ax + by = \gcd(a, b)$.",
             r"$\gcd(35, 15) = 5 = 1\cdot 35 - 2\cdot 15$."],
            [r"Totient $\varphi(n)$",
             r"Count of integers in $\{1, \ldots, n\}$ coprime to $n$; order of the multiplicative group $\mathbb{Z}_{n}^{\times}$.",
             r"$\varphi(15) = \varphi(3)\varphi(5) = 2 \times 4 = 8$."],
            [r"$E(\mathbb{F}_{p})$",
             r"Elliptic curve $y^{2} \equiv x^{3} + ax + b \pmod{p}$ with point-addition group law powering modern cryptography.",
             r"Multiplying $k \cdot G$ is fast ($O(\log k)$), but recovering $k$ from $k \cdot G$ is the hard ECDLP."],
        ],
    )

    s1 = {
        "num": "23.1",
        "title": "Divisibility, The Euclidean Algorithm & Bézout's Identity",
        "blocks": [
            para(r"For integers $a, b \in \mathbb{Z}$ with $b > 0$, the Division Algorithm guarantees unique integers $q$ (quotient) and $r$ (remainder) such that $a = bq + r$ with $0 \leq r < b$. Because $\gcd(a, b) = \gcd(b, r)$, iterating remainder steps $r_{k-1} = q_{k+1} r_{k} + r_{k+1}$ terminates at the last non-zero remainder $r_{m} = \gcd(a, b)$ in $O(\log \min(a,b))$ steps (Lamé's Theorem)."),
            para(r"Running the Euclidean quotients backward (the Extended Euclidean Algorithm) constructs explicit integers $x, y \in \mathbb{Z}$ satisfying Bézout's identity:"),
            display(r"$ax + by = \gcd(a, b).$"),
            bullet(r"Modular Inverse Criterion: $a$ has a multiplicative inverse $a^{-1} \pmod{n}$ if and only if $\gcd(a, n) = 1$, obtained directly from $ax + ny = 1 \implies x \equiv a^{-1} \pmod{n}$."),
            bullet(r"Euclid's Lemma: If a prime $p$ divides $ab$, then $p \mid a$ or $p \mid b$ — the engine behind unique prime factorization."),
        ],
    }

    s2 = {
        "num": "23.2",
        "title": "Congruences, Euler–Fermat, CRT, RSA & Elliptic Curves",
        "blocks": [
            para(r"Modulo $n$, the coprime residue classes form the multiplicative group $\mathbb{Z}_{n}^{\times}$ of order $\varphi(n) = n \prod_{p \mid n}\left(1 - \frac{1}{p}\right)$. For pairwise coprime moduli $n_{1}, \ldots, n_{k}$ with $N = \prod_{i=1}^{k} n_{i}$, the Chinese Remainder Theorem (CRT) establishes the ring isomorphism:"),
            display(r"$\mathbb{Z}/N\mathbb{Z} \;\cong\; \mathbb{Z}/n_{1}\mathbb{Z} \times \mathbb{Z}/n_{2}\mathbb{Z} \times \cdots \times \mathbb{Z}/n_{k}\mathbb{Z}.$"),
            para(r"RSA Public-Key Encryption: Choose distinct large primes $p, q$, set $N = pq$ and $\varphi(N) = (p-1)(q-1)$, pick $e$ with $\gcd(e, \varphi(N)) = 1$, and compute $d \equiv e^{-1} \pmod{\varphi(N)}$. Encryption $c \equiv m^{e} \pmod{N}$ is inverted by $c^{d} \equiv m^{ed} \equiv m^{1 + k\varphi(N)} \equiv m \pmod{N}$."),
            para(r"Elliptic Curves over Finite Fields: Over $\mathbb{F}_{p}$ ($p > 3$), a non-singular cubic $E: y^{2} = x^{3} + ax + b$ ($4a^{3} + 27b^{2} \not\equiv 0 \pmod{p}$) together with the point at infinity $\mathcal{O}$ forms an abelian group under the chord-and-tangent law. Given $P = (x_{1}, y_{1})$ and $Q = (x_{2}, y_{2})$ with $x_{1} \neq x_{2}$, their sum $R = P + Q = (x_{3}, y_{3})$ is:"),
            display(r"$\lambda = \frac{y_{2} - y_{1}}{x_{2} - x_{1}} \pmod{p}, \qquad x_{3} = \lambda^{2} - x_{1} - x_{2}, \qquad y_{3} = \lambda(x_{1} - x_{3}) - y_{1}.$"),
        ],
    }

    s3 = {
        "num": "23.3",
        "title": "Chapter 23 Worked Examples (23.1 – 23.3)",
        "blocks": [
            *ex("23.1", "Extended Euclidean Algorithm & Modular Inverse",
                r"Find $\gcd(252, 105)$ and compute the multiplicative inverse of $17 \pmod{43}$.",
                [
                    sol(r"First apply Euclidean division to $252$ and $105$: $252 = 2(105) + 42$, $105 = 2(42) + 21$, $42 = 2(21) + 0$, so $\gcd(252, 105) = 21$."),
                    para(r"Next find $17^{-1} \pmod{43}$ via Euclidean steps and back-substitution:"),
                    display(r"$\begin{aligned} 43 &= 2(17) + 9, \\ 17 &= 1(9) + 8, \\ 9 &= 1(8) + 1 \implies 1 = 9 - 8 = 9 - (17 - 9) = 2(9) - 17 = 2(43 - 2\cdot 17) - 17 = 2(43) - 5(17). \end{aligned}$"),
                    para(r"Reducing modulo $43$ gives $-5 \cdot 17 \equiv 1 \pmod{43}$, so $17^{-1} \equiv -5 \equiv 38 \pmod{43}$ (check: $17 \times 38 = 646 = 15 \times 43 + 1$)."),
                ]),
            *ex("23.2", "Solving a Three-Modulus CRT System",
                r"Find the smallest positive integer $x$ satisfying $x \equiv 2 \pmod{3}$, $x \equiv 3 \pmod{5}$, and $x \equiv 2 \pmod{7}$.",
                [
                    sol(r"Here $N = 3 \times 5 \times 7 = 105$, with partial products $N_{1} = 35$, $N_{2} = 21$, $N_{3} = 15$."),
                    para(r"Compute each modular inverse $y_{i} \equiv N_{i}^{-1} \pmod{n_{i}}$: $35 \equiv 2 \pmod{3} \implies y_{1} = 2$; $21 \equiv 1 \pmod{5} \implies y_{2} = 1$; $15 \equiv 1 \pmod{7} \implies y_{3} = 1$."),
                    display(r"$x \equiv 2(35)(2) + 3(21)(1) + 2(15)(1) = 140 + 63 + 30 = 233 \equiv 23 \pmod{105}.$"),
                ]),
            *ex("23.3", "Toy RSA Key Generation, Encryption & Decryption",
                r"With primes $p = 11$, $q = 13$ and public exponent $e = 7$, compute the private key $d$, encrypt message $m = 9$, and verify decryption.",
                [
                    sol(r"Compute $N = 11 \times 13 = 143$ and $\varphi(N) = 10 \times 12 = 120$. Since $7 \times 103 = 721 = 6(120) + 1$, the private exponent is $d = 103$."),
                    para(r"Encrypt via repeated squaring modulo $143$: $9^{2} = 81$, $9^{4} = 6561 \equiv 126 \equiv -17$, so $c \equiv 9^{7} = 9^{4}\cdot 9^{2}\cdot 9 \equiv (-17)(81)(9) \equiv 48 \pmod{143}$."),
                    para(r"Decrypting computes $48^{103} \equiv 9 \pmod{143}$ (easily checked via CRT: $48 \equiv 4 \pmod{11}$ and $4^{3} = 64 \equiv 9 \pmod{11}$; $48 \equiv 9 \pmod{13}$ and $9^{7} \equiv 9 \pmod{13}$)."),
                ]),
        ],
    }

    s4 = {
        "num": "23.4",
        "title": "Chapter 23 Graded Practice Problems (23.1 – 23.8)",
        "blocks": [
            *thm(
                "23.1",
                "Fundamental Theorem of Arithmetic, Euler–Fermat Theorem & CRT",
                [
                    para(r"1. Unique Factorization: Every integer $n \geq 2$ admits a representation $n = p_{1}^{e_{1}} \cdots p_{r}^{e_{r}}$ as a product of primes, unique up to permutation of factors."),
                    para(r"2. Euler's Theorem: If $\gcd(a, n) = 1$, then $a^{\varphi(n)} \equiv 1 \pmod{n}$. In particular, for any prime $p$ and $p \nmid a$, Fermat's Little Theorem gives $a^{p-1} \equiv 1 \pmod{p}$."),
                ],
                "Multiplicative Cancellation in $\\mathbb{Z}_{n}^{\\times}$ & Prime-Divisor Induction",
                r"1. Existence follows by strong induction on $n$. For uniqueness, suppose $p_{1}\cdots p_{r} = q_{1}\cdots q_{s}$. Then $p_{1} \mid q_{1}\cdots q_{s}$; by Euclid's Lemma, $p_{1} \mid q_{j}$ for some $j$, forcing $p_{1} = q_{j}$ since both are prime. Cancelling and inducting completes uniqueness. "
                r"2. Let $R = \{r_{1}, \ldots, r_{\varphi(n)}\}$ be a reduced residue system modulo $n$. Because $\gcd(a, n) = 1$, multiplication by $a$ is a bijection on $R$, so $\prod_{i=1}^{\varphi(n)} (a r_{i}) \equiv \prod_{i=1}^{\varphi(n)} r_{i} \pmod{n}$. Factoring out $a^{\varphi(n)}$ and cancelling the invertible product $\prod r_{i} \in \mathbb{Z}_{n}^{\times}$ yields $a^{\varphi(n)} \equiv 1 \pmod{n}.\quad\blacksquare$",
            ),
            tier("Tier 1: Modular Arithmetic & Divisibility Warm-Ups (23.1 – 23.2)"),
            *prob("23.1", "Last Two Digits via Euler's Theorem",
                  r"Compute the last two decimal digits of $7^{2026}$.",
                  r"We need $7^{2026} \pmod{100}$. Since $\gcd(7, 100) = 1$ and $\varphi(100) = 100(1 - \frac{1}{2})(1 - \frac{1}{5}) = 40$, Euler's theorem gives $7^{40} \equiv 1 \pmod{100}$. Write $2026 = 50 \times 40 + 26$. Even better, $7^{4} = 2401 \equiv 1 \pmod{100}$, so $7^{2026} = (7^{4})^{506}\cdot 7^{2} \equiv 1 \cdot 49 = 49 \pmod{100}$. The last two digits are $49$."),
            *prob("23.2", "Linear Diophantine Equation",
                  r"Find all integer solutions $(x, y) \in \mathbb{Z}^{2}$ to $18x + 42y = 30$.",
                  r"Compute $\gcd(18, 42) = 6$. Since $6 \mid 30$, solutions exist. Divide through by $6$ to obtain $3x + 7y = 5$. One particular solution is $(x_{0}, y_{0}) = (-3, 2)$ (since $3(-3) + 7(2) = 5$). The general integer solution is $x = -3 + 7t,\; y = 2 - 3t$ for any $t \in \mathbb{Z}$."),
            tier("Tier 2: Primality, Totients & Quadratic Residues (23.3 – 23.5)"),
            *prob("23.3", "Euler's Criterion & Legendre Symbol",
                  r"Determine whether $x^{2} \equiv 5 \pmod{19}$ has a solution using Euler's criterion and quadratic reciprocity.",
                  r"By Euler's criterion for odd prime $p = 19$, $\left(\frac{5}{19}\right) \equiv 5^{(19-1)/2} = 5^{9} \pmod{19}$. Compute $5^{2} = 25 \equiv 6$, $5^{4} \equiv 36 \equiv -2$, $5^{8} \equiv 4$, so $5^{9} \equiv 20 \equiv 1 \pmod{19}$. Equivalently, by Quadratic Reciprocity, $\left(\frac{5}{19}\right) = \left(\frac{19}{5}\right) = \left(\frac{4}{5}\right) = +1$. Thus $5$ is a quadratic residue mod $19$ (explicitly $9^{2} = 81 \equiv 5 \pmod{19}$, so $x \equiv \pm 9 \pmod{19}$)."),
            *prob("23.4", "Wilson's Theorem Evaluation",
                  r"Evaluate $16! \pmod{19}$ without multiplying out $16!$.",
                  r"By Wilson's theorem, $18! \equiv -1 \pmod{19}$. Write $18! = 18 \cdot 17 \cdot 16! \equiv (-1)(-2)\cdot 16! = 2 \cdot 16! \equiv -1 \pmod{19}$. Multiplying both sides by $2^{-1} \equiv 10 \pmod{19}$ gives $16! \equiv -10 \equiv 9 \pmod{19}$."),
            *prob("23.5", "Totient Divisor Sum Identity",
                  r"Prove Gauss's identity $\sum_{d \mid n} \varphi(d) = n$ for every positive integer $n$.",
                  r"Partition $\{1, 2, \ldots, n\}$ into sets $S_{d} = \{k \in \{1, \ldots, n\} : \gcd(k, n) = n/d\}$ indexed by divisors $d \mid n$. Setting $k = m(n/d)$, we have $\gcd(k, n) = n/d \iff \gcd(m, d) = 1$ with $1 \leq m \leq d$, so $|S_{d}| = \varphi(d)$. Since the sets $S_{d}$ partition $\{1, \ldots, n\}$, summing their cardinalities gives $\sum_{d \mid n} \varphi(d) = n$."),
            tier("Tier 3 & 4: Cryptography, Elliptic Curves & Prime Distribution (23.6 – 23.8)"),
            *prob("23.6", "Point Doubling on an Elliptic Curve over $\\mathbb{F}_{17}$",
                  r"On the elliptic curve $E: y^{2} \equiv x^{3} + 2x + 2 \pmod{17}$, compute $2P$ for $P = (5, 1)$.",
                  r"First check $P \in E$: $1^{2} = 1$ and $5^{3} + 2(5) + 2 = 137 = 8(17) + 1 \equiv 1 \pmod{17}$. The tangent slope is $\lambda = \frac{3x_{1}^{2} + a}{2y_{1}} = \frac{3(25) + 2}{2(1)} = \frac{77}{2} \equiv 9 \cdot 9 = 81 \equiv 13 \pmod{17}$ (since $2^{-1} \equiv 9 \pmod{17}$). Then $x_{3} \equiv 13^{2} - 2(5) = 159 \equiv 6 \pmod{17}$, and $y_{3} \equiv 13(5 - 6) - 1 = -14 \equiv 3 \pmod{17}$. Hence $2P = (6, 3)$."),
            *prob("23.7", "Diffie–Hellman Key Exchange Security Reduction",
                  r"In a cyclic group $G = \langle g \rangle$ of prime order $q$, Alice sends $A = g^{a}$ and Bob sends $B = g^{b}$. Show both derive the same shared secret $K = g^{ab}$ and state the Computational vs. Decisional Diffie–Hellman assumptions.",
                  r"Alice computes $B^{a} = (g^{b})^{a} = g^{ab}$ and Bob computes $A^{b} = (g^{a})^{b} = g^{ab}$ by associativity of group exponentiation. CDH states that given $(g, g^{a}, g^{b})$, computing $g^{ab}$ is infeasible in polynomial time; DDH is stronger, asserting $(g, g^{a}, g^{b}, g^{ab})$ is computationally indistinguishable from $(g, g^{a}, g^{b}, g^{c})$ for uniform random $c \in \mathbb{Z}_{q}$."),
            *prob("23.8", "Euler Product of the Riemann Zeta Function",
                  r"For $\operatorname{Re}(s) > 1$, prove Euler's product identity $\zeta(s) = \sum_{n=1}^{\infty} n^{-s} = \prod_{p \text{ prime}} (1 - p^{-s})^{-1}$ and deduce that infinitely many primes exist.",
                  r"For each prime $p$, expand the convergent geometric series $(1 - p^{-s})^{-1} = \sum_{k=0}^{\infty} p^{-ks}$. Taking the finite product over all primes $p \leq N$ and invoking unique prime factorization yields every integer $n$ whose prime factors are $\leq N$ exactly once, so $\left|\zeta(s) - \prod_{p \leq N}(1 - p^{-s})^{-1}\right| \leq \sum_{n > N} n^{-\operatorname{Re}(s)} \to 0$ as $N \to \infty$. Because the harmonic series $\zeta(1) = \sum n^{-1}$ diverges while any finite product $\prod_{p \leq N}(1 - p^{-1})^{-1}$ is finite, there must be infinitely many primes."),
        ],
    }

    return make_chapter(
        23,
        "Number Theory, Modular Arithmetic & Cryptography",
        "Why Primes, Congruences & Elliptic Curves Secure Modern Computation",
        r"Number theory begins with the simplest object in mathematics — the integers $\mathbb{Z}$ — yet underpins RSA, Diffie–Hellman, elliptic-curve digital signatures, hashing, and error-correcting codes. We build from Euclid's algorithm and unique factorization to Euler–Fermat, the Chinese Remainder Theorem, quadratic reciprocity, and elliptic curve groups over $\mathbb{F}_{p}$.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 24 — ABSTRACT ALGEBRA: GROUPS, RINGS, FIELDS & GALOIS THEORY
# =========================================================================

def ch24():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"Group $(G, \cdot)$",
             r"Set of symmetries closed under an associative operation with identity $e$ and inverses $g^{-1}$.",
             r"Dihedral group $D_{3} \cong S_{3}$ of the $6$ symmetries of an equilateral triangle."],
            [r"Quotient $G/N$",
             r"Group formed by collapsing a normal subgroup $N \trianglelefteq G$ into a single identity element.",
             r"$\mathbb{Z}/n\mathbb{Z}$ collapses all multiples $n\mathbb{Z}$ to $0$, recovering mod-$n$ arithmetic."],
            [r"Ring & Ideal $I \trianglelefteq R$",
             r"Ring has addition and multiplication; ideal $I$ absorbs multiplication by all of $R$, enabling quotients $R/I$.",
             r"$\mathbb{R}[x]/(x^{2}+1) \cong \mathbb{C}$ constructs the complex numbers from real polynomials."],
            [r"$\operatorname{Gal}(L/K)$",
             r"Group of field automorphisms of extension $L$ fixing base field $K$ pointwise — permutes roots of polynomials.",
             r"$\operatorname{Gal}(\mathbb{C}/\mathbb{R}) = \{\mathrm{id},\, z \mapsto \bar{z}\} \cong \mathbb{Z}_{2}$."],
        ],
    )

    s1 = {
        "num": "24.1",
        "title": "Group Axioms, Subgroups, Cosets & Lagrange's Theorem",
        "blocks": [
            para(r"A group $(G, \cdot)$ is a set equipped with an associative binary operation possessing an identity $e$ and an inverse $g^{-1}$ for every $g \in G$. A subset $H \leq G$ is a subgroup if it is non-empty and closed under $ab^{-1} \in H$. The left cosets $gH = \{gh : h \in H\}$ partition $G$ into disjoint blocks all of equal cardinality $|H|$, immediately giving Lagrange's Theorem: for finite $G$, $|H|$ divides $|G|$ and the order $\operatorname{ord}(g)$ of any element divides $|G|$."),
            para(r"A homomorphism $\phi: G \to H$ preserves structure: $\phi(ab) = \phi(a)\phi(b)$. Its kernel $\ker\phi = \{g \in G : \phi(g) = e_{H}\}$ is always a normal subgroup ($gKg^{-1} = K$ for all $g \in G$), which is the exact condition needed for coset multiplication $(aN)(bN) = (ab)N$ to be well-defined in the quotient group $G/N$."),
            display(r"$G / \ker\phi \;\cong\; \operatorname{im}\phi \qquad \text{(First Isomorphism Theorem)}.$"),
        ],
    }

    s2 = {
        "num": "24.2",
        "title": "Group Actions, Rings, Finite Fields & Galois Theory",
        "blocks": [
            para(r"When a group $G$ acts on a set $X$, the Orbit-Stabilizer Theorem links the orbit $G \cdot x$ and stabilizer $G_{x} = \{g \in G : g \cdot x = x\}$ via $|G \cdot x| = [G : G_{x}] = |G| / |G_{x}|$. Counting orbits under symmetry gives Burnside's Lemma: $|X/G| = \frac{1}{|G|}\sum_{g \in G} |X^{g}|$."),
            para(r"Rings, Ideals & Fields: In a commutative ring $R$ with $1$, an ideal $M$ is maximal iff $R/M$ is a field, and an ideal $P$ is prime iff $R/P$ is an integral domain. For any field $K$ and irreducible polynomial $p(x) \in K[x]$ of degree $d$, the quotient $L = K[x]/(p(x))$ is a field extension of degree $[L:K] = d$ in which $p(x)$ acquires a root. In particular, finite fields $\mathbb{F}_{p^{n}}$ exist uniquely for every prime power $p^{n}$ (powering Reed–Solomon codes and AES encryption)."),
            para(r"Galois Theory: A polynomial $f(x) \in K[x]$ is solvable by radicals over $K$ (characteristic $0$) if and only if its Galois group $\operatorname{Gal}(L/K)$ is a solvable group. Because $S_{5}$ contains the non-abelian simple group $A_{5}$ of order $60$, $S_{5}$ is not solvable — proving the Abel–Ruffini Theorem that no general radical formula exists for quintic or higher-degree polynomials."),
        ],
    }

    s3 = {
        "num": "24.3",
        "title": "Chapter 24 Worked Examples (24.1 – 24.3)",
        "blocks": [
            *ex("24.1", "Constructing the Finite Field $\\mathbb{F}_{4}$ & Multiplication Table",
                r"Show that $p(x) = x^{2} + x + 1$ is irreducible over $\mathbb{F}_{2}$ and compute the inverse of $\alpha$ in $\mathbb{F}_{4} = \mathbb{F}_{2}[x]/(x^{2} + x + 1)$.",
                [
                    sol(r"A quadratic polynomial over a field is irreducible iff it has no roots in the field. Testing both elements of $\mathbb{F}_{2}$: $p(0) = 1 \neq 0$ and $p(1) = 1 + 1 + 1 = 1 \neq 0$, so $p(x)$ is irreducible."),
                    para(r"Let $\alpha = x + (p(x))$, so $\alpha^{2} + \alpha + 1 = 0 \implies \alpha^{2} = \alpha + 1$ (since $-1 = 1$ in $\mathbb{F}_{2}$). The $4$ elements of $\mathbb{F}_{4}$ are $\{0, 1, \alpha, \alpha + 1\}$. Since $\alpha(\alpha + 1) = \alpha^{2} + \alpha = 1$, we obtain $\alpha^{-1} = \alpha + 1$."),
                ]),
            *ex("24.2", "Burnside's Lemma for Necklace Colorings",
                r"How many distinct necklaces of $4$ beads can be formed using $k$ colors if two necklaces are equivalent under rotation ($C_{4}$)?",
                [
                    sol(r"The cyclic group $C_{4} = \{e, r, r^{2}, r^{3}\}$ acts on the $k^{4}$ colorings. Count fixed colorings $|X^{g}|$ for each $g \in C_{4}$:"),
                    bullet(r"Identity $e$ (4 cycles of length 1): $k^{4}$ fixed colorings."),
                    bullet(r"$r$ and $r^{3}$ (1 cycle of length 4): all beads must match, giving $k$ each."),
                    bullet(r"$r^{2}$ (2 cycles of length 2): opposite beads must match, giving $k^{2}$."),
                    display(r"$|X / C_{4}| = \frac{1}{4}\left(k^{4} + k^{2} + 2k\right).$"),
                ]),
            *ex("24.3", "Galois Group of the Biquadratic Extension $\\mathbb{Q}(\\sqrt{2}, \\sqrt{3})$",
                r"Determine the degree $[\mathbb{Q}(\sqrt{2}, \sqrt{3}) : \mathbb{Q}]$ and its Galois group.",
                [
                    sol(r"Since $\sqrt{3} \notin \mathbb{Q}(\sqrt{2})$ (otherwise $(a + b\sqrt{2})^{2} = 3$ forces $2ab = 0$, impossible), the Tower Law gives $[\mathbb{Q}(\sqrt{2}, \sqrt{3}) : \mathbb{Q}] = [\mathbb{Q}(\sqrt{2}, \sqrt{3}) : \mathbb{Q}(\sqrt{2})]\,[\mathbb{Q}(\sqrt{2}) : \mathbb{Q}] = 2 \times 2 = 4$."),
                    para(r"Any $\sigma \in \operatorname{Gal}(\mathbb{Q}(\sqrt{2}, \sqrt{3}) / \mathbb{Q})$ maps $\sqrt{2} \mapsto \pm\sqrt{2}$ and $\sqrt{3} \mapsto \pm\sqrt{3}$ independently. Every non-identity element has order $2$, so $\operatorname{Gal}(\mathbb{Q}(\sqrt{2}, \sqrt{3}) / \mathbb{Q}) \cong \mathbb{Z}_{2} \times \mathbb{Z}_{2}$ (the Klein four-group $V_{4}$)."),
                ]),
        ],
    }

    s4 = {
        "num": "24.4",
        "title": "Chapter 24 Graded Practice Problems (24.1 – 24.8)",
        "blocks": [
            *thm(
                "24.1",
                "Lagrange's Theorem, First Isomorphism Theorem & Fundamental Theorem of Galois Theory",
                [
                    para(r"1. Lagrange's Theorem: For any subgroup $H \leq G$ of a finite group $G$, $|G| = [G : H]\,|H|$."),
                    para(r"2. First Isomorphism Theorem: For any group homomorphism $\phi: G \to H$, $\bar{\phi}(g\ker\phi) = \phi(g)$ defines an isomorphism $G/\ker\phi \cong \operatorname{im}\phi$."),
                    para(r"3. Fundamental Theorem of Galois Theory: For a finite Galois extension $L/K$, there is an order-reversing bijection $E \leftrightarrow \operatorname{Gal}(L/E)$ between intermediate fields $K \subseteq E \subseteq L$ and subgroups $H \leq \operatorname{Gal}(L/K)$, with $E/K$ normal iff $H \trianglelefteq \operatorname{Gal}(L/K)$."),
                ],
                "Coset Partition Bijection & Well-Defined Quotient Map",
                r"1. Define $a \sim b \iff a^{-1}b \in H$. Reflexivity, symmetry, and transitivity follow immediately from the subgroup axioms, so left cosets $gH$ partition $G$. Left multiplication $h \mapsto gh$ is a bijection $H \to gH$, so every coset has size $|H|$, giving $|G| = [G : H]|H|$. "
                r"2. If $aK = bK$ ($K = \ker\phi$), then $a^{-1}b \in K \implies \phi(a^{-1}b) = e_{H} \implies \phi(a) = \phi(b)$, so $\bar{\phi}$ is well-defined; conversely $\phi(a) = \phi(b) \implies a^{-1}b \in K \implies aK = bK$, proving injectivity. Surjectivity onto $\operatorname{im}\phi$ and the homomorphism law are immediate.$\quad\blacksquare$",
            ),
            tier("Tier 1: Subgroups, Cyclic Groups & Permutations (24.1 – 24.2)"),
            *prob("24.1", "Groups of Prime Order Are Cyclic",
                  r"Prove that every group $G$ of prime order $p$ is cyclic and isomorphic to $\mathbb{Z}/p\mathbb{Z}$.",
                  r"Pick any non-identity element $g \in G$ ($g \neq e$). Its cyclic subgroup $\langle g \rangle$ has order $> 1$. By Lagrange's theorem, $|\langle g \rangle|$ divides the prime $p$, forcing $|\langle g \rangle| = p = |G|$. Hence $G = \langle g \rangle$, and $k \mapsto g^{k}$ gives an isomorphism $\mathbb{Z}/p\mathbb{Z} \cong G$."),
            *prob("24.2", "Cycle Decomposition & Parity in $S_{6}$",
                  r"Decompose $\sigma = (1\,3\,5)(2\,4\,3)(1\,6)$ into disjoint cycles, find its order, and determine whether $\sigma \in A_{6}$.",
                  r"Tracing right-to-left: $1 \mapsto 6$, $6 \mapsto 1$ (no, $6 \mapsto 1 \mapsto 3$), wait carefully: $1 \to 6 \to 6 \to 6$; $6 \to 1 \to 1 \to 3$; $3 \to 3 \to 2 \to 2$; $2 \to 2 \to 4 \to 4$; $4 \to 4 \to 3 \to 5$; $5 \to 5 \to 5 \to 1$. Thus $\sigma = (1\,6\,3\,2\,4\,5)$ is a single $6$-cycle! Its order is $6$, and a $6$-cycle factors into $5$ transpositions (odd), so $\sigma \notin A_{6}$."),
            tier("Tier 2: Normal Subgroups, Sylow & Rings (24.3 – 24.5)"),
            *prob("24.3", "Index-2 Subgroups Are Always Normal",
                  r"Prove that any subgroup $H \leq G$ of index $[G : H] = 2$ is normal in $G$.",
                  r"There are only two left cosets ($H$ and $G \setminus H$) and only two right cosets ($H$ and $G \setminus H$). For $g \in H$, $gH = H = Hg$. For $g \notin H$, $gH$ must be the complement $G \setminus H$, and likewise $Hg = G \setminus H$, so $gH = Hg$ for all $g \in G$."),
            *prob("24.4", "No Simple Group of Order $15$",
                  r"Use Sylow's Theorems to prove that every group $G$ of order $15$ is cyclic (isomorphic to $\mathbb{Z}_{15}$).",
                  r"Since $15 = 3 \times 5$, the number of Sylow $5$-subgroups satisfies $n_{5} \equiv 1 \pmod{5}$ and $n_{5} \mid 3$, forcing $n_{5} = 1$. Likewise $n_{3} \equiv 1 \pmod{3}$ and $n_{3} \mid 5$, forcing $n_{3} = 1$. Both unique Sylow subgroups $P \cong \mathbb{Z}_{3}$ and $Q \cong \mathbb{Z}_{5}$ are normal with $P \cap Q = \{e\}$ and $|PQ| = 15$, so $G \cong P \times Q \cong \mathbb{Z}_{3} \times \mathbb{Z}_{5} \cong \mathbb{Z}_{15}$."),
            *prob("24.5", "Determinant Kernel & Quotient of $GL_{n}(\\mathbb{R})$",
                  r"Show that $SL_{n}(\mathbb{R}) \trianglelefteq GL_{n}(\mathbb{R})$ and identify the quotient $GL_{n}(\mathbb{R}) / SL_{n}(\mathbb{R})$.",
                  r"The determinant $\det: GL_{n}(\mathbb{R}) \to (\mathbb{R}^{\times}, \cdot)$ is a surjective group homomorphism because $\det(AB) = \det(A)\det(B)$ and $\operatorname{diag}(c, 1, \ldots, 1)$ has determinant $c$. Its kernel is precisely $SL_{n}(\mathbb{R}) = \{A : \det A = 1\}$, which is therefore normal, and by the First Isomorphism Theorem $GL_{n}(\mathbb{R}) / SL_{n}(\mathbb{R}) \cong \mathbb{R}^{\times}$."),
            tier("Tier 3 & 4: Polynomial Ideals, Galois Groups & Equivariant ML (24.6 – 24.8)"),
            *prob("24.6", "Eisenstein's Irreducibility Criterion",
                  r"Prove that $f(x) = x^{5} - 6x + 3$ is irreducible in $\mathbb{Q}[x]$.",
                  r"Apply Eisenstein's Criterion with prime $p = 3$: $3 \nmid 1$ (leading coefficient), $3 \mid 0, 0, 0, -6, 3$ (all remaining coefficients), and $3^{2} = 9 \nmid 3$ (constant term). Therefore $f(x)$ is irreducible over $\mathbb{Z}[x]$, and by Gauss's Lemma irreducible over $\mathbb{Q}[x]$."),
            *prob("24.7", "Why $x^{5} - 6x + 3 = 0$ Cannot Be Solved by Radicals",
                  r"Given that $f(x) = x^{5} - 6x + 3$ is irreducible over $\mathbb{Q}$ and has exactly $3$ real roots and $2$ non-real complex conjugate roots, prove its Galois group is $S_{5}$.",
                  r"Since $f$ is irreducible of prime degree $5$, $5$ divides $|\operatorname{Gal}(f)|$, so by Cauchy's theorem $\operatorname{Gal}(f)$ contains a $5$-cycle. Complex conjugation fixes the $3$ real roots and swaps the $2$ non-real roots, supplying a transposition $(ij) \in \operatorname{Gal}(f)$. Any subgroup of $S_{5}$ containing both a $5$-cycle and a transposition generates all of $S_{5}$. Since $S_{5}$ is not solvable, $f$ is unsolvable by radicals."),
            *prob("24.8", "Group-Equivariant Convolutional Layers in Deep Learning",
                  r"Show that standard 2D convolution $(f \star k)(x) = \sum_{y} f(y)k(y - x)$ is translation-equivariant under $(\mathbb{R}^{2}, +)$: $(L_{t} f) \star k = L_{t}(f \star k)$ where $(L_{t}f)(x) = f(x - t)$.",
                  r"Compute $((L_{t}f) \star k)(x) = \sum_{y} f(y - t)k(y - x)$. Substitute $u = y - t$ (so $y = u + t$): this becomes $\sum_{u} f(u)k(u + t - x) = \sum_{u} f(u)k(u - (x - t)) = (f \star k)(x - t) = (L_{t}(f \star k))(x)$. Replacing translations by any group $G$ yields Cohen & Welling's Group-Equivariant CNNs (G-CNNs)."),
        ],
    }

    return make_chapter(
        24,
        "Abstract Algebra: Groups, Rings, Fields & Galois Theory",
        "Why Symmetry, Quotient Structures & Finite Fields Unify Pure Math, Coding & Equivariant AI",
        r"Abstract algebra strips away concrete numbers to study pure structure — symmetry groups, polynomial quotients, finite fields $\mathbb{F}_{p^{n}}$, and root permutations. From Lagrange and Sylow to Burnside counting, Abel–Ruffini unsolvability of the quintic, and group-equivariant neural networks, every theorem is built directly from the axioms.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 25 — GRAPH THEORY, NETWORK FLOWS & DISCRETE STRUCTURES (+ FIG 13)
# =========================================================================

def ch25():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"Graph $G = (V, E)$",
             r"Vertices $V$ joined by edges $E$; Handshaking Lemma states $\sum_{v \in V} \deg(v) = 2|E|$.",
             r"A tree on $n$ vertices is connected and acyclic, always having exactly $|E| = n - 1$ edges."],
            [r"Laplacian $L = D - A$",
             r"Positive semi-definite matrix whose quadratic form is $x^{\top}Lx = \sum_{(i,j)\in E}(x_{i}-x_{j})^{2} \geq 0$.",
             r"Number of zero eigenvalues of $L$ equals the number of connected components of $G$."],
            [r"$s\text{–}t$ Cut $(S, T)$",
             r"Partition of $V$ with source $s \in S$, sink $t \in T$; capacity $c(S, T) = \sum_{u \in S, v \in T} c(u, v)$.",
             r"Max-Flow Min-Cut: maximum throughput equals the tightest bottleneck cut capacity."],
            [r"Ramsey $R(s, t)$",
             r"Minimum $n$ such that any red/blue edge coloring of $K_{n}$ contains a red $K_{s}$ or blue $K_{t}$.",
             r"$R(3, 3) = 6$: among any $6$ people, at least $3$ mutually know or mutually don't know each other."],
        ],
    )

    s1 = {
        "num": "25.1",
        "title": "Formal Logic, Trees, Eulerian Tours & Planar Graphs",
        "blocks": [
            para(r"Discrete mathematics begins with propositional and predicate logic (truth tables, De Morgan equivalences $\neg(\forall x\,P(x)) \equiv \exists x\,\neg P(x)$, modus ponens, and structural induction) and extends directly to graphs $G = (V, E)$."),
            bullet(r"Eulerian Circuits: A connected graph has a closed walk traversing every edge exactly once if and only if every vertex has even degree (Euler's Königsberg Bridges Theorem)."),
            bullet(r"Trees & Cayley's Formula: A graph on $n$ vertices is a tree iff it is connected with $n - 1$ edges. There are exactly $n^{n-2}$ labelled trees on $n$ vertices (Prüfer bijection)."),
            bullet(r"Planar Graphs: Any connected planar drawing with $V$ vertices, $E$ edges, and $F$ faces satisfies Euler's Formula $V - E + F = 2$. For simple planar graphs with $V \geq 3$, every face has $\geq 3$ edges, yielding $E \leq 3V - 6$ — immediately proving $K_{5}$ ($E=10 > 9$) is non-planar."),
        ],
    }

    s2 = {
        "num": "25.2",
        "title": "Spectral Graph Theory, Network Flows & Ramsey Bounds",
        "blocks": [
            para(r"Given adjacency matrix $A$ and degree matrix $D = \operatorname{diag}(d_{1}, \ldots, d_{n})$, the combinatorial Graph Laplacian $L = D - A$ is symmetric positive semi-definite with Dirichlet energy:"),
            display(r"$x^{\top} L x = \sum_{(i,j) \in E} (x_{i} - x_{j})^{2} \geq 0, \qquad 0 = \lambda_{1} \leq \lambda_{2} \leq \cdots \leq \lambda_{n}.$"),
            para(r"The second smallest eigenvalue $\lambda_{2}$ (the Fiedler value / algebraic connectivity) measures how tightly connected $G$ is: Cheeger's Inequality bounds the minimum normalized cut conductance $h(G)$ via $\frac{\lambda_{2}^{\mathrm{norm}}}{2} \leq h(G) \leq \sqrt{2\lambda_{2}^{\mathrm{norm}}}$. Signing vertices by the Fiedler eigenvector $v_{2}$ yields spectral clustering, while message passing over normalized $L$ defines Graph Neural Networks (GCNs)."),
            figure(
                13,
                "assets/img/figures/fig-13-ch25.png",
                r"Figure 13: (13A) Two-Community Graph Partitioned by the Sign of the Fiedler Eigenvector $v_{2}$; (13B) Graph Laplacian Eigenvalue Spectrum $L = D - A$ Highlighting Algebraic Connectivity $\lambda_{2}$; (13C) Directed $s\text{–}t$ Flow Network Illustrating the Saturated Min-Cut Bottleneck ($f_{\max} = c(S, T) = 19$).",
            ),
            para(r"Network Flows & Matchings: Ford–Fulkerson augments flow along residual paths until no $s \to t$ path remains in the residual graph $G_{f}$, at which point the reachable vertices $S$ form a minimum cut with $c(S, T) = |f|$. Applying Max-Flow Min-Cut to bipartite networks yields Hall's Marriage Theorem and König's Theorem."),
        ],
    }

    s3 = {
        "num": "25.3",
        "title": "Chapter 25 Worked Examples (25.1 – 25.3)",
        "blocks": [
            *ex("25.1", "Exact Laplacian Spectrum of the Complete Graph $K_{n}$ & Spanning Trees",
                r"Compute all eigenvalues of the Graph Laplacian $L$ of $K_{n}$, and use Kirchhoff's Matrix-Tree Theorem to re-derive Cayley's formula $\tau(K_{n}) = n^{n-2}$.",
                [
                    sol(r"For $K_{n}$, every vertex has degree $n - 1$ and $A = J - I$ (where $J = \mathbf{1}\mathbf{1}^{\top}$ is the all-ones matrix). Thus:"),
                    display(r"$L = D - A = (n - 1)I - (J - I) = nI - J.$"),
                    para(r"Since $J\mathbf{1} = n\mathbf{1}$ and $Jv = 0$ for every $v \perp \mathbf{1}$ (an $(n-1)$-dimensional subspace), the eigenvalues of $L$ are $\lambda_{1} = 0$ (multiplicity $1$) and $\lambda_{2} = \cdots = \lambda_{n} = n$ (multiplicity $n - 1$)."),
                    para(r"By Kirchhoff's Matrix-Tree Theorem, the number of spanning trees is $\tau(G) = \frac{1}{n}\prod_{k=2}^{n} \lambda_{k} = \frac{1}{n} n^{n-1} = n^{n-2}$."),
                ]),
            *ex("25.2", "Non-Planarity of $K_{3,3}$ via Bipartite Euler Bound",
                r"Prove that the complete bipartite utility graph $K_{3,3}$ is non-planar.",
                [
                    sol(r"$K_{3,3}$ has $V = 6$ vertices, $E = 9$ edges, and no triangles (every cycle in a bipartite graph has length $\geq 4$)."),
                    para(r"If $K_{3,3}$ were planar, every face boundary would use at least $4$ edges, so $4F \leq 2E \implies F \leq E/2$. Substituting into Euler's formula $V - E + F = 2$ forces $E \leq 2V - 4$. For $V = 6$, this requires $E \leq 8$, contradicting $E = 9$. Hence $K_{3,3}$ is non-planar."),
                ]),
            *ex("25.3", "Probabilistic Lower Bound on Ramsey Numbers (Erdős 1947)",
                r"Prove that $R(k, k) > 2^{k/2}$ for all $k \geq 3$ using the probabilistic method.",
                [
                    sol(r"Color each of the $\binom{n}{2}$ edges of $K_{n}$ independently red or blue with probability $\frac{1}{2}$. For any fixed $k$-subset $S$ of vertices, the probability that $S$ is monochromatic is $2 \cdot 2^{-\binom{k}{2}} = 2^{1 - \binom{k}{2}}$."),
                    para(r"By the union bound, the probability that at least one monochromatic $K_{k}$ exists is at most $\binom{n}{k} 2^{1 - \binom{k}{2}} < \frac{n^{k}}{k!} 2^{1 - k(k-1)/2}$. When $n \leq 2^{k/2}$, this upper bound is strictly less than $1$ for $k \geq 3$, proving a coloring with no monochromatic $K_{k}$ must exist!"),
                ]),
        ],
    }

    s4 = {
        "num": "25.4",
        "title": "Chapter 25 Graded Practice Problems (25.1 – 25.8)",
        "blocks": [
            *thm(
                "25.1",
                "Euler's Polyhedral Formula, Max-Flow Min-Cut & Spectral Connectivity",
                [
                    para(r"1. Euler's Formula: Every connected planar graph with $V$ vertices, $E$ edges, and $F$ faces satisfies $V - E + F = 2$."),
                    para(r"2. Max-Flow Min-Cut (Ford–Fulkerson): In any capacitated $s\text{–}t$ network, $\max_{f} |f| = \min_{(S,T)} c(S, T)$."),
                    para(r"3. Spectral Connectivity: $\lambda_{2}(L) > 0$ if and only if $G$ is connected."),
                ],
                "Edge-Induction, Residual-Cut Saturation & Nullspace of $L$",
                r"1. Induct on $E$. If $G$ is a tree, $E = V - 1$ and $F = 1$, so $V - (V - 1) + 1 = 2$. Otherwise delete a cycle edge: $V$ is unchanged, $E$ drops by $1$, and two adjacent faces merge so $F$ drops by $1$, preserving $V - E + F = 2$. "
                r"2. Weak duality $|f| = f(S, T) - f(T, S) \leq c(S, T)$ holds for every flow $f$ and cut $(S, T)$. When $f^{*}$ admits no augmenting $s \to t$ path in the residual network $G_{f^{*}}$, let $S$ be the vertices reachable from $s$ in $G_{f^{*}}$ and $T = V \setminus S$. Then every $S \to T$ edge is saturated ($f(u, v) = c(u, v)$) and every $T \to S$ edge carries $0$ flow, yielding $|f^{*}| = c(S, T)$. "
                r"3. Since $x^{\top}Lx = \sum_{(i,j)\in E}(x_{i}-x_{j})^{2}$, $Lx = 0 \iff x$ is constant on every connected component. Thus $\dim\ker(L)$ equals the number of connected components, so $\lambda_{2} > 0 \iff G$ is connected.$\quad\blacksquare$",
            ),
            tier("Tier 1: Handshaking, Trees & Logic (25.1 – 25.2)"),
            *prob("25.1", "Odd-Degree Vertices Come in Pairs",
                  r"Prove that in any finite graph $G = (V, E)$, the number of vertices of odd degree is even.",
                  r"By the Handshaking Lemma, $\sum_{v \in V_{\mathrm{even}}} \deg(v) + \sum_{v \in V_{\mathrm{odd}}} \deg(v) = 2|E|$ is even. Since the first sum is even, the second sum of odd integers must be even, which forces $|V_{\mathrm{odd}}|$ to be even."),
            *prob("25.2", r"Every Tree with $n \geq 2$ Has At Least Two Leaves",
                  r"Prove that any tree on $n \geq 2$ vertices has at least two vertices of degree $1$.",
                  r"Take a longest simple path $v_{0} - v_{1} - \cdots - v_{k}$ in the tree. Neither endpoint $v_{0}$ nor $v_{k}$ can have any neighbor outside the path (else the path could be extended), nor a second neighbor on the path (else a cycle would be created). Hence $\deg(v_{0}) = \deg(v_{k}) = 1$."),
            tier("Tier 2: Planarity, Coloring & Matchings (25.3 – 25.5)"),
            *prob("25.3", "Every Planar Graph Is $6$-Colorable",
                  r"Use Euler's bound $E \leq 3V - 6$ to prove by induction that every simple planar graph has chromatic number $\chi(G) \leq 6$.",
                  r"The average degree is $\frac{2E}{V} \leq \frac{6V - 12}{V} < 6$, so every planar graph contains a vertex $v$ with $\deg(v) \leq 5$. Remove $v$, $6$-color the smaller planar graph $G - v$ by induction, and assign $v$ whichever of the $6$ colors is unused by its at most $5$ neighbors."),
            *prob("25.4", "Hall's Marriage Condition on $k$-Regular Bipartite Graphs",
                  r"Prove that every $k$-regular bipartite graph ($k \geq 1$) has a perfect matching.",
                  r"Let the bipartition be $(A, B)$. Counting edges gives $k|A| = |E| = k|B| \implies |A| = |B|$. For any subset $S \subseteq A$, there are $k|S|$ edges leaving $S$, all landing in its neighborhood $N(S) \subseteq B$. Because each vertex in $N(S)$ receives at most $k$ edges, $k|S| \leq k|N(S)| \implies |N(S)| \geq |S|$. By Hall's Marriage Theorem, a perfect matching exists."),
            *prob("25.5", "Proving $R(3, 3) = 6$",
                  r"Prove that $R(3, 3) = 6$: any red/blue coloring of $K_{6}$ has a monochromatic triangle, while $K_{5}$ does not.",
                  r"In $K_{6}$, pick any vertex $v$ (degree $5$). By the Pigeonhole Principle, at least $3$ incident edges share one color, say red, connecting $v$ to $\{a, b, c\}$. If any edge among $\{a, b, c\}$ is red, it forms a red triangle with $v$; otherwise all three edges among $\{a, b, c\}$ are blue, forming a blue triangle! For $K_{5}$, coloring the outer $5$-cycle red and the inner $5$-star blue avoids all monochromatic triangles, so $R(3, 3) = 6$."),
            tier("Tier 3 & 4: Spectral Graph Theory & Flows (25.6 – 25.8)"),
            *prob("25.6", "Normalized Laplacian Eigenvalue Bounds",
                  r"For $L_{\mathrm{sym}} = D^{-1/2}LD^{-1/2} = I - D^{-1/2}AD^{-1/2}$, prove that all eigenvalues lie in $[0, 2]$, with $\lambda_{\max} = 2$ iff a connected component is bipartite.",
                  r"Setting $y = D^{-1/2}x$ gives $\frac{y^{\top}L_{\mathrm{sym}}y}{y^{\top}y} = \frac{\sum_{(i,j)\in E}(x_{i} - x_{j})^{2}}{\sum_{i} d_{i} x_{i}^{2}}$. Clearly this is $\geq 0$. Using $(x_{i} - x_{j})^{2} \leq 2(x_{i}^{2} + x_{j}^{2})$ yields $\sum_{(i,j)\in E}(x_{i}-x_{j})^{2} \leq 2\sum_{i} d_{i}x_{i}^{2}$, so $\lambda_{\max} \leq 2$, with equality iff $x_{i} = -x_{j}$ across every edge (possible iff the component is bipartite)."),
            *prob("25.7", "König's Theorem from Max-Flow Min-Cut",
                  r"Show how the maximum matching size equals the minimum vertex cover size in any bipartite graph $G = (A \cup B, E)$.",
                  r"Direct all edges from $A$ to $B$ with capacity $\infty$, add source $s$ with unit-capacity edges to all $a \in A$, and sink $t$ with unit-capacity edges from all $b \in B$. Integer flows correspond bijectively to matchings. Any finite-capacity $s\text{–}t$ cut $(S, T)$ cannot cross an $\infty$-capacity edge from $A \cap S$ to $B \cap T$, meaning $(A \cap T) \cup (B \cap S)$ is a vertex cover of size $c(S, T)$. Max-Flow Min-Cut immediately gives $\nu(G) = \tau(G)$."),
            *prob("25.8", "Graph Convolutional Network (GCN) Spectral Smoothing",
                  r"Explain why repeated application of $\tilde{A} = D^{-1/2}AD^{-1/2}$ in deep GCNs causes over-smoothing and relate its convergence rate to the spectral gap $1 - |\lambda_{2}(\tilde{A})|$.",
                  r"For a connected non-bipartite graph, $\tilde{A}$ has top eigenvalue $1$ with eigenvector $u_{1} = D^{1/2}\mathbf{1}/\|D^{1/2}\mathbf{1}\|$ and all remaining eigenvalues strictly inside $(-1, 1)$. Expanding initial features $H^{(0)} = \sum_{k} c_{k} u_{k}$ gives $\tilde{A}^{L} H^{(0)} = c_{1} u_{1} + \sum_{k \geq 2} \lambda_{k}^{L} c_{k} u_{k}$, so non-constant signal components decay exponentially at rate $O(|\lambda_{2}|^{L})$, collapsing all node embeddings onto a 1D subspace unless residual connections are added."),
        ],
    }

    return make_chapter(
        25,
        "Graph Theory, Network Flows & Discrete Structures",
        "Why Graphs, Spectral Laplacians & Combinatorial Optimization Power Networks, Algorithms & GNNs",
        r"Discrete structures formalize finite connectivity, logic, routing, and relational data. We cover trees, Eulerian tours, planar bounds, Ramsey theory, Ford–Fulkerson Max-Flow Min-Cut duality, and spectral Graph Laplacians $L = D - A$ linking algebraic connectivity directly to spectral clustering and Graph Neural Networks.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 26 — REAL ANALYSIS, METRIC SPACES & FUNCTIONAL ANALYSIS
# =========================================================================

def ch26():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"Metric Space $(X, d)$",
             r"Set with a distance function obeying positivity, symmetry, and triangle inequality $d(x, z) \leq d(x, y) + d(y, z)$.",
             r"Complete metric space: every Cauchy sequence converges to a limit inside $X$ ($\mathbb{R}$ is complete; $\mathbb{Q}$ is not)."],
            [r"$L^{p}(\mu)$ Space",
             r"Banach space of measurable functions with finite norm $\|f\|_{p} = \left(\int |f|^{p}\,d\mu\right)^{1/p} < \infty$.",
             r"$L^{2}([0, 2\pi])$ is a Hilbert space where Fourier sinusoids form an orthonormal basis."],
            [r"Hilbert $\mathcal{H}$",
             r"Complete inner-product space supporting orthogonal projections, Cauchy–Schwarz, and Parseval's identity.",
             r"RKHS (Reproducing Kernel Hilbert Space) underlies Support Vector Machines and Gaussian Processes."],
            [r"Operator Norm $\|T\|$",
             r"Maximum stretch factor $\sup_{\|x\|=1}\|Tx\|$ of a bounded linear operator $T: X \to Y$.",
             r"For a matrix $A \in \mathbb{R}^{m\times n}$, $\|A\|_{2 \to 2} = \sigma_{\max}(A)$."],
        ],
    )

    s1 = {
        "num": "26.1",
        "title": "Metric Spaces, Completeness, Compactness & Contraction Mapping",
        "blocks": [
            para(r"Real analysis replaces hand-waving calculus with exact $\varepsilon\text{–}\delta$ and topological guarantees on a metric space $(X, d)$. A subset $K \subseteq X$ is compact if every open cover has a finite subcover (equivalently, every sequence in $K$ has a convergent subsequence in $K$). In $\mathbb{R}^{n}$, the Heine–Borel Theorem characterizes compact sets precisely as closed and bounded sets, guaranteeing the Extreme Value Theorem for every continuous $f: K \to \mathbb{R}$."),
            para(r"A map $T: X \to X$ on a complete metric space is a contraction if $d(Tx, Ty) \leq \gamma\,d(x, y)$ for some $\gamma \in [0, 1)$. Banach's Fixed-Point Theorem guarantees a unique fixed point $x^{*} = T(x^{*})$ with geometric convergence $d(x_{k}, x^{*}) \leq \frac{\gamma^{k}}{1 - \gamma} d(x_{1}, x_{0})$ — proving Picard–Lindelöf ODE existence, Bellman value-iteration convergence (Ch. 20), and Newton–Kantorovich root convergence in one stroke."),
        ],
    }

    s2 = {
        "num": "26.2",
        "title": "Lebesgue Integration, Banach & Hilbert Spaces & Spectral Operators",
        "blocks": [
            para(r"Riemann integration breaks on wildly discontinuous limits (such as indicator functions of $\mathbb{Q}$). Lebesgue integration partitions the range instead of the domain, yielding three master limit-interchange theorems: Monotone Convergence (MCT), Fatou's Lemma, and the Dominated Convergence Theorem (DCT): if $f_{n} \to f$ pointwise a.e. and $|f_{n}| \leq g \in L^{1}(\mu)$, then $\lim_{n\to\infty}\int f_{n}\,d\mu = \int f\,d\mu$."),
            para(r"Banach & Hilbert Spaces: By Hölder's inequality $\int |fg|\,d\mu \leq \|f\|_{p}\|g\|_{q}$ ($\frac{1}{p} + \frac{1}{q} = 1$) and Minkowski's triangle inequality, $L^{p}(\mu)$ ($1 \leq p \leq \infty$) is a complete normed vector space (Banach space). When $p = 2$, the inner product $\langle f, g \rangle = \int f\bar{g}\,d\mu$ satisfies the Parallelogram Law $\|f+g\|^{2} + \|f-g\|^{2} = 2\|f\|^{2} + 2\|g\|^{2}$, making $L^{2}$ a Hilbert space."),
            display(r"$\text{Riesz Representation: } \forall\,\ell \in \mathcal{H}^{*},\;\exists!\,y \in \mathcal{H} \text{ such that } \ell(x) = \langle x, y \rangle,\; \|\ell\| = \|y\|.$"),
            para(r"For compact self-adjoint operators $T$ on $\mathcal{H}$ (such as integral kernel operators $(Tf)(x) = \int k(x, y)f(y)\,dy$ in Mercer's Theorem), the infinite-dimensional Spectral Theorem produces an orthonormal eigenbasis $\{e_{n}\}$ with real eigenvalues $\lambda_{n} \to 0$."),
        ],
    }

    s3 = {
        "num": "26.3",
        "title": "Chapter 26 Worked Examples (26.1 – 26.3)",
        "blocks": [
            *ex("26.1", "Uniform vs. Pointwise Convergence on $[0, 1]$",
                r"Analyze the sequence $f_{n}(x) = x^{n}$ on $[0, 1]$ and explain why the pointwise limit fails to be continuous.",
                [
                    sol(r"For $0 \leq x < 1$, $\lim_{n\to\infty} x^{n} = 0$, while at $x = 1$, $1^{n} = 1$. Thus the pointwise limit is $f(x) = \mathbf{1}_{\{1\}}(x)$, which is discontinuous at $x = 1$."),
                    para(r"Because a uniform limit of continuous functions must be continuous, convergence cannot be uniform on $[0, 1]$. Indeed, $\sup_{x \in [0, 1)} |x^{n} - 0| = 1 \not\to 0$. On any compact subinterval $[0, r]$ with $r < 1$, however, $\sup_{x \in [0, r]} |x^{n}| = r^{n} \to 0$, so convergence IS uniform."),
                ]),
            *ex("26.2", "Applying Dominated Convergence to an Improper Parameter Integral",
                r"Evaluate $\lim_{n\to\infty} \int_{0}^{\infty} \frac{\sin(x/n)}{x(1 + x^{2})}\,dx$ rigorously.",
                [
                    sol(r"Let $f_{n}(x) = \frac{\sin(x/n)}{x(1 + x^{2})}$. For every $x > 0$, $\lim_{n\to\infty} f_{n}(x) = 0$. Using $|\sin u| \leq |u|$ gives the uniform $L^{1}$ dominating bound:"),
                    display(r"$|f_{n}(x)| \leq \frac{x/n}{x(1 + x^{2})} \leq \frac{1}{1 + x^{2}} =: g(x), \qquad \int_{0}^{\infty} g(x)\,dx = \frac{\pi}{2} < \infty.$"),
                    para(r"By the Dominated Convergence Theorem, the limit passes inside the integral, yielding $\int_{0}^{\infty} 0\,dx = 0$."),
                ]),
            *ex("26.3", "Orthogonal Projection onto a Closed Subspace in $L^{2}([-1, 1])$",
                r"Find the best linear approximation $p(x) = a + bx$ to $f(x) = x^{3}$ in $L^{2}([-1, 1])$.",
                [
                    sol(r"In $L^{2}([-1, 1])$ with $\langle u, v \rangle = \int_{-1}^{1} u(x)v(x)\,dx$, the basis $\{1, x\}$ is already orthogonal ($\langle 1, x \rangle = 0$) with $\|1\|^{2} = 2$ and $\|x\|^{2} = \frac{2}{3}$."),
                    display(r"$a = \frac{\langle x^{3}, 1 \rangle}{\|1\|^{2}} = 0, \qquad b = \frac{\langle x^{3}, x \rangle}{\|x\|^{2}} = \frac{\int_{-1}^{1} x^{4}\,dx}{2/3} = \frac{2/5}{2/3} = \frac{3}{5} \implies p^{*}(x) = \frac{3}{5}x.$"),
                ]),
        ],
    }

    s4 = {
        "num": "26.4",
        "title": "Chapter 26 Graded Practice Problems (26.1 – 26.8)",
        "blocks": [
            *thm(
                "26.1",
                "Banach Fixed-Point Theorem, Dominated Convergence & Riesz Representation",
                [
                    para(r"1. Banach Contraction Principle: Every $\gamma$-contraction $T$ on a non-empty complete metric space $(X, d)$ has a unique fixed point $x^{*} \in X$, and $x_{k+1} = T(x_{k})$ converges to $x^{*}$ from any $x_{0} \in X$."),
                    para(r"2. Hilbert Projection & Riesz Representation: For every closed convex subset $C \subseteq \mathcal{H}$ and $x \in \mathcal{H}$, there is a unique closest point $\Pi_{C}(x) \in C$, and every continuous linear functional $\ell \in \mathcal{H}^{*}$ has the form $\ell(x) = \langle x, y \rangle$."),
                ],
                "Geometric Cauchy Telescoping & Parallelogram Minimization",
                r"1. Inductively $d(x_{k+1}, x_{k}) \leq \gamma^{k} d(x_{1}, x_{0})$. For $m > n$, the triangle inequality gives $d(x_{m}, x_{n}) \leq \sum_{k=n}^{m-1} \gamma^{k} d(x_{1}, x_{0}) \leq \frac{\gamma^{n}}{1-\gamma} d(x_{1}, x_{0}) \to 0$, so $(x_{n})$ is Cauchy and converges to $x^{*} \in X$ by completeness. Continuity yields $T(x^{*}) = \lim T(x_{n}) = x^{*}$. Uniqueness follows from $d(x^{*}, y^{*}) = d(Tx^{*}, Ty^{*}) \leq \gamma\,d(x^{*}, y^{*}) \implies d(x^{*}, y^{*}) = 0$. "
                r"2. For $\ell \neq 0$, $M = \ker\ell$ is a proper closed subspace, so pick $z \notin M$ and let $w = z - \Pi_{M}(z) \perp M$ ($w \neq 0$). Setting $y = \frac{\overline{\ell(w)}}{\|w\|^{2}} w$, every $x \in \mathcal{H}$ decomposes as $x = \left(x - \frac{\ell(x)}{\ell(w)}w\right) + \frac{\ell(x)}{\ell(w)}w \in M \oplus \mathbb{C}w$, giving $\langle x, y \rangle = \ell(x).\quad\blacksquare$",
            ),
            tier("Tier 1: Metric Completeness & Compactness (26.1 – 26.2)"),
            *prob("26.1", "Completeness Failure in $(\\mathbb{Q}, |\\cdot|)$",
                  r"Exhibit a Cauchy sequence in $\mathbb{Q}$ that fails to converge in $\mathbb{Q}$.",
                  r"Define Newton's recursion $x_{0} = 1$, $x_{n+1} = \frac{1}{2}\left(x_{n} + \frac{2}{x_{n}}\right) \in \mathbb{Q}$. Then $x_{n}$ converges in $\mathbb{R}$ to $\sqrt{2}$, so it is Cauchy under $|\cdot|$, yet $\sqrt{2} \notin \mathbb{Q}$ — proving $\mathbb{Q}$ is incomplete."),
            *prob("26.2", "Heine–Borel Failure in Infinite Dimensions",
                  r"Prove that the closed unit ball $B = \{x \in \ell^{2} : \|x\|_{2} \leq 1\}$ is closed and bounded yet NOT compact.",
                  r"Consider the standard orthonormal basis sequence $e_{1}, e_{2}, \ldots \in B$. For any $m \neq n$, $\|e_{m} - e_{n}\|_{2} = \sqrt{2}$, so no subsequence can be Cauchy, let alone convergent. Thus $B$ is not sequentially compact (Riesz's Lemma)."),
            tier("Tier 2: Measure Theory & $L^{p}$ Inequalities (26.3 – 26.5)"),
            *prob("26.3", "Lebesgue Integral of the Dirichlet Function",
                  r"Compute the Lebesgue integral $\int_{[0, 1]} \mathbf{1}_{\mathbb{Q}}(x)\,dx$ and explain why it is not Riemann integrable.",
                  r"Because $\mathbb{Q} \cap [0, 1]$ is countable, its Lebesgue measure is $m(\mathbb{Q} \cap [0, 1]) = \sum_{q} 0 = 0$, so $\int_{[0, 1]} \mathbf{1}_{\mathbb{Q}}\,dm = 1 \cdot 0 = 0$. Every Riemann upper sum equals $1$ while every lower sum equals $0$, so the Riemann integral fails to exist."),
            *prob("26.4", "Proof of Hölder's Inequality from Young's Inequality",
                  r"Prove $\int |fg|\,d\mu \leq \|f\|_{p}\|g\|_{q}$ for $1 < p, q < \infty$ with $\frac{1}{p} + \frac{1}{q} = 1$.",
                  r"If $\|f\|_{p} = 0$ or $\|g\|_{q} = 0$, both sides are $0$. Otherwise normalize $\tilde{f} = |f|/\|f\|_{p}$ and $\tilde{g} = |g|/\|g\|_{q}$. By Young's inequality (Ch. 11), $\tilde{f}\tilde{g} \leq \frac{1}{p}\tilde{f}^{p} + \frac{1}{q}\tilde{g}^{q}$. Integrating both sides gives $\frac{1}{\|f\|_{p}\|g\|_{q}}\int |fg|\,d\mu \leq \frac{1}{p}(1) + \frac{1}{q}(1) = 1$."),
            *prob("26.5", "Why $L^{1}([0,1])$ Is Not a Hilbert Space",
                  r"Show that $\|\cdot\|_{1}$ on $L^{1}([0, 1])$ cannot arise from any inner product.",
                  r"Every inner-product norm satisfies the Parallelogram Law $\|f+g\|^{2} + \|f-g\|^{2} = 2\|f\|^{2} + 2\|g\|^{2}$. Choose $f = \mathbf{1}_{[0, 1/2]}$ and $g = \mathbf{1}_{(1/2, 1]}$. Then $\|f\|_{1} = \|g\|_{1} = \frac{1}{2}$ and $\|f+g\|_{1} = \|f-g\|_{1} = 1$, giving LHS $= 1^{2} + 1^{2} = 2 \neq 2(\frac{1}{4}) + 2(\frac{1}{4}) = 1 =$ RHS."),
            tier("Tier 3 & 4: Functional Operators, Sobolev Spaces & RKHS (26.6 – 26.8)"),
            *prob("26.6", "Operator Norm of the Volterra Integration Operator",
                  r"On $C([0, 1])$ with supremum norm $\|f\|_{\infty}$, compute the operator norm of $(Vf)(x) = \int_{0}^{x} f(t)\,dt$.",
                  r"For all $x \in [0, 1]$, $|(Vf)(x)| \leq \int_{0}^{x} \|f\|_{\infty}\,dt = x\|f\|_{\infty} \leq \|f\|_{\infty}$, so $\|V\|_{\mathrm{op}} \leq 1$. Testing $f \equiv 1$ gives $(V1)(x) = x$ with $\|V1\|_{\infty} = 1 = \|1\|_{\infty}$, hence $\|V\|_{\mathrm{op}} = 1$."),
            *prob("26.7", "Picard–Lindelöf ODE Existence via Banach Contraction",
                  r"Explain how $y'(t) = F(t, y)$, $y(0) = y_{0}$ with $L$-Lipschitz $F$ is solved by a contraction mapping on $C([0, \delta])$. ",
                  r"Rewrite the ODE as the integral fixed-point equation $(Ty)(t) = y_{0} + \int_{0}^{t} F(s, y(s))\,ds$. Then $\|Ty - Tz\|_{\infty} \leq \int_{0}^{\delta} L\|y - z\|_{\infty}\,ds = (L\delta)\|y - z\|_{\infty}$. Picking $\delta < 1/L$ makes $T$ a contraction on the complete Banach space $(C([0, \delta]), \|\cdot\|_{\infty})$, guaranteeing a unique local solution."),
            *prob("26.8", "Representer Theorem in an RKHS $\\mathcal{H}_{k}$",
                  r"Prove that the minimizer of $\sum_{i=1}^{n} \ell(f(x_{i}), y_{i}) + \lambda \|f\|_{\mathcal{H}_{k}}^{2}$ ($\lambda > 0$) always lies in $\operatorname{span}\{k(\cdot, x_{1}), \ldots, k(\cdot, x_{n})\}$.",
                  r"Decompose any $f \in \mathcal{H}_{k}$ as $f = f_{\parallel} + f_{\perp}$ where $f_{\parallel} \in V = \operatorname{span}\{k(\cdot, x_{i})\}$ and $f_{\perp} \perp V$. By the reproducing property, $f(x_{i}) = \langle f, k(\cdot, x_{i}) \rangle = \langle f_{\parallel}, k(\cdot, x_{i}) \rangle = f_{\parallel}(x_{i})$, so the empirical loss ignores $f_{\perp}$, while Pythagoras gives $\|f\|^{2} = \|f_{\parallel}\|^{2} + \|f_{\perp}\|^{2}$. Setting $f_{\perp} = 0$ strictly lowers the objective whenever $f_{\perp} \neq 0$."),
        ],
    }

    return make_chapter(
        26,
        "Real Analysis, Metric Spaces & Functional Analysis",
        "Why Completeness, Compactness, Lebesgue Measure & Hilbert Spaces Ground Modern Analysis",
        r"Real and functional analysis upgrade finite-dimensional calculus into infinite-dimensional function spaces. We establish metric completeness, Heine–Borel compactness, Banach's Contraction Principle, Lebesgue's Dominated Convergence Theorem, $L^{p}$ Banach spaces, Riesz Representation, and Reproducing Kernel Hilbert Spaces.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 27 — COMPLEX ANALYSIS, CONTOUR INTEGRATION & CONFORMAL MAPPING (+ FIG 14)
# =========================================================================

def ch27():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"Holomorphic $f'(z)$",
             r"Complex-differentiable in an open neighborhood; remarkably implies $f$ is infinitely differentiable and analytic!",
             r"$f(z) = z^{2}$ and $e^{z}$ are entire; $f(z) = \bar{z}$ is nowhere complex-differentiable."],
            [r"Cauchy–Riemann",
             r"Partial-derivative lock $u_{x} = v_{y}$ and $u_{y} = -v_{x}$ guaranteeing $f = u + iv$ is locally angle-preserving.",
             r"Both $u$ and $v$ automatically solve Laplace's equation $\Delta u = \Delta v = 0$ (harmonic)."],
            [r"$\operatorname{Res}(f, z_{0})$",
             r"Coefficient $a_{-1}$ of $(z - z_{0})^{-1}$ in the Laurent series around a pole $z_{0}$.",
             r"For a simple pole, $\operatorname{Res}(f, z_{0}) = \lim_{z \to z_{0}}(z - z_{0})f(z)$."],
            [r"Conformal Map",
             r"Holomorphic bijection with $f'(z) \neq 0$ preserving oriented angles everywhere.",
             r"Joukowsky map $w = z + 1/z$ maps circles to airfoils; Möbius maps $z \mapsto \frac{az+b}{cz+d}$ preserve circles/lines."],
        ],
    )

    s1 = {
        "num": "27.1",
        "title": "Holomorphic Functions, Cauchy–Riemann Equations & Harmonicity",
        "blocks": [
            para(r"Complex differentiability $f'(z_{0}) = \lim_{h \to 0} \frac{f(z_{0}+h) - f(z_{0})}{h}$ requires the limit to agree along every direction in $\mathbb{C}$ (real $h = \Delta x$ and imaginary $h = i\Delta y$). Writing $f(x + iy) = u(x, y) + iv(x, y)$ forces the Cauchy–Riemann equations:"),
            display(r"$\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}.$"),
            para(r"Differentiating a second time immediately yields $u_{xx} + u_{yy} = v_{yx} - v_{xy} = 0$: the real and imaginary parts of every holomorphic function are automatically harmonic functions solving 2D Laplace's equation!"),
        ],
    }

    s2 = {
        "num": "27.2",
        "title": "Cauchy's Integral Formula, Laurent Series, Residues & Conformal Maps",
        "blocks": [
            para(r"Cauchy's Integral Theorem states that if $f$ is holomorphic inside and on a simple closed contour $\gamma$, then $\oint_{\gamma} f(z)\,dz = 0$. From this flows Cauchy's Integral Formula — the value of $f$ (and every derivative $f^{(n)}$) inside $\gamma$ is completely determined by its boundary values:"),
            display(r"$f^{(n)}(z_{0}) = \frac{n!}{2\pi i}\oint_{\gamma} \frac{f(z)}{(z - z_{0})^{n+1}}\,dz.$"),
            para(r"Immediate consequences include Liouville's Theorem (every bounded entire function is constant — giving a 3-line proof of the Fundamental Theorem of Algebra), analyticity (every holomorphic function equals its Taylor series), and Cauchy's Residue Theorem: for isolated singularities $z_{1}, \ldots, z_{m}$ inside $\gamma$,"),
            display(r"$\oint_{\gamma} f(z)\,dz = 2\pi i \sum_{k=1}^{m} \operatorname{Res}(f, z_{k}).$"),
            figure(
                14,
                "assets/img/figures/fig-14-ch27.png",
                r"Figure 14: (14A) Upper-Half Semicircular Cauchy Contour Enclosing Poles $z_{1} = i$ and $z_{2} = 2i$; (14B) Modulus Surface $|1/(z^{2}+1)|$ Exhibiting Simple-Pole Singularities at $\pm i$; (14C) Conformal Joukowsky Transformation $w = z + 1/z$ Mapping an Offset Circle to an Aerodynamic Airfoil.",
            ),
            para(r"In quantitative finance and signal processing, Residue Calculus evaluates difficult real Fourier integrals, Laplace transforms, and Carr–Madan / Heston characteristic-function option-pricing integrals (Ch. 21) in closed form."),
        ],
    }

    s3 = {
        "num": "27.3",
        "title": "Chapter 27 Worked Examples (27.1 – 27.3)",
        "blocks": [
            *ex("27.1", "Evaluating a Real Integral via the Residue Theorem",
                r"Compute $I = \int_{-\infty}^{\infty} \frac{dx}{(x^{2} + 1)(x^{2} + 4)}$ using an upper-half semicircular contour.",
                [
                    sol(r"Set $f(z) = \frac{1}{(z^{2}+1)(z^{2}+4)}$, whose poles in the upper half-plane $\operatorname{Im}(z) > 0$ are simple poles at $z_{1} = i$ and $z_{2} = 2i$. On the semicircle $\Gamma_{R}$ of radius $R$, $|f(z)| = O(R^{-4})$, so $\left|\int_{\Gamma_{R}} f(z)\,dz\right| \leq \pi R \cdot O(R^{-4}) \to 0$."),
                    display(r"$\operatorname{Res}(f, i) = \frac{1}{(2i)(3)} = \frac{1}{6i}, \qquad \operatorname{Res}(f, 2i) = \frac{1}{(-3)(4i)} = -\frac{1}{12i}.$"),
                    para(r"By the Residue Theorem, $I = 2\pi i\left(\frac{1}{6i} - \frac{1}{12i}\right) = 2\pi\left(\frac{1}{12}\right) = \frac{\pi}{6}$."),
                ]),
            *ex("27.2", "Fourier Transform of the Cauchy / Lorentzian Density via Jordan's Lemma",
                r"Prove that for any $\omega \in \mathbb{R}$, $\int_{-\infty}^{\infty} \frac{e^{i\omega x}}{1 + x^{2}}\,dx = \pi e^{-|\omega|}$.",
                [
                    sol(r"For $\omega \geq 0$, close the contour in the upper half-plane where $|e^{i\omega z}| = e^{-\omega y} \leq 1$ (Jordan's Lemma kills the arc integral as $R \to \infty$). The sole enclosed pole is $z = i$ with residue $\frac{e^{i\omega(i)}}{2i} = \frac{e^{-\omega}}{2i}$, giving $2\pi i \cdot \frac{e^{-\omega}}{2i} = \pi e^{-\omega}$."),
                    para(r"For $\omega < 0$, close in the lower half-plane (clockwise orientation, factor $-2\pi i$) around $z = -i$, yielding $(-2\pi i)\frac{e^{\omega}}{-2i} = \pi e^{\omega} = \pi e^{-|\omega|}$. Dividing by $\pi$ proves the characteristic function of a standard Cauchy random variable is $\phi_{X}(\omega) = e^{-|\omega|}$!"),
                ]),
            *ex("27.3", "Möbius Cayley Map from the Upper Half-Plane to the Unit Disk",
                r"Show that $w = T(z) = \frac{z - i}{z + i}$ maps the upper half-plane $\mathbb{H} = \{\operatorname{Im}(z) > 0\}$ conformally onto the open unit disk $\mathbb{D} = \{|w| < 1\}$.",
                [
                    sol(r"For any $z = x + iy$, compare distances to $i$ and $-i$:"),
                    display(r"$|T(z)|^{2} = \frac{x^{2} + (y - 1)^{2}}{x^{2} + (y + 1)^{2}} < 1 \iff (y - 1)^{2} < (y + 1)^{2} \iff -2y < 2y \iff y > 0.$"),
                    para(r"Since $T'(z) = \frac{2i}{(z+i)^{2}} \neq 0$ on $\mathbb{H}$ and $T^{-1}(w) = i\frac{1+w}{1-w}$ is holomorphic on $\mathbb{D}$, $T$ is a conformal bijection $\mathbb{H} \to \mathbb{D}$ mapping $\mathbb{R}$ onto the unit circle $\partial\mathbb{D}$."),
                ]),
        ],
    }

    s4 = {
        "num": "27.4",
        "title": "Chapter 27 Graded Practice Problems (27.1 – 27.8)",
        "blocks": [
            *thm(
                "27.1",
                "Cauchy's Integral Formula, Liouville's Theorem & The Residue Theorem",
                [
                    para(r"1. Cauchy's Integral Formula: For holomorphic $f$ on a simply connected domain containing $\gamma$ and $z_{0}$ inside $\gamma$, $f(z_{0}) = \frac{1}{2\pi i}\oint_{\gamma} \frac{f(z)}{z - z_{0}}\,dz$."),
                    para(r"2. Liouville's Theorem: Any bounded entire function $f: \mathbb{C} \to \mathbb{C}$ is constant."),
                    para(r"3. Residue Theorem: $\oint_{\gamma} f(z)\,dz = 2\pi i \sum_{k} \operatorname{Res}(f, z_{k})$."),
                ],
                "Deformation to Small Circles & Cauchy Derivative Estimate",
                r"1. Excising a tiny circle $C_{\varepsilon}$ around $z_{0}$ makes $g(z) = \frac{f(z)}{z - z_{0}}$ holomorphic on the annulus between $\gamma$ and $C_{\varepsilon}$, so $\oint_{\gamma} g = \oint_{C_{\varepsilon}} \frac{f(z_{0}) + (f(z) - f(z_{0}))}{z - z_{0}}\,dz = 2\pi i f(z_{0}) + o(1) \to 2\pi i f(z_{0})$ as $\varepsilon \to 0$. "
                r"2. If $|f(z)| \leq M$ everywhere, applying Cauchy's formula for $f'(z_{0})$ on a circle of radius $R$ yields $|f'(z_{0})| \leq \frac{1}{2\pi}\frac{M}{R^{2}}(2\pi R) = \frac{M}{R} \to 0$ as $R \to \infty$. Thus $f' \equiv 0$, forcing $f$ to be constant. "
                r"3. Around each pole $z_{k}$, integrating the Laurent series $\sum_{n=-\infty}^{\infty} a_{n}(z-z_{k})^{n}$ term-by-term vanishes for all $n \neq -1$ and contributes $2\pi i a_{-1} = 2\pi i\operatorname{Res}(f, z_{k})$ for $n = -1.\quad\blacksquare$",
            ),
            tier("Tier 1: Cauchy–Riemann & Harmonic Conjugates (27.1 – 27.2)"),
            *prob("27.1", "Finding a Harmonic Conjugate",
                  r"Verify $u(x, y) = x^{3} - 3xy^{2}$ is harmonic and find its harmonic conjugate $v(x, y)$ with $v(0, 0) = 0$.",
                  r"Compute $u_{xx} + u_{yy} = 6x + (-6x) = 0$, so $u$ is harmonic. By Cauchy–Riemann, $v_{y} = u_{x} = 3x^{2} - 3y^{2} \implies v(x, y) = 3x^{2}y - y^{3} + g(x)$. Then $v_{x} = 6xy + g'(x) = -u_{y} = 6xy \implies g'(x) = 0$, so $v(x, y) = 3x^{2}y - y^{3}$ (indeed $u + iv = z^{3}$)."),
            *prob("27.2", "Non-Holomorphicity of $f(z) = |z|^{2}$",
                  r"Show that $f(z) = |z|^{2} = x^{2} + y^{2}$ is complex-differentiable ONLY at $z = 0$ and nowhere holomorphic.",
                  r"Here $u = x^{2} + y^{2}$, $v = 0$. Cauchy–Riemann requires $2x = 0$ and $2y = 0$, holding solely at $(x, y) = (0, 0)$. Since complex differentiability fails in every punctured neighborhood of $0$, $f$ is nowhere holomorphic."),
            tier("Tier 2: Laurent Expansions & Residues (27.3 – 27.5)"),
            *prob("27.3", "Fundamental Theorem of Algebra via Liouville",
                  r"Prove that every non-constant polynomial $P(z) \in \mathbb{C}[z]$ has at least one root in $\mathbb{C}$.",
                  r"Suppose $P(z) \neq 0$ for all $z \in \mathbb{C}$. Then $f(z) = 1/P(z)$ is entire. Because $|P(z)| \to \infty$ as $|z| \to \infty$, $|f(z)| \to 0$ at infinity, so $f$ is bounded on $\mathbb{C}$. By Liouville's Theorem, $f$ — and hence $P$ — is constant, contradiction."),
            *prob("27.4", "Residue at a Pole of Order $2$",
                  r"Evaluate $\oint_{|z|=2} \frac{e^{z}}{(z - 1)^{2}}\,dz$.",
                  r"The pole $z_{0} = 1$ lies inside $|z| = 2$ with order $2$. By Cauchy's Integral Formula for $n = 1$ (or Taylor expanding $e^{z} = e \cdot e^{z-1} = e(1 + (z-1) + \cdots)$), $\operatorname{Res} = \left.\frac{d}{dz}e^{z}\right|_{z=1} = e$. Thus the integral equals $2\pi i e$."),
            *prob("27.5", "Trigonometric Contour Integral on the Unit Circle",
                  r"Compute $\int_{0}^{2\pi} \frac{d\theta}{5 + 3\cos\theta}$ by setting $z = e^{i\theta}$.",
                  r"Substitute $\cos\theta = \frac{z + z^{-1}}{2}$ and $d\theta = \frac{dz}{iz}$: the integral becomes $\oint_{|z|=1} \frac{dz}{iz\left(5 + \frac{3}{2}(z + z^{-1})\right)} = \frac{2}{i}\oint_{|z|=1} \frac{dz}{3z^{2} + 10z + 3} = \frac{2}{i}\oint_{|z|=1} \frac{dz}{(3z+1)(z+3)}$. Only $z = -1/3$ lies inside $|z| = 1$, with residue $\frac{1}{3(-1/3 + 3)} = \frac{1}{8}$. Hence the integral equals $\frac{2}{i}(2\pi i)\frac{1}{8} = \frac{\pi}{2}$."),
            tier("Tier 3 & 4: Dirichlet Integral, Argument Principle & Stability (27.6 – 27.8)"),
            *prob("27.6", "Dirichlet Sinc Integral $\\int_{0}^{\\infty} \\frac{\\sin x}{x}\\,dx$",
                  r"Evaluate $\int_{0}^{\infty} \frac{\sin x}{x}\,dx = \frac{\pi}{2}$ via an indented semicircular contour around $z = 0$.",
                  r"Integrate $g(z) = \frac{e^{iz}}{z}$ around the indented upper semicircle (large radius $R$, small indentation $\varepsilon$ above $0$). Since $g$ is holomorphic inside, $\int_{-R}^{-\varepsilon} + \int_{\varepsilon}^{R} + \int_{\Gamma_{R}} + \int_{\gamma_{\varepsilon}} = 0$. By Jordan's Lemma $\int_{\Gamma_{R}} \to 0$, and the clockwise half-circle $\gamma_{\varepsilon}$ around the simple pole ($\operatorname{Res} = 1$) contributes $-\pi i$. Taking imaginary parts gives $\int_{-\infty}^{\infty} \frac{\sin x}{x}\,dx = \pi$, so by symmetry $\int_{0}^{\infty} \frac{\sin x}{x}\,dx = \frac{\pi}{2}$."),
            *prob("27.7", "Rouché's Theorem for Zero Localization",
                  r"How many roots does $P(z) = z^{5} + 4z^{2} + 1$ have inside the unit disk $|z| < 1$?",
                  r"On the circle $|z| = 1$, let $f(z) = 4z^{2}$ and $g(z) = z^{5} + 1$. Then $|f(z)| = 4 > 2 \geq |z|^{5} + 1 \geq |g(z)|$ everywhere on $|z| = 1$. By Rouché's Theorem, $f + g = P$ has the exact same number of zeros inside $|z| < 1$ as $f(z) = 4z^{2}$, namely $2$ roots."),
            *prob("27.8", "Nyquist Stability & Argument Principle in Control Theory",
                  r"State the Argument Principle and explain how it underpins the Nyquist criterion for feedback-control stability.",
                  r"For meromorphic $f$ with no zeros or poles on $\gamma$, $\frac{1}{2\pi i}\oint_{\gamma} \frac{f'(z)}{f(z)}\,dz = Z - P$ equals the net winding number of $f(\gamma)$ around $0$. Taking $f(s) = 1 + L(s)$ along the right-half-plane Bromwich contour counts unstable right-half-plane closed-loop poles $Z = N + P$ directly from the number of encirclements $N$ of $-1$ by the open-loop frequency response $L(i\omega)$."),
        ],
    }

    return make_chapter(
        27,
        "Complex Analysis, Contour Integration & Conformal Mapping",
        "Why Holomorphic Rigidity Turns Hard Real Integrals & Harmonic PDEs into One-Line Residue Algebra",
        r"Complex differentiability is extraordinarily stronger than real differentiability: one complex derivative implies infinite differentiability, harmonicity, and global boundary control via Cauchy's Integral Formula. We develop Cauchy–Riemann, Laurent series, Residue Calculus, Rouché's Theorem, and conformal geometry.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 28 — TOPOLOGY, DIFFERENTIAL GEOMETRY & LIE GROUPS (+ FIG 15)
# =========================================================================

def ch28():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"Topology $(X, \tau)$",
             r"Collection of open sets capturing continuity, connectedness, and holes without needing a distance metric.",
             r"A coffee mug and a torus $T^{2} = S^{1} \times S^{1}$ are homeomorphic (both have genus $g = 1$)."],
            [r"Manifold $M$ & $T_{p}M$",
             r"Space that looks locally like $\mathbb{R}^{d}$ via smooth charts; $T_{p}M$ is the local linear tangent vector space at $p$.",
             r"The sphere $S^{2}$ is a 2D smooth manifold; $T_{p}S^{2} = \{v \in \mathbb{R}^{3} : v \cdot p = 0\}$."],
            [r"Metric $g_{ij}$ & Geodesic",
             r"Smoothly varying inner product on each $T_{p}M$; geodesics are locally shortest curves ($\nabla_{\dot{\gamma}}\dot{\gamma} = 0$).",
             r"Great circles are geodesics on $S^{2}$; natural gradient descent uses the Fisher–Rao Riemannian metric!"],
            [r"Lie Group $G$ & $\mathfrak{g}$",
             r"Smooth manifold that is also a group; its tangent space at identity $\mathfrak{g} = T_{I}G$ is its Lie algebra.",
             r"3D rotations $SO(3)$ have skew-symmetric Lie algebra $\mathfrak{so}(3)$ mapped via Rodrigues' $\exp([\omega]_{\times})$."],
        ],
    )

    s1 = {
        "num": "28.1",
        "title": "Point-Set Topology, Homotopy & The Fundamental Group π₁(X)",
        "blocks": [
            para(r"A topology $\tau$ on $X$ specifies open sets closed under arbitrary unions and finite intersections, generalizing continuity: $f: X \to Y$ is continuous iff preimages of open sets are open. Two spaces are homeomorphic if a continuous bijection with continuous inverse connects them. Algebraic topology detects global holes via homotopy equivalence classes of loops based at $x_{0}$, forming the fundamental group $\pi_{1}(X, x_{0})$: $\pi_{1}(\mathbb{R}^{n}) = 0$, $\pi_{1}(S^{1}) \cong \mathbb{Z}$ (winding number), and $\pi_{1}(T^{2}) \cong \mathbb{Z} \times \mathbb{Z}$."),
        ],
    }

    s2 = {
        "num": "28.2",
        "title": "Smooth Manifolds, Stokes' Theorem, Curvature & Matrix Lie Groups",
        "blocks": [
            para(r"On an oriented smooth $n$-manifold $M$ with boundary $\partial M$, exterior differentiation $d$ sends $k$-forms to $(k+1)$-forms with $d^{2} = 0$, unifying the Fundamental Theorem of Calculus, Green's Theorem, classical Stokes' Theorem, and Gauss's Divergence Theorem into one single formula:"),
            display(r"$\int_{M} d\omega = \int_{\partial M} \omega \qquad \text{(Generalized Stokes' Theorem)}.$"),
            para(r"Equipping $M$ with a Riemannian metric $g_{ij}(x)$ defines curve lengths $L(\gamma) = \int \sqrt{g_{ij}\dot{x}^{i}\dot{x}^{j}}\,dt$, Levi–Civita Christoffel symbols $\Gamma^{k}_{ij} = \frac{1}{2}g^{kl}(\partial_{i}g_{jl} + \partial_{j}g_{il} - \partial_{l}g_{ij})$, and geodesic equations $\ddot{x}^{k} + \Gamma^{k}_{ij}\dot{x}^{i}\dot{x}^{j} = 0$. For a closed surface $M$, the Gauss–Bonnet Theorem ties local Gaussian curvature $K$ directly to global topology via the Euler characteristic $\chi(M) = 2 - 2g$:"),
            display(r"$\iint_{M} K\,dA = 2\pi\,\chi(M).$"),
            figure(
                15,
                "assets/img/figures/fig-15-ch28.png",
                r"Figure 15: (15A) Spherical Geodesic Octant Triangle ($K > 0$) Demonstrating Positive Angle Excess $\sum \theta_{i} - \pi = \iint K\,dA = \pi/2$; (15B) Hyperbolic Saddle Surface $z = u^{2} - v^{2}$ with Negative Gaussian Curvature $K(0,0) = -4$; (15C) Matrix Lie Group $SO(2)$ and the Exponential Map $\exp: \mathfrak{so}(2) \to SO(2)$ Wrapping Tangent Vectors onto the Circle.",
            ),
            para(r"Matrix Lie Groups ($SO(n), SE(3), SU(2)$) power robotics, 3D vision, physics, and geometric deep learning: tangent velocities $X \in \mathfrak{g} = T_{I}G$ map back onto the curved group manifold via the matrix exponential $\exp(X) = \sum_{k=0}^{\infty} \frac{X^{k}}{k!}$, with non-commutativity measured by the Lie bracket $[X, Y] = XY - YX$."),
        ],
    }

    s3 = {
        "num": "28.3",
        "title": "Chapter 28 Worked Examples (28.1 – 28.3)",
        "blocks": [
            *ex("28.1", "Rodrigues' Exponential Formula for $SO(3)$ Rotations",
                r"Let $\hat{u} \in \mathbb{R}^{3}$ be a unit axis vector and $K = [\hat{u}]_{\times}$ its skew-symmetric cross-product matrix ($Kv = \hat{u} \times v$). Derive $\exp(\theta K)$ in closed form.",
                [
                    sol(r"Verify $K^{2} = \hat{u}\hat{u}^{\top} - I$ and $K^{3} = -K$. Splitting the power series $\exp(\theta K) = I + \sum_{m=1}^{\infty} \frac{\theta^{m}}{m!} K^{m}$ into odd and even powers using $K^{2j+1} = (-1)^{j} K$ and $K^{2j} = (-1)^{j-1} K^{2}$ gives:"),
                    display(r"$\exp(\theta K) = I + (\sin\theta)\,K + (1 - \cos\theta)\,K^{2} \in SO(3).$"),
                ]),
            *ex("28.2", "Gauss–Bonnet Verification on the Sphere $S^{2}$ and Torus $T^{2}$",
                r"Verify $\iint_{M} K\,dA = 2\pi\chi(M)$ for a sphere of radius $R$ and explain why a torus cannot carry a metric of strictly positive curvature everywhere.",
                [
                    sol(r"A sphere $S^{2}_{R}$ of radius $R$ has constant Gaussian curvature $K = 1/R^{2}$ and surface area $4\pi R^{2}$, so $\iint_{S^{2}_{R}} K\,dA = \frac{1}{R^{2}}(4\pi R^{2}) = 4\pi = 2\pi(2) = 2\pi\chi(S^{2})$ — completely independent of $R$!"),
                    para(r"A torus $T^{2}$ has genus $g = 1$, so $\chi(T^{2}) = 2 - 2(1) = 0$. Therefore $\iint_{T^{2}} K\,dA = 0$, proving any smooth metric on a torus with $K > 0$ on its outer rim MUST have $K < 0$ on its inner rim."),
                ]),
            *ex("28.3", "Fisher–Rao Natural Gradient on a Statistical Manifold",
                r"Show that minimizing loss $L(\theta + \delta)$ subject to a trust region $D_{\mathrm{KL}}(p_{\theta} \| p_{\theta + \delta}) \leq \varepsilon$ yields Amari's Natural Gradient step $\delta \propto F(\theta)^{-1}\nabla_{\theta} L(\theta)$.",
                [
                    sol(r"Second-order Taylor expanding the KL divergence around $\delta = 0$ gives $D_{\mathrm{KL}}(p_{\theta} \| p_{\theta + \delta}) \approx \frac{1}{2}\delta^{\top} F(\theta) \delta$, where $F(\theta) = \mathbb{E}[\nabla\ln p_{\theta}\nabla\ln p_{\theta}^{\top}]$ is the Fisher Information Riemannian metric."),
                    para(r"Minimizing the linearized loss $\nabla L(\theta)^{\top}\delta + \frac{\lambda}{2}\delta^{\top} F(\theta) \delta$ sets $\nabla L(\theta) + \lambda F(\theta)\delta = 0 \implies \delta^{*} = -\frac{1}{\lambda} F(\theta)^{-1}\nabla L(\theta)$, which is reparameterization-invariant!"),
                ]),
        ],
    }

    s4 = {
        "num": "28.4",
        "title": "Chapter 28 Graded Practice Problems (28.1 – 28.8)",
        "blocks": [
            *thm(
                "28.1",
                "Generalized Stokes' Theorem, Gauss–Bonnet & The Lie Algebra $\\mathfrak{so}(n)$",
                [
                    para(r"1. Generalized Stokes: For any compactly supported smooth $(n-1)$-form $\omega$ on an oriented $n$-manifold $M$, $\int_{M} d\omega = \int_{\partial M} \omega$."),
                    para(r"2. Lie Algebra of $SO(n)$: The tangent space at identity to $SO(n) = \{R \in \mathbb{R}^{n\times n} : R^{\top}R = I, \det R = 1\}$ is the space of skew-symmetric matrices $\mathfrak{so}(n) = \{X : X^{\top} = -X\}$ of dimension $\frac{n(n-1)}{2}$."),
                ],
                "Differentiating Smooth Curves on $SO(n)$ & Chart Partition of Unity",
                r"1. Using a partition of unity $\{\rho_{\alpha}\}$ subordinate to coordinate charts, reduce to $\mathbb{R}^{n}$ or the half-space $\mathbb{H}^{n} = \{x_{n} \geq 0\}$. Write $\omega = \sum_{i=1}^{n} f_{i}\,dx^{1}\wedge\cdots\wedge\widehat{dx^{i}}\wedge\cdots\wedge dx^{n}$; then $d\omega = \sum_{i} (-1)^{i-1}\frac{\partial f_{i}}{\partial x^{i}}\,dx^{1}\wedge\cdots\wedge dx^{n}$. Integrating out $x^{i}$ via the 1D Fundamental Theorem of Calculus vanishes for $i < n$ (compact support) and leaves the boundary integral on $\{x_{n} = 0\}$ for $i = n$. "
                r"2. Let $R(t) \in SO(n)$ be any smooth curve with $R(0) = I$ and $R'(0) = X$. Differentiating $R(t)^{\top}R(t) = I$ at $t = 0$ yields $X^{\top}I + IX = 0 \implies X^{\top} = -X$. Conversely, if $X^{\top} = -X$, then $\exp(tX)^{\top}\exp(tX) = \exp(-tX)\exp(tX) = I$ and $\det\exp(tX) = e^{t\operatorname{tr}(X)} = 1$, proving $\exp(tX) \in SO(n).\quad\blacksquare$",
            ),
            tier("Tier 1: Topology, Continuity & Connectedness (28.1 – 28.2)"),
            *prob("28.1", "Intermediate Value Theorem as Connectedness",
                  r"Prove the Intermediate Value Theorem directly from the topological fact that the continuous image of a connected set is connected.",
                  r"An interval $[a, b] \subseteq \mathbb{R}$ is connected. If $f: [a, b] \to \mathbb{R}$ is continuous, its image $f([a, b])$ is a connected subset of $\mathbb{R}$. Since the only connected subsets of $\mathbb{R}$ are intervals, every value between $f(a)$ and $f(b)$ lies in $f([a, b])$."),
            *prob("28.2", "Why $[0, 1]$ and $S^{1}$ Are Not Homeomorphic",
                  r"Prove that the closed interval $[0, 1]$ is not homeomorphic to the circle $S^{1}$.",
                  r"Removing any interior point $p \in (0, 1)$ disconnects $[0, 1]$ into two components $[0, p) \cup (p, 1]$. By contrast, removing any single point from $S^{1}$ leaves a connected arc homeomorphic to $(0, 1)$. Because connectedness is preserved by homeomorphisms, no homeomorphism $[0, 1] \to S^{1}$ can exist."),
            tier("Tier 2: Differential Forms & Exterior Calculus (28.3 – 28.5)"),
            *prob("28.3", "Recovering Classical Divergence Theorem from Generalized Stokes",
                  r"Given a vector field $F = (P, Q, R)$ on $\Omega \subset \mathbb{R}^{3}$, show that applying $\int_{\Omega} d\omega = \int_{\partial\Omega} \omega$ to the $2$-form $\omega = P\,dy\wedge dz + Q\,dz\wedge dx + R\,dx\wedge dy$ gives Gauss's Divergence Theorem.",
                  r"Compute $d\omega = \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}\right) dx\wedge dy\wedge dz = (\nabla \cdot F)\,dV$. On $\partial\Omega$, $\omega$ restricts to $(F \cdot \hat{n})\,dS$. Generalized Stokes immediately yields $\iiint_{\Omega} (\nabla \cdot F)\,dV = \iint_{\partial\Omega} F \cdot \hat{n}\,dS$."),
            *prob("28.4", "Closed vs. Exact $1$-Forms on the Punctured Plane",
                  r"Show that $\omega = \frac{-y\,dx + x\,dy}{x^{2} + y^{2}}$ on $\mathbb{R}^{2} \setminus \{0\}$ is closed ($d\omega = 0$) yet NOT exact ($\omega \neq df$).",
                  r"Direct differentiation confirms $\frac{\partial}{\partial x}\left(\frac{x}{x^{2}+y^{2}}\right) = \frac{y^{2}-x^{2}}{(x^{2}+y^{2})^{2}} = \frac{\partial}{\partial y}\left(\frac{-y}{x^{2}+y^{2}}\right)$, so $d\omega = 0$. Yet integrating along the unit circle $(\cos\theta, \sin\theta)$ yields $\oint_{S^{1}} \omega = \int_{0}^{2\pi} d\theta = 2\pi \neq 0$, whereas every exact form $df$ integrates to $0$ around every closed loop. This non-zero integral detects the hole $\pi_{1}(\mathbb{R}^{2}\setminus\{0\}) \cong \mathbb{Z}$!"),
            *prob("28.5", "Geodesics of the Flat Plane & Cylinder",
                  r"Describe all geodesics on the right circular cylinder $x^{2} + y^{2} = R^{2}$ using local isometry with $\mathbb{R}^{2}$.",
                  r"Unrolling the cylinder via $(\theta, z) \mapsto (R\cos\theta, R\sin\theta, z)$ is a local isometry with Euclidean metric $ds^{2} = R^{2}d\theta^{2} + dz^{2}$ (all Christoffel symbols vanish!). Straight lines in $(\theta, z)$ roll back into circles ($z = \text{const}$), vertical lines ($\theta = \text{const}$), and circular helices ($z = a\theta + b$)."),
            tier("Tier 3 & 4: Curvature, Lie Algebras & Hyperbolic Embeddings (28.6 – 28.8)"),
            *prob("28.6", "Poincaré Disk Hyperbolic Distance & Tree Embeddings",
                  r"On the Poincaré disk $\mathbb{D} = \{x \in \mathbb{R}^{d} : \|x\| < 1\}$ with metric $ds^{2} = \frac{4\|dx\|^{2}}{(1 - \|x\|^{2})^{2}}$, compute the radial geodesic distance from $0$ to $r \in (0, 1)$.",
                  r"Along a radius $x(t) = t\hat{u}$, $d_{\mathbb{H}}(0, r) = \int_{0}^{r} \frac{2\,dt}{1 - t^{2}} = \ln\left(\frac{1 + r}{1 - r}\right) = 2\operatorname{artanh}(r)$. Volume grows exponentially with radius $e^{(d-1)R}$ just like branching trees, explaining why hyperbolic embeddings represent hierarchies with far lower distortion than Euclidean space."),
            *prob("28.7", "Lie Bracket Isomorphism $(\\mathfrak{so}(3), [\\cdot, \\cdot]) \\cong (\\mathbb{R}^{3}, \\times)$",
                  r"Prove that for $u, v \in \mathbb{R}^{3}$ and cross-product matrices $[u]_{\times}, [v]_{\times} \in \mathfrak{so}(3)$, $[[u]_{\times}, [v]_{\times}] = [u \times v]_{\times}$.",
                  r"Apply the commutator to any $w \in \mathbb{R}^{3}$: $([u]_{\times}[v]_{\times} - [v]_{\times}[u]_{\times})w = u \times (v \times w) - v \times (u \times w)$. By the Jacobi identity for cross products, $u \times (v \times w) + v \times (w \times u) + w \times (u \times v) = 0 \implies u \times (v \times w) - v \times (u \times w) = (u \times v) \times w = [u \times v]_{\times} w$."),
            *prob("28.8", "Hairy Ball Theorem & Euler Characteristic of $S^{2}$",
                  r"State the Poincaré–Hopf Index Theorem and deduce that every continuous tangent vector field on $S^{2}$ must vanish at some point.",
                  r"Poincaré–Hopf states that the sum of indices of isolated zeros of any smooth tangent vector field on a compact manifold $M$ equals $\chi(M)$. Because $\chi(S^{2}) = 2 \neq 0$, a nowhere-vanishing tangent field (which would have index sum $0$) is impossible — you cannot comb a sphere without creating a cowlick (or windless cyclone eye on Earth)."),
        ],
    }

    return make_chapter(
        28,
        "Topology, Differential Geometry & Lie Groups",
        "Why Manifolds, Curvature, Stokes' Theorem & Lie Groups Power Physics, Robotics & Geometric AI",
        r"Topology studies global shape invariant under continuous deformation, while differential geometry puts smooth calculus and curvature onto curved manifolds. We unify multivariable integration via Generalized Stokes' Theorem, prove Gauss–Bonnet, explore hyperbolic space and Fisher–Rao natural gradients, and master matrix Lie groups $SO(3)$.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 29 — PARTIAL DIFFERENTIAL EQUATIONS & GAME THEORY
# =========================================================================

def ch29():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"Elliptic / Parabolic / Hyperbolic",
             r"Three canonical 2nd-order linear PDE classes: Laplace ($\Delta u = 0$), Heat ($u_{t} = \alpha\Delta u$), Wave ($u_{tt} = c^{2}\Delta u$).",
             r"Black–Scholes PDE (Ch. 17) transforms via change of variables directly into the 1D Heat Equation!"],
            [r"Green's Function $G(x, y)$",
             r"Impulse response solving $\mathcal{L}G = \delta(x - y)$; superposes to solve $\mathcal{L}u = f$ via $u(x) = \int G(x, y)f(y)\,dy$.",
             r"The 1D Heat Kernel $G(x, t) = \frac{1}{\sqrt{4\pi\alpha t}} e^{-x^{2}/(4\alpha t)}$ is a spreading Gaussian!"],
            [r"Sobolev Space $H^{1}(\Omega)$",
             r"Functions in $L^{2}(\Omega)$ whose weak derivatives also lie in $L^{2}(\Omega)$ — foundation of Finite Element Methods (FEM).",
             r"Lax–Milgram guarantees unique weak solutions to elliptic PDEs $\int \nabla u \cdot \nabla v = \int fv$."],
            [r"Nash Equilibrium $s^{*}$",
             r"Strategy profile where no player can strictly improve their payoff by unilaterally deviating.",
             r"In zero-sum games (and GAN training!), Nash equilibrium coincides with von Neumann's saddle point."],
        ],
    )

    s1 = {
        "num": "29.1",
        "title": "Heat, Wave & Laplace Equations, Green's Functions & Weak Solutions",
        "blocks": [
            para(r"A 2nd-order linear PDE $Au_{xx} + 2Bu_{xy} + Cu_{yy} + \cdots = 0$ is classified by its discriminant $B^{2} - AC$: elliptic ($< 0$, steady equilibrium, Laplace $\Delta u = 0$), parabolic ($= 0$, irreversible smoothing diffusion, Heat $u_{t} = \alpha u_{xx}$), and hyperbolic ($> 0$, finite-speed propagating waves, Wave $u_{tt} = c^{2} u_{xx}$)."),
            bullet(r"D'Alembert's Wave Solution: On $\mathbb{R}$, $u_{tt} = c^{2}u_{xx}$ with $u(x,0) = f(x)$, $u_{t}(x,0) = g(x)$ has exact solution $u(x, t) = \frac{1}{2}[f(x+ct) + f(x-ct)] + \frac{1}{2c}\int_{x-ct}^{x+ct} g(s)\,ds$, showing finite propagation speed $c$."),
            bullet(r"Heat Kernel Smoothing: Solving $u_{t} = \alpha u_{xx}$ via Fourier transform gives $\hat{u}(\omega, t) = e^{-\alpha \omega^{2} t}\hat{u}_{0}(\omega)$, so high frequencies decay exponentially and $u(x, t) = (G_{t} * u_{0})(x)$ becomes $C^{\infty}$ instantaneously for any $t > 0$."),
            bullet(r"Weak Form & Energy Minimization: Multiplying $-\Delta u = f$ by test function $v \in H_{0}^{1}(\Omega)$ and integrating by parts gives the weak form $\int_{\Omega} \nabla u \cdot \nabla v\,dx = \int_{\Omega} fv\,dx$, equivalent to minimizing Dirichlet energy $J(u) = \int_{\Omega}\left(\frac{1}{2}|\nabla u|^{2} - fu\right)dx$."),
        ],
    }

    s2 = {
        "num": "29.2",
        "title": "Strategic Game Theory, Minimax Duality & Multi-Agent Dynamics",
        "blocks": [
            para(r"Game theory formalizes strategic interaction among $N$ rational agents with strategy sets $S_{i}$ and payoffs $u_{i}(s_{1}, \ldots, s_{N})$. A profile $s^{*}$ is a Nash Equilibrium if for every player $i$ and every unilateral deviation $s_{i} \in S_{i}$:"),
            display(r"$u_{i}(s_{i}^{*}, s_{-i}^{*}) \geq u_{i}(s_{i}, s_{-i}^{*}).$"),
            para(r"In two-player zero-sum matrix games with payoff matrix $A \in \mathbb{R}^{m \times n}$ (player 1 maximizes $x^{\top}Ay$ over simplex $\Delta_{m}$, player 2 minimizes over $\Delta_{n}$), von Neumann's Minimax Theorem guarantees strong duality:"),
            display(r"$\max_{x \in \Delta_{m}} \min_{y \in \Delta_{n}} x^{\top} A y \;=\; \min_{y \in \Delta_{n}} \max_{x \in \Delta_{m}} x^{\top} A y \;=\; V^{*}.$"),
            para(r"In AI and Quantitative Finance, minimax theory governs Generative Adversarial Networks (GANs), adversarial robustness, multi-agent RL (AlphaZero / Poker CFR), market-making adverse selection (Kyle & Glosten–Milgrom models), and auction design (Vickrey–Clarke–Groves mechanisms)."),
        ],
    }

    s3 = {
        "num": "29.3",
        "title": "Chapter 29 Worked Examples (29.1 – 29.3)",
        "blocks": [
            *ex("29.1", "Separation of Variables for the 1D Heat Equation on $[0, L]$",
                r"Solve $u_{t} = \alpha u_{xx}$ on $x \in [0, L]$ with $u(0, t) = u(L, t) = 0$ and initial temperature $u(x, 0) = f(x)$.",
                [
                    sol(r"Seek separable modes $u(x, t) = X(x)T(t)$. Dividing by $\alpha XT$ gives $\frac{T'}{\alpha T} = \frac{X''}{X} = -\lambda$. Zero boundary conditions force $\lambda_{n} = \left(\frac{n\pi}{L}\right)^{2}$ and $X_{n}(x) = \sin\left(\frac{n\pi x}{L}\right)$ for $n = 1, 2, \ldots$"),
                    display(r"$u(x, t) = \sum_{n=1}^{\infty} b_{n}\,e^{-\alpha (n\pi / L)^{2} t}\sin\!\left(\frac{n\pi x}{L}\right), \qquad b_{n} = \frac{2}{L}\int_{0}^{L} f(x)\sin\!\left(\frac{n\pi x}{L}\right)dx.$"),
                ]),
            *ex("29.2", "Mixed-Strategy Nash Equilibrium in Asymmetric Matching Pennies",
                r"Find the unique mixed Nash equilibrium and game value of the zero-sum payoff matrix $A = \begin{pmatrix} 3 & -1 \\ -2 & 2 \end{pmatrix}$ for Row player.",
                [
                    sol(r"No pure saddle point exists (row minima: $-1, -2 \implies \max\min = -1$; column maxima: $3, 2 \implies \min\max = 2$). Let Row play $(p, 1-p)$ and Column play $(q, 1-q)$."),
                    para(r"By the Indifference Principle, Row chooses $p$ to make Column indifferent between columns $1$ and $2$: $3p - 2(1-p) = -p + 2(1-p) \implies 5p - 2 = 2 - 3p \implies p^{*} = \frac{1}{2}$."),
                    para(r"Column chooses $q$ to make Row indifferent: $3q - (1-q) = -2q + 2(1-q) \implies 4q - 1 = 2 - 4q \implies q^{*} = \frac{3}{8}$. The equilibrium game value is $V^{*} = 3(\frac{3}{8}) - \frac{5}{8} = \frac{1}{2}$."),
                ]),
            *ex("29.3", "Second-Price (Vickrey) Auction Dominant-Strategy Truthfulness",
                r"Prove that in a sealed-bid second-price auction (highest bidder wins and pays the second-highest bid $b_{(2)}$), bidding one's true valuation $b_{i} = v_{i}$ is a weakly dominant strategy.",
                [
                    sol(r"Let $B = \max_{j \neq i} b_{j}$ be the highest competing bid. If $v_{i} > B$, bidding $b_{i} = v_{i}$ wins and earns profit $v_{i} - B > 0$; overbidding cannot change the outcome, and underbidding below $B$ loses the positive profit. If $v_{i} < B$, bidding $b_{i} = v_{i}$ loses with payoff $0$; underbidding still gets $0$, while overbidding above $B$ wins at a loss $v_{i} - B < 0$. Hence $b_{i} = v_{i}$ weakly dominates every alternative regardless of competitors' bids."),
                ]),
        ],
    }

    s4 = {
        "num": "29.4",
        "title": "Chapter 29 Graded Practice Problems (29.1 – 29.8)",
        "blocks": [
            *thm(
                "29.1",
                "Heat-Equation Energy Uniqueness, von Neumann Minimax & Nash Existence",
                [
                    para(r"1. Energy Uniqueness: Solutions to $u_{t} = \alpha u_{xx}$ on $[0, L]$ with prescribed initial and boundary data are unique."),
                    para(r"2. von Neumann Minimax Theorem: Every finite two-player zero-sum game has a value $V^{*} = \max_{x \in \Delta_{m}} \min_{y \in \Delta_{n}} x^{\top}Ay = \min_{y \in \Delta_{n}} \max_{x \in \Delta_{m}} x^{\top}Ay$."),
                    para(r"3. Nash Existence Theorem (1950): Every finite $N$-player game admits at least one Nash equilibrium in mixed strategies."),
                ],
                "Energy Dissipation, LP Strong Duality & Brouwer Fixed-Point Map",
                r"1. Let $w = u_{1} - u_{2}$ be the difference of two solutions, so $w_{t} = \alpha w_{xx}$, $w(\cdot, 0) = 0$, and $w(0, t) = w(L, t) = 0$. Define $E(t) = \frac{1}{2}\int_{0}^{L} w(x, t)^{2}\,dx \geq 0$. Integration by parts yields $E'(t) = \int_{0}^{L} w(\alpha w_{xx})\,dx = -\alpha \int_{0}^{L} w_{x}^{2}\,dx \leq 0$. Since $E(0) = 0$ and $E(t) \geq 0$ is non-increasing, $E(t) \equiv 0 \implies u_{1} \equiv u_{2}$. "
                r"2. Finding $\max_{x \in \Delta_{m}} \min_{j} (A^{\top}x)_{j}$ is the linear program $\max\{v : A^{\top}x \geq v\mathbf{1},\, \mathbf{1}^{\top}x = 1,\, x \geq 0\}$. Its LP dual is $\min\{w : Ay \leq w\mathbf{1},\, \mathbf{1}^{\top}y = 1,\, y \geq 0\}$, which is precisely Column's minimax problem. Strong LP duality yields $v^{*} = w^{*} = V^{*}$. "
                r"3. Nash constructed a continuous self-map $T$ on the compact convex product of simplices $\prod_{i} \Delta_{i}$ increasing weight on profitable deviations; by Brouwer's Fixed-Point Theorem $T(s^{*}) = s^{*}$, which holds iff no profitable unilateral deviation exists.$\quad\blacksquare$",
            ),
            tier("Tier 1: PDE Classification & Wave Energy (29.1 – 29.2)"),
            *prob("29.1", "Conservation of Energy for the Wave Equation",
                  r"For $u_{tt} = c^{2} u_{xx}$ on $[0, L]$ with $u(0, t) = u(L, t) = 0$, prove total energy $E(t) = \frac{1}{2}\int_{0}^{L} (u_{t}^{2} + c^{2}u_{x}^{2})\,dx$ is constant in time.",
                  r"Differentiate under the integral sign and integrate by parts: $E'(t) = \int_{0}^{L} (u_{t}u_{tt} + c^{2}u_{x}u_{xt})\,dx = \int_{0}^{L} u_{t}(u_{tt} - c^{2}u_{xx})\,dx + \left[c^{2}u_{x}u_{t}\right]_{0}^{L} = 0 + 0 = 0$ (since $u_{t}(0, t) = u_{t}(L, t) = 0$)."),
            *prob("29.2", "Transforming Black–Scholes into the 1D Heat Equation",
                  r"Show how changing variables $x = \ln(S/K)$ and $\tau = \frac{1}{2}\sigma^{2}(T - t)$ converts the Black–Scholes PDE $V_{t} + \frac{1}{2}\sigma^{2}S^{2}V_{SS} + rSV_{S} - rV = 0$ into a constant-coefficient diffusion equation.",
                  r"With $S\partial_{S} = \partial_{x}$ and $S^{2}\partial_{SS} = \partial_{xx} - \partial_{x}$, setting $V(S, t) = K e^{\alpha x + \beta \tau} u(x, \tau)$ with $k = \frac{2r}{\sigma^{2}}$, $\alpha = -\frac{1}{2}(k - 1)$, and $\beta = -\frac{1}{4}(k + 1)^{2}$ cancels the drift and discount terms identically, leaving the pure 1D Heat Equation $u_{\tau} = u_{xx}$!"),
            tier("Tier 2: Laplace's Equation & Mean-Value Property (29.3 – 29.5)"),
            *prob("29.3", "Maximum Principle for Harmonic Functions",
                  r"Using the Mean-Value Property $u(x_{0}) = \frac{1}{2\pi r}\oint_{|x-x_{0}|=r} u\,ds$, explain why a non-constant harmonic function on a bounded domain $\Omega$ attains its maximum solely on $\partial\Omega$.",
                  r"If $u$ attained a global maximum $M$ at an interior point $x_{0} \in \Omega$, then $u \leq M$ everywhere on every circle centered at $x_{0}$ while averaging to $M$, forcing $u \equiv M$ on the entire disk around $x_{0}$. By connectedness, $u \equiv M$ on all of $\Omega$."),
            *prob("29.4", "1D Green's Function for $-u'' = f$ on $[0, 1]$",
                  r"Construct the Green's function $G(x, \xi)$ solving $-u''(x) = f(x)$ with $u(0) = u(1) = 0$.",
                  r"Solve $G_{xx} = 0$ away from $x = \xi$ with $G(0, \xi) = G(1, \xi) = 0$: $G(x, \xi) = A x$ for $x \leq \xi$ and $B(1 - x)$ for $x \geq \xi$. Continuity at $\xi$ gives $A\xi = B(1-\xi)$, and the unit derivative jump $G_{x}(\xi^{+}) - G_{x}(\xi^{-}) = -1$ gives $-B - A = -1 \implies A = 1 - \xi,\; B = \xi$. Hence $G(x, \xi) = \min(x, \xi)(1 - \max(x, \xi))$."),
            *prob("29.5", "Iterated Elimination & Cournot Duopoly Equilibrium",
                  r"Two firms produce quantities $q_{1}, q_{2} \geq 0$ facing inverse demand $P = a - (q_{1} + q_{2})$ and marginal cost $c < a$. Find the unique Cournot–Nash equilibrium.",
                  r"Firm $1$ maximizes $\pi_{1} = (a - c - q_{1} - q_{2})q_{1}$, giving best response $q_{1}^{*}(q_{2}) = \frac{a - c - q_{2}}{2}$. By symmetry $q_{2}^{*}(q_{1}) = \frac{a - c - q_{1}}{2}$. Solving simultaneously gives $q_{1}^{*} = q_{2}^{*} = \frac{a - c}{3}$, with equilibrium price $P^{*} = \frac{a + 2c}{3}$."),
            tier("Tier 3 & 4: GAN Minimax, Replicator Dynamics & Quant Execution Games (29.6 – 29.8)"),
            *prob("29.6", "Optimal Discriminator & Jensen–Shannon Divergence in GANs",
                  r"Show that for fixed generator $p_{g}$, maximizing $V(D, G) = \mathbb{E}_{x \sim p_{\mathrm{data}}}[\ln D(x)] + \mathbb{E}_{x \sim p_{g}}[\ln(1 - D(x))]$ yields $D^{*}(x) = \frac{p_{\mathrm{data}}(x)}{p_{\mathrm{data}}(x) + p_{g}(x)}$ and reduces the game to $2\,\mathrm{JSD}(p_{\mathrm{data}} \| p_{g}) - \ln 4$.",
                  r"Pointwise maximizing $a\ln y + b\ln(1 - y)$ over $y \in (0, 1)$ sets $\frac{a}{y} = \frac{b}{1 - y} \implies y^{*} = \frac{a}{a + b}$. Substituting $D^{*}$ back gives $\mathbb{E}_{p_{\mathrm{data}}}\!\left[\ln\frac{p_{\mathrm{data}}}{m}\right] + \mathbb{E}_{p_{g}}\!\left[\ln\frac{p_{g}}{m}\right] - \ln 4 = 2\,\mathrm{JSD}(p_{\mathrm{data}} \| p_{g}) - \ln 4$ (where $m = \frac{p_{\mathrm{data}}+p_{g}}{2}$), minimized uniquely at $p_{g} = p_{\mathrm{data}}$."),
            *prob("29.7", "Why Naive Simultaneous Gradient Descent Cycles on Bilinear Minimax Games",
                  r"Analyze continuous-time gradient descent–ascent $\dot{x} = -y$, $\dot{y} = x$ on $f(x, y) = xy$ and explain why Euler discretization diverges.",
                  r"In continuous time, $\frac{d}{dt}(x^{2} + y^{2}) = 2x(-y) + 2y(x) = 0$, so trajectories orbit endlessly around $(0, 0)$ without converging. Under explicit Euler $x_{k+1} = x_{k} - \eta y_{k}$, $y_{k+1} = y_{k} + \eta x_{k}$, the radius satisfies $r_{k+1}^{2} = (1 + \eta^{2}) r_{k}^{2} > r_{k}^{2}$, spiraling outward! Extragradient / Optimistic GDA corrects this instability."),
            *prob("29.8", "Kyle (1985) Insider-Trading Market-Impact Equilibrium",
                  r"An insider observes asset value $v \sim \mathcal{N}(0, \Sigma_{0})$ and submits order $x = \beta v$ alongside noise traders $u \sim \mathcal{N}(0, \sigma_{u}^{2})$. A competitive market maker sets $p(y) = \lambda y$ where $y = x + u$. Solve for the equilibrium $(\beta^{*}, \lambda^{*})$.",
                  r"Given $\lambda$, the insider maximizes $\mathbb{E}[(v - \lambda(x + u))x \mid v] = vx - \lambda x^{2}$, giving $x = \frac{v}{2\lambda} \implies \beta = \frac{1}{2\lambda}$. Zero-profit market making sets $\lambda = \frac{\operatorname{Cov}(v, y)}{\operatorname{Var}(y)} = \frac{\beta\Sigma_{0}}{\beta^{2}\Sigma_{0} + \sigma_{u}^{2}}$. Substituting $\beta = \frac{1}{2\lambda}$ gives $\lambda^{*} = \frac{1}{2}\sqrt{\frac{\Sigma_{0}}{\sigma_{u}^{2}}}$ and $\beta^{*} = \sqrt{\frac{\sigma_{u}^{2}}{\Sigma_{0}}}$ — exactly half the insider's private information is incorporated into price!"),
        ],
    }

    return make_chapter(
        29,
        "Partial Differential Equations & Game Theory",
        "Why Diffusion, Wave Propagation, Weak Formulations & Minimax Equilibria Govern Physics, AI & Markets",
        r"Partial differential equations describe fields evolving across space and time, while game theory models strategic agents optimizing against one another. We classify elliptic, parabolic, and hyperbolic PDEs, derive Green's functions and weak energy formulations, and prove von Neumann's Minimax Theorem, Nash Existence, GAN duality, and Kyle's market-impact equilibrium.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 30 — FINANCIAL TIME SERIES, STATE-SPACE MODELS & KALMAN FILTERING (+ FIG 16)
# =========================================================================

def ch30():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"Stationary $\gamma(h)$",
             r"Mean $\mu$ is constant and autocovariance $\operatorname{Cov}(X_{t}, X_{t+h}) = \gamma(h)$ depends ONLY on lag $h$.",
             r"Asset log-prices are non-stationary $I(1)$, while log-returns $r_{t} = \ln(P_{t}/P_{t-1})$ are approximately stationary."],
            [r"Lag Operator $B$",
             r"Shifts a time series back one step: $B X_{t} = X_{t-1}$ and $(1 - B)X_{t} = \Delta X_{t} = X_{t} - X_{t-1}$.",
             r"ARMA($p, q$) is written compactly as $\phi(B) X_{t} = \theta(B)\varepsilon_{t}$."],
            [r"GARCH($1, 1$) $\sigma_{t}^{2}$",
             r"Time-varying conditional variance $\sigma_{t}^{2} = \omega + \alpha r_{t-1}^{2} + \beta \sigma_{t-1}^{2}$ capturing volatility clustering.",
             r"Stationary iff $\alpha + \beta < 1$, with long-run variance $\bar{\sigma}^{2} = \frac{\omega}{1 - \alpha - \beta}$."],
            [r"Kalman Gain $K_{t}$",
             r"Optimal precision weight blending prior model forecast with noisy live observation $y_{t}$.",
             r"High measurement noise $R \implies K_{t} \to 0$ (trust model); low $R \implies K_{t} \to 1$ (trust data)."],
        ],
    )

    s1 = {
        "num": "30.1",
        "title": "Weak Stationarity, Wold Decomposition, ARMA(p, q) & Cointegration",
        "blocks": [
            para(r"A time series $\{X_{t}\}$ is weakly stationary if $\mathbb{E}[X_{t}] = \mu$ is constant and $\gamma(h) = \operatorname{Cov}(X_{t}, X_{t+h})$ depends only on lag $h$, defining the autocorrelation function $\rho(h) = \gamma(h)/\gamma(0)$. Wold's Decomposition Theorem guarantees that every purely non-deterministic stationary process admits a causal $\mathrm{MA}(\infty)$ representation $X_{t} = \mu + \sum_{j=0}^{\infty} \psi_{j}\varepsilon_{t-j}$ driven by white noise $\varepsilon_{t}$."),
            para(r"An $\mathrm{ARMA}(p, q)$ process $\phi(B)X_{t} = \theta(B)\varepsilon_{t}$ is causal stationary if and only if all complex roots of the autoregressive polynomial $\phi(z) = 1 - \phi_{1}z - \cdots - \phi_{p}z^{p}$ lie strictly outside the unit circle ($|z| > 1$). For an $\mathrm{AR}(1)$ process $X_{t} = \phi X_{t-1} + \varepsilon_{t}$ with $|\phi| < 1$, the variance and ACF are:"),
            display(r"$\operatorname{Var}(X_{t}) = \frac{\sigma_{\varepsilon}^{2}}{1 - \phi^{2}}, \qquad \rho(h) = \phi^{|h|}.$"),
            para(r"Unit Roots & Cointegration: When $\phi(1) = 0$ (e.g., random walk $P_{t} = P_{t-1} + \varepsilon_{t}$), $P_{t}$ is integrated of order $1$, denoted $I(1)$, and differencing $\Delta P_{t} = (1 - B)P_{t}$ produces $\mathrm{ARIMA}(p, d, q)$. Remarkably, two non-stationary $I(1)$ stock prices $P_{t}^{(1)}, P_{t}^{(2)}$ are cointegrated if a linear spread $S_{t} = P_{t}^{(1)} - \beta P_{t}^{(2)}$ is stationary $I(0)$ — the mathematical foundation of statistical arbitrage pairs trading!"),
        ],
    }

    s2 = {
        "num": "30.2",
        "title": "Volatility Clustering (ARCH/GARCH) & Recursive Kalman Filtering",
        "blocks": [
            para(r"Financial returns have near-zero autocorrelation yet strong autocorrelation in squared returns $r_{t}^{2}$ (large moves cluster together). Bollerslev's $\mathrm{GARCH}(1, 1)$ models conditional variance directly:"),
            display(r"$r_{t} = \sigma_{t} z_{t}\;\; (z_{t} \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1)), \qquad \sigma_{t}^{2} = \omega + \alpha r_{t-1}^{2} + \beta \sigma_{t-1}^{2}.$"),
            para(r"State-Space Models & The Kalman Filter: Suppose a hidden latent state $x_{t} \in \mathbb{R}^{n}$ (such as a dynamic pairs-trading hedge ratio $\beta_{t}$, true mid-price, or rocket trajectory) evolves linearly with Gaussian noise while we observe noisy measurements $y_{t} \in \mathbb{R}^{m}$:"),
            display(r"$x_{t} = F x_{t-1} + w_{t}\; (w_{t} \sim \mathcal{N}(0, Q)), \qquad y_{t} = H x_{t} + v_{t}\; (v_{t} \sim \mathcal{N}(0, R)).$"),
            para(r"The Kalman Filter propagates exact Gaussian posterior mean $\hat{x}_{t|t}$ and covariance $P_{t|t}$ recursively in $O(1)$ memory via Predict–Update steps:"),
            display(r"$\begin{aligned} \text{Predict:}\quad & \hat{x}_{t|t-1} = F\hat{x}_{t-1|t-1}, \qquad P_{t|t-1} = F P_{t-1|t-1} F^{\top} + Q, \\[4pt] \text{Update:}\quad & K_{t} = P_{t|t-1} H^{\top}\!\left(H P_{t|t-1} H^{\top} + R\right)^{-1}, \qquad \hat{x}_{t|t} = \hat{x}_{t|t-1} + K_{t}\left(y_{t} - H\hat{x}_{t|t-1}\right), \qquad P_{t|t} = (I - K_{t} H) P_{t|t-1}. \end{aligned}$"),
            figure(
                16,
                "assets/img/figures/fig-16-ch30.png",
                r"Figure 16: (16A) Simulated GARCH(1,1) Return Series Showing Volatility Clustering & $\pm 2\sigma_{t}$ Conditional Volatility Envelope; (16B) Autocorrelation Decay Comparing Stationary AR(1) ($\phi = 0.78$) vs. Non-Stationary Unit-Root Random Walk $I(1)$; (16C) Recursive 1D Kalman Filter Tracking Latent State $x_{t}$ from Noisy Observations $y_{t}$ with $\pm 2\sqrt{P_{t}}$ Posterior Confidence Band.",
            ),
        ],
    }

    s3 = {
        "num": "30.3",
        "title": "Chapter 30 Worked Examples (30.1 – 30.3)",
        "blocks": [
            *ex("30.1", "Yule–Walker Equations & Stationarity Region for AR(2)",
                r"For $X_{t} = 0.6 X_{t-1} - 0.08 X_{t-2} + \varepsilon_{t}$ ($\sigma_{\varepsilon}^{2} = 1$), verify causality and compute $\rho(1)$ and $\rho(2)$.",
                [
                    sol(r"Factor the AR characteristic polynomial: $\phi(z) = 1 - 0.6z + 0.08z^{2} = (1 - 0.2z)(1 - 0.4z)$, whose roots are $z = 5$ and $z = 2.5$ — both strictly outside $|z| = 1$, confirming causal stationarity."),
                    para(r"Dividing the lag-$1$ Yule–Walker equation $\gamma(1) = \phi_{1}\gamma(0) + \phi_{2}\gamma(1)$ by $\gamma(0)$ gives:"),
                    display(r"$\rho(1) = \frac{\phi_{1}}{1 - \phi_{2}} = \frac{0.6}{1 - (-0.08)} = \frac{0.6}{1.08} = \frac{5}{9} \approx 0.556, \qquad \rho(2) = \phi_{1}\rho(1) + \phi_{2} = 0.6\!\left(\frac{5}{9}\right) - 0.08 = 0.253.$"),
                ]),
            *ex("30.2", "GARCH(1,1) Multi-Step Variance Forecast & Mean-Reversion Half-Life",
                r"A daily equity index follows $\sigma_{t}^{2} = 10^{-6} + 0.09\,r_{t-1}^{2} + 0.89\,\sigma_{t-1}^{2}$. Compute its long-run annualized volatility and the half-life of a volatility shock.",
                [
                    sol(r"Persistence is $\alpha + \beta = 0.09 + 0.89 = 0.98 < 1$, so the unconditional daily variance is $\bar{\sigma}^{2} = \frac{10^{-6}}{1 - 0.98} = 5 \times 10^{-5}$, giving daily volatility $\bar{\sigma} = 0.707\%$ and annualized volatility $\bar{\sigma}\sqrt{252} \approx 11.23\%$."),
                    para(r"Iterating conditional expectation gives $\mathbb{E}_{t}[\sigma_{t+h}^{2}] - \bar{\sigma}^{2} = (\alpha + \beta)^{h}(\sigma_{t}^{2} - \bar{\sigma}^{2})$. Setting $0.98^{h} = \frac{1}{2}$ yields the volatility half-life $h_{1/2} = \frac{\ln 0.5}{\ln 0.98} \approx 34.3$ trading days."),
                ]),
            *ex("30.3", "Steady-State Scalar Kalman Gain via the Algebraic Riccati Equation",
                r"For a scalar random walk $x_{t} = x_{t-1} + w_{t}$ ($Q = 1$) observed with noise $y_{t} = x_{t} + v_{t}$ ($R = 3$), compute the steady-state predictive variance $P_{\infty}$ and steady-state Kalman gain $K_{\infty}$.",
                [
                    sol(r"In steady state, $P_{\infty} = P_{t|t-1} = P_{t-1|t-1} + Q = \left(1 - \frac{P_{\infty}}{P_{\infty} + R}\right)P_{\infty} + Q = \frac{P_{\infty} R}{P_{\infty} + R} + Q$."),
                    display(r"$P_{\infty}^{2} - Q P_{\infty} - QR = 0 \implies P_{\infty}^{2} - P_{\infty} - 3 = 0 \implies P_{\infty} = \frac{1 + \sqrt{13}}{2} \approx 2.303.$"),
                    para(r"Hence the optimal steady-state Kalman gain is $K_{\infty} = \frac{P_{\infty}}{P_{\infty} + R} = \frac{2.303}{5.303} \approx 0.434$, which turns the Kalman filter into an Exponentially Weighted Moving Average (EWMA) with optimal smoothing $\alpha = K_{\infty}$!"),
                ]),
        ],
    }

    s4 = {
        "num": "30.4",
        "title": "Chapter 30 Graded Practice Problems (30.1 – 30.8)",
        "blocks": [
            *thm(
                "30.1",
                "GARCH(1,1) Weak Stationarity & Exact MMSE Optimality of the Kalman Gain",
                [
                    para(r"1. GARCH(1,1) Stationarity: With $\omega > 0$ and $\alpha, \beta \geq 0$, $\sigma_{t}^{2} = \omega + \alpha r_{t-1}^{2} + \beta\sigma_{t-1}^{2}$ is weakly stationary iff $\alpha + \beta < 1$, with unconditional variance $\mathbb{E}[r_{t}^{2}] = \frac{\omega}{1 - \alpha - \beta}$."),
                    para(r"2. Optimal Kalman Gain: Among all linear updates $\hat{x}_{t|t} = \hat{x}_{t|t-1} + K(y_{t} - H\hat{x}_{t|t-1})$, the gain $K_{t}^{*} = P_{t|t-1}H^{\top}(H P_{t|t-1} H^{\top} + R)^{-1}$ uniquely minimizes mean-squared error $\operatorname{tr}(P_{t|t})$."),
                ],
                "Iterated Conditional Variance & Matrix-Calculus Trace Minimization",
                r"1. Taking unconditional expectations using $\mathbb{E}[r_{t-1}^{2}] = \mathbb{E}[\sigma_{t-1}^{2} \mathbb{E}[z_{t-1}^{2} \mid \mathcal{F}_{t-2}]] = \mathbb{E}[\sigma_{t-1}^{2}] = \bar{\sigma}^{2}$ gives $\bar{\sigma}^{2} = \omega + (\alpha + \beta)\bar{\sigma}^{2} \implies \bar{\sigma}^{2} = \frac{\omega}{1 - \alpha - \beta}$, positive and finite iff $\alpha + \beta < 1$. "
                r"2. The posterior error $e_{t} = x_{t} - \hat{x}_{t|t} = (I - KH)e_{t|t-1} - Kv_{t}$ has covariance (Joseph form) $P(K) = (I - KH)P^{-}(I - KH)^{\top} + KRK^{\top}$. Differentiating $\operatorname{tr}(P(K))$ with respect to $K$ using Chapter 14 matrix calculus gives $\nabla_{K}\operatorname{tr}(P(K)) = -2(I - KH)P^{-}H^{\top} + 2KR = 0 \implies K(HP^{-}H^{\top} + R) = P^{-}H^{\top}$, uniquely giving $K_{t}^{*} = P^{-}H^{\top}(HP^{-}H^{\top} + R)^{-1}.\quad\blacksquare$",
            ),
            tier("Tier 1: ARMA Stationarity & Invertibility (30.1 – 30.2)"),
            *prob("30.1", "ACF Cutoff of an $\\mathrm{MA}(1)$ Process",
                  r"Compute $\operatorname{Var}(X_{t})$ and the complete ACF $\rho(h)$ for $X_{t} = \varepsilon_{t} + \theta \varepsilon_{t-1}$ ($\varepsilon_{t} \sim \mathrm{WN}(0, \sigma^{2})$).",
                  r"Compute $\gamma(0) = (1 + \theta^{2})\sigma^{2}$, $\gamma(1) = \operatorname{Cov}(\varepsilon_{t} + \theta\varepsilon_{t-1},\, \varepsilon_{t-1} + \theta\varepsilon_{t-2}) = \theta\sigma^{2}$, and $\gamma(h) = 0$ for all $|h| \geq 2$. Thus $\rho(1) = \frac{\theta}{1 + \theta^{2}}$ (bounded by $|\rho(1)| \leq \frac{1}{2}$) and $\rho(h) = 0$ for $|h| \geq 2$."),
            *prob("30.2", "Invertibility of $\\mathrm{MA}(1)$",
                  r"For what values of $\theta$ is $X_{t} = (1 + \theta B)\varepsilon_{t}$ invertible into an $\mathrm{AR}(\infty)$ process?",
                  r"Inverting $(1 + \theta B)^{-1} = \sum_{k=0}^{\infty} (-\theta)^{k} B^{k}$ converges in $L^{2}$ iff $|\theta| < 1$ (equivalently the root $z = -1/\theta$ of $1 + \theta z = 0$ lies strictly outside the unit circle)."),
            tier("Tier 2: Unit Roots, Spurious Regression & Cointegration (30.3 – 30.5)"),
            *prob("30.3", "Variance Explosion of a Random Walk",
                  r"Show that $X_{t} = X_{t-1} + \varepsilon_{t}$ ($X_{0} = 0$) violates stationarity and compute $\operatorname{Corr}(X_{t}, X_{t+h})$.",
                  r"Since $X_{t} = \sum_{j=1}^{t} \varepsilon_{j}$, $\operatorname{Var}(X_{t}) = t\sigma^{2}$ grows linearly with $t$ (non-stationary). Moreover $\operatorname{Cov}(X_{t}, X_{t+h}) = \operatorname{Var}(X_{t}) = t\sigma^{2}$, giving $\operatorname{Corr}(X_{t}, X_{t+h}) = \sqrt{\frac{t}{t + h}} \to 1$ slowly for fixed $h$, explaining the slow-decaying $I(1)$ ACF in Figure 16B."),
            *prob("30.4", "Engle–Granger Error-Correction Model (ECM) for Pairs Trading",
                  r"If $Y_{t} - \beta X_{t} = z_{t} \sim I(0)$ is stationary while $X_{t}, Y_{t} \sim I(1)$, write the Error-Correction representation for $\Delta Y_{t}$ and interpret the speed-of-adjustment coefficient $\alpha$.",
                  r"By the Granger Representation Theorem, $\Delta Y_{t} = \alpha(Y_{t-1} - \beta X_{t-1}) + \gamma \Delta X_{t} + u_{t}$ with $\alpha < 0$. Whenever $Y_{t-1}$ trades above fair value $\beta X_{t-1}$ ($z_{t-1} > 0$), the negative drift $\alpha z_{t-1} < 0$ pulls $Y_{t}$ back toward equilibrium — generating systematic mean-reversion alpha."),
            *prob("30.5", "Excess Kurtosis (Fat Tails) Induced by ARCH(1)",
                  r"For $\mathrm{ARCH}(1)$ with $r_{t} = \sigma_{t}z_{t}$, $z_{t} \sim \mathcal{N}(0, 1)$, and $\sigma_{t}^{2} = \omega + \alpha r_{t-1}^{2}$ ($3\alpha^{2} < 1$), show that $\operatorname{Kurt}(r_{t}) = \frac{3(1 - \alpha^{2})}{1 - 3\alpha^{2}} > 3$.",
                  r"Taking fourth moments using $\mathbb{E}[z_{t}^{4}] = 3$ gives $\mathbb{E}[r_{t}^{4}] = 3\mathbb{E}[\sigma_{t}^{4}] = 3\left(\omega^{2} + 2\alpha\omega\bar{\sigma}^{2} + \alpha^{2}\mathbb{E}[r_{t}^{4}]\right)$. Substituting $\omega = (1 - \alpha)\bar{\sigma}^{2}$ and solving for $\mathbb{E}[r_{t}^{4}]/\bar{\sigma}^{4}$ gives $\frac{3(1 - \alpha^{2})}{1 - 3\alpha^{2}} > 3$ whenever $\alpha > 0$: conditional Gaussianity with time-varying variance automatically produces leptokurtic fat tails!"),
            tier("Tier 3 & 4: Kalman Filtering, S4 State-Space Models & Quant Alpha (30.6 – 30.8)"),
            *prob("30.6", "Discrete-Time Ornstein–Uhlenbeck Exact AR(1) Equivalence",
                  r"Show that discretely sampling the continuous OU SDE $dX_{t} = \kappa(\theta - X_{t})\,dt + \sigma\,dW_{t}$ at uniform step $\Delta t$ yields an exact stationary $\mathrm{AR}(1)$ process.",
                  r"From Chapter 17, $X_{t+\Delta t} = \theta(1 - e^{-\kappa\Delta t}) + e^{-\kappa\Delta t} X_{t} + \sigma\sqrt{\frac{1 - e^{-2\kappa\Delta t}}{2\kappa}} Z_{t}$, which is exactly $X_{n+1} = c + \phi X_{n} + \varepsilon_{n}$ with $\phi = e^{-\kappa\Delta t} \in (0, 1)$, linking continuous stochastic calculus directly to discrete time-series econometrics!"),
            *prob("30.7", "Kalman Filter Log-Likelihood for Online Parameter Estimation",
                  r"Express the exact Gaussian log-likelihood of an observed time series $y_{1:T}$ using the Kalman filter innovations $e_{t} = y_{t} - H\hat{x}_{t|t-1}$ and innovation covariances $S_{t} = H P_{t|t-1} H^{\top} + R$.",
                  r"Because innovations $e_{t} \sim \mathcal{N}(0, S_{t})$ are mutually independent across $t$, the prediction-error decomposition yields $\ln p(y_{1:T} \mid \theta) = -\frac{1}{2}\sum_{t=1}^{T}\left(m\ln(2\pi) + \ln\det S_{t} + e_{t}^{\top} S_{t}^{-1} e_{t}\right)$, enabling exact MLE of $(F, H, Q, R)$ in $O(T)$ time."),
            *prob("30.8", "Structured State-Space Sequence Models (S4 / Mamba) vs. Linear Kalman Dynamics",
                  r"Explain how modern deep-learning State-Space Models ($h_{t} = \bar{A}h_{t-1} + \bar{B}x_{t}$, $y_{t} = C h_{t}$) combine recurrent $O(1)$-per-token inference with parallel $O(N\log N)$ FFT training.",
                  r"Unrolling the linear recurrence from $h_{0} = 0$ yields $y_{t} = \sum_{k=0}^{t} (C \bar{A}^{k} \bar{B}) x_{t-k} = (\bar{K} * x)_{t}$, a pure causal convolution with impulse kernel $\bar{K}_{k} = C \bar{A}^{k} \bar{B}$. Training evaluates the full sequence in parallel via FFT convolution in $O(N\log N)$ (Ch. 13), while autoregressive generation steps the state $h_{t}$ recurrently in $O(1)$ per token (just like a Kalman filter) without quadratic Transformer KV-cache memory!"),
        ],
    }

    return make_chapter(
        30,
        "Financial Time Series, State-Space Models & Kalman Filtering",
        "Why Stationarity, Cointegration, GARCH Volatility & Recursive Kalman Filtering Power Econometrics, Trading & Sequence AI",
        r"Real-world financial, physical, and sensor data arrive sequentially with autocorrelation, regime shifts, and measurement noise. We build from Wold's Decomposition, ARMA/ARIMA, and Engle–Granger cointegration to Bollerslev's GARCH(1,1) volatility clustering, exact MMSE Kalman filtering, and modern State-Space Models (S4/Mamba).",
        st,
        [s1, s2, s3, s4],
    )


def append_volume5(volumes, chapters):
    """Append Volume V and Chapters 23–30 seamlessly to the treatise structure."""
    if not any(v.get("id") == 5 for v in volumes):
        volumes.append({
            "id": 5,
            "roman": "V",
            "name": "Pure Mathematics, Discrete Structures, Geometry & Time Series",
            "blurb": (
                "Number Theory & Cryptography · Abstract Algebra & Galois Theory · "
                "Graph Theory & Network Flows · Functional Analysis · Complex Analysis · "
                "Topology, Manifolds & Lie Groups · PDEs & Game Theory · Time Series & Kalman Filtering"
            ),
            "chapters": [23, 24, 25, 26, 27, 28, 29, 30],
        })
    existing = {c["num"] for c in chapters}
    for builder in (ch23, ch24, ch25, ch26, ch27, ch28, ch29, ch30):
        c = builder()
        if c["num"] not in existing:
            chapters.append(c)
