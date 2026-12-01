#!/usr/bin/env python3
"""Integrate all remaining Encyclopedia topics from TheUnabridgedEncyclopediaofMathematics.pdf
into assets/data/treatise.js as Chapters 31-35 (Volume V expansion) — idempotent & KaTeX-clean.

Adds five complete, proof-driven chapters with Symbol Decoders, Plain-English Intuition,
Concrete Numerical Walkthroughs, Common Pitfalls, Formal Theorems & Proofs, Worked Examples,
Tiered Mastery Problems, and Figure 17 (extracted directly from the Encyclopedia PDF):
  Ch. 31 — Mathematical Logic, Boolean Algebra & Cardinality
  Ch. 32 — Calculus of Variations, Laplace Transforms & Dynamical Systems
  Ch. 33 — Lebesgue Measure, Mathematical Statistics, Martingales & Causal Inference
  Ch. 34 — Algebraic Topology, Algebraic Geometry & Category Theory
  Ch. 35 — Computability, Complexity Theory, Gödel Incompleteness & Deterministic Chaos
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)

from enhancements import md_runs, para, display, sol, proof, verify  # noqa: E402

TREATISE_JS = os.path.join(ROOT, "assets", "data", "treatise.js")


def bullet(text):
    return {"type": "bullet", "runs": md_runs(text)}


def tier(title):
    return {"type": "tier", "title": title}


def figure(num, src, caption):
    return {"type": "figure", "num": num, "src": src, "caption": md_runs(caption)}


def intuition(text):
    return {"type": "intuition", "runs": md_runs(text)}


def walkthrough(title, steps):
    return {"type": "walkthrough", "title": title, "steps": [md_runs(s) for s in steps]}


def pitfall(text):
    return {"type": "pitfall", "runs": md_runs(text)}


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
# CHAPTER 31 — MATHEMATICAL LOGIC, BOOLEAN ALGEBRA & CARDINALITY
# =========================================================================

def ch31():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"$P \implies Q$",
             r"Material implication: false ONLY when $P$ is true and $Q$ is false; logically identical to $\neg P \lor Q$.",
             r"Contrapositive: $(P \implies Q) \iff (\neg Q \implies \neg P)$."],
            [r"$\forall x,\; \exists y$",
             r"Universal ('for all') and existential ('there exists') quantifiers; negating flips every quantifier.",
             r"$\neg(\forall x\, P(x)) \iff \exists x\, \neg P(x)$."],
            [r"$\aleph_{0},\; \mathfrak{c}$",
             r"Countable infinity $|\mathbb{N}| = \aleph_{0}$ vs. continuum cardinality $|\mathbb{R}| = 2^{\aleph_{0}} = \mathfrak{c}$.",
             r"$|\mathbb{Q}| = \aleph_{0}$ is countable, while $|\mathbb{R}| = \mathfrak{c} > \aleph_{0}$."],
            [r"$\lceil n / k \rceil$",
             r"Pigeonhole lower bound: placing $n$ objects into $k$ boxes guarantees a box with at least $\lceil n/k \rceil$ items.",
             r"Among $13$ people, at least $\lceil 13/12 \rceil = 2$ share a birth month."],
        ],
    )

    s1 = {
        "num": "31.1",
        "title": "Propositional Logic, Quantifiers, Boolean Algebra & Proof Architecture",
        "blocks": [
            intuition(r"Think of propositional logic as the exact circuit board of mathematical truth. Every compound statement is built from atomic propositions wired by $\neg, \land, \lor, \implies, \iff$, and every valid proof is simply a certified path that preserves truth from axioms to conclusions."),
            para(r"A propositional formula is a tautology if it evaluates to True under every truth assignment, and a contradiction if it is always False. Material implication $P \implies Q$ is equivalent to $\neg P \lor Q$ and shares the exact same truth table as its contrapositive $\neg Q \implies \neg P$, whereas its converse $Q \implies P$ is logically independent."),
            display(r"$\neg(P \land Q) \equiv (\neg P) \lor (\neg Q), \qquad \neg(P \lor Q) \equiv (\neg P) \land (\neg Q), \qquad \neg(P \implies Q) \equiv P \land \neg Q.$"),
            bullet(r"First-Order Quantifier Negation: Passing a negation across nested quantifiers flips every $\forall$ to $\exists$ and vice versa: $\neg(\forall \varepsilon > 0\; \exists \delta > 0\; P(\varepsilon,\delta)) \iff \exists \varepsilon > 0\; \forall \delta > 0\; \neg P(\varepsilon,\delta)$."),
            bullet(r"Five Canonical Proof Strategies: (1) Direct Proof ($P \implies \dots \implies Q$); (2) Contrapositive ($\neg Q \implies \neg P$); (3) Proof by Contradiction ($P \land \neg Q \implies \bot$); (4) Strong Induction ($P(n_{0}),\dots,P(k) \implies P(k+1)$); and (5) The Generalized Pigeonhole Principle (at least $\lceil n/k \rceil$ objects share a box)."),
            walkthrough("Negating an $\\varepsilon\\text{--}\\delta$ Continuity Statement Step by Step", [
                r"Start with continuity at $a$: $\forall \varepsilon > 0,\; \exists \delta > 0,\; \forall x,\; (|x - a| < \delta \implies |f(x) - f(a)| < \varepsilon)$.",
                r"Push $\neg$ inside the three quantifiers: $\exists \varepsilon > 0,\; \forall \delta > 0,\; \exists x,\; \neg(|x - a| < \delta \implies |f(x) - f(a)| < \varepsilon)$.",
                r"Apply $\neg(A \implies B) \equiv A \land \neg B$: there exists a bad tolerance $\varepsilon > 0$ such that for every $\delta > 0$, some point $x$ satisfies $|x - a| < \delta$ yet $|f(x) - f(a)| \geq \varepsilon$."
            ]),
            pitfall(r"Vacuous Truth Trap: An implication $P \implies Q$ is automatically TRUE whenever $P$ is false (for example, $\forall x \in \emptyset,\; x^{2} < 0$ is vacuously true). Never confuse 'cannot be disproved' with 'false' when the domain is empty."),
        ],
    }

    s2 = {
        "num": "31.2",
        "title": "Infinite Cardinality, Cantor's Diagonal Theorem & Schröder–Bernstein",
        "blocks": [
            intuition(r"Not all infinities are the same size. Two sets have the same cardinality if you can pair their elements one-to-one like dancers on a floor with nobody left over. Integers and fractions pair up cleanly with $\{1, 2, 3, \dots\}$, yet real numbers explode past any list you could ever write down."),
            para(r"A set $A$ is countable if there exists a bijection $A \leftrightarrow \mathbb{N}$ (cardinality $\aleph_{0}$). Surprisingly, $\mathbb{Z}$, $\mathbb{N} \times \mathbb{N}$, and the rationals $\mathbb{Q}$ are all countable (enumerable via Cantor's diagonal zigzag). By contrast, Cantor's Theorem proves that the power set $\mathcal{P}(A)$ always has strictly larger cardinality than $A$ — generating an infinite hierarchy of distinct infinities $\aleph_{0} < 2^{\aleph_{0}} < 2^{2^{\aleph_{0}}} < \cdots$."),
            display(r"$|A| < |\mathcal{P}(A)| \quad \forall \text{ sets } A, \qquad |\mathbb{N}| = |\mathbb{Z}| = |\mathbb{Q}| = \aleph_{0} < |\mathbb{R}| = 2^{\aleph_{0}} = \mathfrak{c}.$"),
            walkthrough("Counting All Rationals vs. Breaking Any List of Reals", [
                r"To show $\mathbb{Q}_{>0}$ is countable, place $p/q$ at grid cell $(p, q)$ and snake diagonally along $p + q = 2, 3, 4, \dots$, skipping duplicates: $1/1, 1/2, 2/1, 1/3, 3/1, \dots$. Every positive fraction receives a finite index.",
                r"Now suppose someone claims to list every real in $(0, 1)$ as $r_{1}, r_{2}, r_{3}, \dots$ in decimal digits $r_{k} = 0.d_{k1}d_{k2}d_{k3}\dots$.",
                r"Construct $x = 0.b_{1}b_{2}b_{3}\dots$ where $b_{k} = 5$ if $d_{kk} \neq 5$ and $b_{k} = 4$ if $d_{kk} = 5$. Then $x$ differs from $r_{k}$ in digit $k$ for every $k \geq 1$, so $x$ is missing from the list!"
            ]),
            pitfall(r"In decimal diagonalization, avoid choosing digits $0$ or $9$ when flipping $d_{kk}$, because $0.4999\dots = 0.5000\dots$ represents the same real number! Restricting flipped digits to $\{4, 5\}$ eliminates non-unique decimal representations completely."),
            *thm(
                "31.1",
                "Cantor's Diagonal Uncountability Theorem & Power-Set Hierarchy",
                [
                    para(r"For every set $A$ (finite or infinite), no function $f: A \to \mathcal{P}(A)$ can be surjective; consequently $|A| < |\mathcal{P}(A)|$."),
                ],
                "Diagonal Subset Contradiction",
                r"Suppose for contradiction that $f: A \to \mathcal{P}(A)$ is surjective. Define the diagonal subset $D = \{a \in A : a \notin f(a)\} \in \mathcal{P}(A)$. Because $f$ is surjective, there exists $a^{*} \in A$ with $f(a^{*}) = D$. Testing membership of $a^{*}$ in $D$ yields $a^{*} \in D \iff a^{*} \notin f(a^{*}) = D$, a logical contradiction! Hence no surjection exists, and since $a \mapsto \{a\}$ injects $A$ into $\mathcal{P}(A)$, $|A| < |\mathcal{P}(A)|$. $\blacksquare$"
            ),
            *thm(
                "31.2",
                "Cantor–Schröder–Bernstein Theorem (Cardinal Antisymmetry)",
                [
                    para(r"If there exist injections $f: A \hookrightarrow B$ and $g: B \hookrightarrow A$, then there exists a bijection $h: A \leftrightarrow B$."),
                ],
                "Knaster–Tarski Partition Construction",
                r"Define the monotone operator $\Phi: \mathcal{P}(A) \to \mathcal{P}(A)$ by $\Phi(S) = A \setminus g(B \setminus f(S))$. Since $S_{1} \subseteq S_{2} \implies f(S_{1}) \subseteq f(S_{2}) \implies B \setminus f(S_{2}) \subseteq B \setminus f(S_{1}) \implies \Phi(S_{1}) \subseteq \Phi(S_{2})$, taking $S^{*} = \bigcap \{S \subseteq A : \Phi(S) \subseteq S\}$ yields a fixed point $S^{*} = A \setminus g(B \setminus f(S^{*}))$. Define $h(a) = f(a)$ for $a \in S^{*}$ and $h(a) = g^{-1}(a)$ for $a \in A \setminus S^{*} = g(B \setminus f(S^{*}))$. Because $f(S^{*})$ and $B \setminus f(S^{*})$ partition $B$, $h: A \to B$ is an explicit bijection! $\blacksquare$"
            ),
        ],
    }

    s3 = {
        "num": "31.3",
        "title": "Worked Examples (31.1 – 31.3)",
        "blocks": [
            *ex(
                "31.1",
                "Proof by Contradiction: Irrationality of √2 & Infinitude of Primes",
                r"Prove by contradiction that (a) $\sqrt{2} \notin \mathbb{Q}$, and (b) there exist infinitely many prime numbers.",
                [
                    sol(r"(a) Assume $\sqrt{2} = p/q$ in lowest terms ($\gcd(p, q) = 1$). Squaring gives $p^{2} = 2q^{2}$, so $2 \mid p^{2} \implies 2 \mid p$. Writing $p = 2k$ gives $4k^{2} = 2q^{2} \implies q^{2} = 2k^{2} \implies 2 \mid q$, contradicting $\gcd(p, q) = 1$. Hence $\sqrt{2} \notin \mathbb{Q}$. (b) Assume finitely many primes $p_{1}, \dots, p_{n}$ exist and set $N = p_{1}p_{2}\cdots p_{n} + 1 > 1$. No $p_{i}$ divides $N$ (each leaves remainder $1$), yet $N > 1$ must have a prime divisor $q$, contradicting completeness of the list!"),
                ]
            ),
            *ex(
                "31.2",
                "Contrapositive & Strong Induction on Postage Stamps",
                r"Prove by strong induction that every integer amount $n \geq 8$ cents can be formed using only $3$-cent and $5$-cent stamps.",
                [
                    sol(r"Base cases: $8 = 3 + 5$, $9 = 3 + 3 + 3$, $10 = 5 + 5$. Inductive hypothesis: assume every $m$ with $8 \leq m \leq k$ ($k \geq 10$) is achievable. For $k + 1 \geq 11$, note $k - 2 \geq 8$, so by the strong inductive hypothesis $k - 2$ is achievable; adding one $3$-cent stamp produces $(k - 2) + 3 = k + 1$. $\blacksquare$"),
                ]
            ),
            *ex(
                "31.3",
                "Explicit Bijection Between Open Interval (0, 1) and Closed Interval [0, 1]",
                r"Construct an explicit bijection between $[0, 1]$ and $(0, 1)$ without invoking the Axiom of Choice.",
                [
                    sol(r"Pick the countable sequence $S = \{0, 1, \frac{1}{2}, \frac{1}{3}, \frac{1}{4}, \dots\} \subset [0, 1]$ and shift every element of $S$ two slots to the right: map $0 \mapsto \frac{1}{2}$, $1 \mapsto \frac{1}{3}$, $\frac{1}{n} \mapsto \frac{1}{n+2}$ for $n \geq 2$, and leave every $x \notin S$ fixed ($f(x) = x$). Every point of $(0, 1)$ has a unique preimage in $[0, 1]$, yielding an explicit bijection!"),
                ]
            ),
        ],
    }

    s4 = {
        "num": "31.4",
        "title": "Graded Mastery Problems (31.1 – 31.6)",
        "blocks": [
            tier("Tier 1: Core Logic & Proof Drills"),
            *prob("31.1", "Tautology Verification via Boolean Algebra",
                  r"Prove algebraically that $((P \implies Q) \land (Q \implies R)) \implies (P \implies R)$ (hypothetical syllogism) is a tautology.",
                  r"Rewrite $A \implies B \equiv \neg A \lor B$. Assuming the antecedent holds and $P$ is True: $P \implies Q$ forces $Q$ True, and $Q \implies R$ forces $R$ True, so $P \implies R$ is True. Whenever $P$ is False, $P \implies R$ is vacuously True. Hence no truth assignment can falsify the implication."),
            *prob("31.2", "Pigeonhole Subsets with Identical Sums",
                  r"Show that among any $10$ distinct integers chosen from $\{1, 2, \dots, 100\}$, there exist two disjoint non-empty subsets with the exact same sum.",
                  r"There are $2^{10} - 1 = 1023$ non-empty subsets, while every subset sum lies in $\{1, 2, \dots, 91+92+\dots+100\} = \{1, \dots, 955\}$. By Pigeonhole ($1023 > 955$), two distinct subsets $A, B$ share the same sum; deleting $A \cap B$ from both leaves disjoint non-empty subsets with identical sums!"),
            tier("Tier 2: Infinite Cardinality & Set Bijections"),
            *prob("31.3", "Countability of Finite Binary Strings",
                  r"Prove that the set $\{0, 1\}^{*} = \bigcup_{n=0}^{\infty} \{0, 1\}^{n}$ of all finite binary strings is countable, whereas $\{0, 1\}^{\mathbb{N}}$ (infinite binary sequences) is uncountable.",
                  r"For $\{0, 1\}^{*}$, prepend a leading $1$ to any string $w$ and read $1w$ in base $2$: this gives an explicit bijection $\{0, 1\}^{*} \leftrightarrow \mathbb{N}_{\geq 1}$. By contrast, $\{0, 1\}^{\mathbb{N}}$ is in bijection with $\mathcal{P}(\mathbb{N})$ via indicator functions, so $|\{0, 1\}^{\mathbb{N}}| = 2^{\aleph_{0}} > \aleph_{0}$ by Cantor's Theorem."),
            *prob("31.4", "Space-Filling Cardinality |R²| = |R|",
                  r"Prove that the 2D plane $\mathbb{R}^{2}$ has the exact same cardinality as the 1D line $\mathbb{R}$.",
                  r"It suffices to match $(0, 1)^{2}$ with $(0, 1)$. Using non-terminating binary expansions (no trailing zeros), interleave bits $(0.a_{1}a_{2}\dots, 0.b_{1}b_{2}\dots) \mapsto 0.a_{1}b_{1}a_{2}b_{2}\dots$ for an injection $(0, 1)^{2} \hookrightarrow (0, 1)$; pairing with the trivial injection $x \mapsto (x, 0.5)$ yields a bijection by Cantor–Schröder–Bernstein!"),
            tier("Tier 3: Challenge & Research Extensions"),
            *prob("31.5", "Countability of Algebraic Numbers & Existence of Transcendentals",
                  r"Prove that the set $\overline{\mathbb{Q}}$ of all algebraic numbers (complex roots of non-zero integer polynomials) is countable, proving almost every real number is transcendental.",
                  r"Each polynomial $P(x) = \sum_{k=0}^{d} a_{k}x^{k} \in \mathbb{Z}[x]$ has height $H(P) = d + \sum |a_{k}|$. For each integer $h \geq 1$, only finitely many polynomials have $H(P) = h$, and each has at most $d \leq h$ roots. A countable union of finite sets is countable, so $|\overline{\mathbb{Q}}| = \aleph_{0} < \mathfrak{c} = |\mathbb{R}|$."),
            *prob("31.6", "Symmetric + Transitive Does Not Imply Reflexive",
                  r"Find the exact flaw in the famous fake proof: 'If $R$ is symmetric and transitive, then $aRb \implies bRa \implies aRa$, so $R$ is reflexive.'",
                  r"The step 'pick $b$ such that $aRb$' silently assumes every $a \in A$ has at least one neighbor! Counterexample: $A = \{1, 2\}$ with $R = \{(1, 1)\}$ is symmetric and transitive, yet $(2, 2) \notin R$ because $2$ is isolated."),
        ],
    }

    return make_chapter(
        31,
        "Mathematical Logic, Boolean Algebra & Cardinality",
        "Why Formal Logic & Cardinality Anchor Every Proof",
        r"Every theorem in mathematics rests on two pillars: airtight deductive logic (quantifiers, contrapositives, induction, and contradiction) and precise control of infinite sets. Mastering both eliminates subtle proof bugs and reveals why $\mathbb{R}$ is infinitely richer than $\mathbb{Q}$.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 32 — CALCULUS OF VARIATIONS, LAPLACE TRANSFORMS & DYNAMICAL SYSTEMS
# =========================================================================

def ch32():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"$J[y] = \int_{a}^{b} L(x, y, y')\,dx$",
             r"A functional taking an entire curve $y(x)$ and returning a single scalar (length, time, or physical action).",
             r"Arc length functional: $L = \sqrt{1 + (y')^{2}}$."],
            [r"$\frac{\partial L}{\partial y} - \frac{d}{dx}\frac{\partial L}{\partial y'} = 0$",
             r"The Euler–Lagrange equation — the infinite-dimensional analogue of $f'(x) = 0$ for optimal curves.",
             r"For $L = \sqrt{1 + (y')^{2}}$, yields $y'' = 0$ (straight lines!)."],
            [r"$\mathcal{L}\{f\}(s) = \int_{0}^{\infty} e^{-st} f(t)\,dt$",
             r"Laplace transform turning differential equations in time $t$ into algebraic equations in frequency $s$.",
             r"$\mathcal{L}\{f'\}(s) = sF(s) - f(0)$."],
            [r"$\dot{x} = Ax \implies x(t) = e^{At}x_{0}$",
             r"Matrix exponential solving coupled linear ODE systems; stable iff $\operatorname{Re}(\lambda_{i}(A)) < 0$.",
             r"For $A = \begin{pmatrix}0 & -1 \\ 1 & 0\end{pmatrix}$, $e^{At}$ is pure rotation."],
        ],
    )

    s1 = {
        "num": "32.1",
        "title": "Frenet–Serret Curves, Euler–Lagrange Variations & Noether's Theorem",
        "blocks": [
            intuition(r"Ordinary calculus finds the single best point $x^{*}$ minimizing a function $f(x)$. The Calculus of Variations finds the single best CURVE $y^{*}(x)$ minimizing a global cost — whether that is the shortest geodesic on a curved planet, the fastest slide under gravity (the Brachistochrone), or the trajectory of light and quantum fields!"),
            para(r"For a unit-speed space curve $\gamma(s)$ in $\mathbb{R}^{3}$, the moving Frenet–Serret orthonormal frame $\{T, N, B\}$ tracks turning (curvature $\kappa = \|T'(s)\|$) and out-of-plane twisting (torsion $\tau$) via the skew-symmetric ODE system $T' = \kappa N$, $N' = -\kappa T + \tau B$, $B' = -\tau N$. For variational optimization of $J[y] = \int_{a}^{b} L(x, y, y')\,dx$ with fixed endpoints $y(a), y(b)$, setting the first variation $\delta J = 0$ yields the Euler–Lagrange equation:"),
            display(r"$\frac{\partial L}{\partial y} - \frac{d}{dx}\!\left(\frac{\partial L}{\partial y'}\right) = 0, \qquad \text{Beltrami Identity (if } \partial_{x}L = 0\text{): } L - y'\frac{\partial L}{\partial y'} = C.$"),
            bullet(r"Noether's Theorem (Symmetry $\iff$ Conservation): Whenever the action $J[q] = \int L(q, \dot{q}, t)\,dt$ is invariant under a continuous 1-parameter symmetry group, there exists an exact conserved quantity along every extremal trajectory: time-translation invariance yields Energy conservation, space-translation yields Momentum, and rotational invariance yields Angular Momentum!"),
            walkthrough("Proving Straight Lines Minimize Euclidean Distance via Euler–Lagrange", [
                r"The arc length of a smooth curve $y(x)$ between $(a, y_{a})$ and $(b, y_{b})$ is $J[y] = \int_{a}^{b} \sqrt{1 + (y')^{2}}\,dx$, so $L(x, y, y') = \sqrt{1 + (y')^{2}}$.",
                r"Since $L$ does not depend explicitly on $y$, $\frac{\partial L}{\partial y} = 0$, reducing Euler–Lagrange to $\frac{d}{dx}\!\left(\frac{y'}{\sqrt{1+(y')^{2}}}\right) = 0$.",
                r"Therefore $\frac{y'}{\sqrt{1+(y')^{2}}} = c$ (constant), which forces $y'(x) = m$ (constant) and hence $y(x) = mx + b$ — a straight line!"
            ]),
            pitfall(r"Euler–Lagrange is a NECESSARY stationarity condition ($\delta J = 0$), just like $f'(x) = 0$ in 1D calculus — an extremal curve can be a minimum, maximum, or saddle (like the long great-circle arc on a sphere past conjugate points)."),
            *thm(
                "32.1",
                "Derivation of the Euler–Lagrange Equation via First Variation δJ = 0",
                [
                    para(r"If $y \in C^{2}([a, b])$ extremizes $J[y] = \int_{a}^{b} L(x, y, y')\,dx$ subject to fixed endpoints $y(a) = y_{a}$ and $y(b) = y_{b}$, then $y$ satisfies $\frac{\partial L}{\partial y} - \frac{d}{dx}\frac{\partial L}{\partial y'} = 0$ on $[a, b]$."),
                ],
                "Perturbation & Integration by Parts",
                r"Pick any smooth perturbation $\eta \in C^{2}([a, b])$ with $\eta(a) = \eta(b) = 0$, and form the scalar function $g(\varepsilon) = J[y + \varepsilon \eta]$. Since $\varepsilon = 0$ is an extremum, $g'(0) = 0$. Differentiating under the integral sign gives $0 = \int_{a}^{b}\!\left(\frac{\partial L}{\partial y}\eta + \frac{\partial L}{\partial y'}\eta'\right)dx$. Integrating the second term by parts yields $\left[\frac{\partial L}{\partial y'}\eta\right]_{a}^{b} - \int_{a}^{b}\frac{d}{dx}\!\left(\frac{\partial L}{\partial y'}\right)\eta\,dx$. The boundary term vanishes because $\eta(a) = \eta(b) = 0$, leaving $\int_{a}^{b}\!\left(\frac{\partial L}{\partial y} - \frac{d}{dx}\frac{\partial L}{\partial y'}\right)\eta(x)\,dx = 0$ for all smooth $\eta$. By the Fundamental Lemma of Calculus of Variations, the bracketed integrand must vanish identically! $\blacksquare$"
            ),
        ],
    }

    s2 = {
        "num": "32.2",
        "title": "Laplace Transforms, Matrix Exponentials & Lyapunov Dynamical Stability",
        "blocks": [
            intuition(r"The Laplace transform is an algebraic fast-forward button for linear differential equations: it turns messy derivatives and step/impulse inputs into simple polynomials in $s$, lets you solve by partial fractions, and transforms back to the exact time-domain motion."),
            para(r"For $f(t)$ of exponential order on $[0, \infty)$, the unilateral Laplace transform $F(s) = \mathcal{L}\{f\}(s) = \int_{0}^{\infty} e^{-st}f(t)\,dt$ converts differentiation into multiplication by $s$ and convolution $(f * g)(t) = \int_{0}^{t} f(\tau)g(t-\tau)\,d\tau$ into pointwise product $F(s)G(s)$:"),
            display(r"$\mathcal{L}\{1\} = \frac{1}{s}, \quad \mathcal{L}\{t^{n}\} = \frac{n!}{s^{n+1}}, \quad \mathcal{L}\{e^{at}\} = \frac{1}{s-a}, \quad \mathcal{L}\{\sin\omega t\} = \frac{\omega}{s^{2}+\omega^{2}}, \quad \mathcal{L}\{\delta(t-a)\} = e^{-as}.$"),
            para(r"For coupled linear systems $\dot{x} = Ax$ ($x \in \mathbb{R}^{n}$), the unique trajectory is $x(t) = e^{At}x_{0}$ where $e^{At} = \sum_{k=0}^{\infty} \frac{t^{k}}{k!}A^{k} = \mathcal{L}^{-1}\{(sI - A)^{-1}\}$. For nonlinear systems $\dot{x} = f(x)$ around an equilibrium $f(x^{*}) = 0$, Lyapunov's Direct Method certifies global/local stability without solving the ODE: if there exists a positive-definite energy function $V(x) > 0$ ($V(x^{*}) = 0$) whose orbital derivative $\dot{V}(x) = \nabla V(x)\cdot f(x) \leq 0$ (strictly $< 0$ for asymptotic stability), trajectories can never escape!"),
            walkthrough("Classifying 2D Linear Phase Portraits via Trace τ and Determinant Δ", [
                r"For $\dot{x} = Ax$ with $A \in \mathbb{R}^{2\times 2}$, let $\tau = \operatorname{tr}(A) = \lambda_{1} + \lambda_{2}$ and $\Delta = \det(A) = \lambda_{1}\lambda_{2}$.",
                r"If $\Delta < 0$, the eigenvalues have opposite signs $\implies$ Saddle point (unstable).",
                r"If $\Delta > 0$ and $\tau < 0$, both eigenvalues have negative real parts $\implies$ Stable Node ($\tau^{2} \geq 4\Delta$) or Stable Spiral ($\tau^{2} < 4\Delta$). If $\Delta > 0$ and $\tau = 0$, purely imaginary eigenvalues give a neutrally stable Center!"
            ]),
            pitfall(r"For a nonlinear system $\dot{x} = f(x)$, the Jacobian linearization $Df(x^{*})$ correctly predicts local phase topology ONLY when $x^{*}$ is hyperbolic ($\operatorname{Re}(\lambda_{i}) \neq 0$, Hartman–Grobman Theorem). When eigenvalues are purely imaginary ($\tau = 0, \Delta > 0$), tiny nonlinear terms can turn a linearized center into a stable or unstable spiral!"),
            *thm(
                "32.2",
                "Laplace Derivative Rule & Exact Matrix Exponential Resolution",
                [
                    para(r"For smooth $f$ of exponential order, $\mathcal{L}\{f'\}(s) = sF(s) - f(0)$ and $\mathcal{L}\{f''\}(s) = s^{2}F(s) - sf(0) - f'(0)$. For $\dot{x} = Ax$, taking Laplace transforms gives $X(s) = (sI - A)^{-1}x_{0}$."),
                ],
                "Integration by Parts",
                r"Integrate $\mathcal{L}\{f'\}(s) = \int_{0}^{\infty} e^{-st}f'(t)\,dt$ by parts with $u = e^{-st}$ and $dv = f'(t)\,dt$: $\left[e^{-st}f(t)\right]_{0}^{\infty} + s\int_{0}^{\infty} e^{-st}f(t)\,dt$. For $\operatorname{Re}(s)$ exceeding the exponential growth rate of $f$, the upper boundary vanishes, leaving $-f(0) + sF(s)$. Iterating once more on $f'$ gives $s(sF(s) - f(0)) - f'(0) = s^{2}F(s) - sf(0) - f'(0)$. Applying componentwise to $\dot{x} = Ax$ yields $sX(s) - x_{0} = AX(s) \implies (sI - A)X(s) = x_{0}$. $\blacksquare$"
            ),
        ],
    }

    s3 = {
        "num": "32.3",
        "title": "Worked Examples (32.1 – 32.3)",
        "blocks": [
            *ex(
                "32.1",
                "Curvature & Torsion of a Circular Helix",
                r"Compute the constant curvature $\kappa$ and torsion $\tau$ of the circular helix $\gamma(t) = (a\cos t,\; a\sin t,\; bt)$ with $a > 0$.",
                [
                    sol(r"Speed is $\|\gamma'(t)\| = \sqrt{a^{2} + b^{2}} = c$, so arc length is $s = ct$. Unit tangent $T = \frac{1}{c}(-a\sin t, a\cos t, b)$. Differentiating with respect to $s$ ($\frac{d}{ds} = \frac{1}{c}\frac{d}{dt}$) gives $T'(s) = \frac{1}{c^{2}}(-a\cos t, -a\sin t, 0)$, so $\kappa = \|T'(s)\| = \frac{a}{a^{2} + b^{2}}$ and $N = (-\cos t, -\sin t, 0)$. The binormal is $B = T \times N = \frac{1}{c}(b\sin t, -b\cos t, a)$, giving $B'(s) = \frac{b}{c^{2}}(\cos t, \sin t, 0) = -\frac{b}{a^{2}+b^{2}}N$, hence $\tau = \frac{b}{a^{2} + b^{2}}$."),
                ]
            ),
            *ex(
                "32.2",
                "Laplace Solution of an Undamped Resonant Oscillator",
                r"Solve $y'' + \omega^{2} y = \cos(\omega t)$ with $y(0) = 0, y'(0) = 0$ using Laplace transforms.",
                [
                    sol(r"Transform both sides: $(s^{2} + \omega^{2})Y(s) = \frac{s}{s^{2} + \omega^{2}} \implies Y(s) = \frac{s}{(s^{2} + \omega^{2})^{2}}$. Recall $-\frac{d}{ds}\!\left(\frac{1}{s^{2}+\omega^{2}}\right) = \frac{2s}{(s^{2}+\omega^{2})^{2}}$ and $\mathcal{L}\{t f(t)\} = -F'(s)$. Since $\mathcal{L}^{-1}\{\frac{\omega}{s^{2}+\omega^{2}}\} = \sin(\omega t)$, we get $y(t) = \frac{t}{2\omega}\sin(\omega t)$ — unbounded secular resonance growth!"),
                ]
            ),
            *ex(
                "32.3",
                "Lyapunov Stability Proof for a Nonlinear Damped Pendulum",
                r"Prove that the origin $(\theta, \dot{\theta}) = (0, 0)$ of the damped pendulum $\ddot{\theta} + c\dot{\theta} + \sin\theta = 0$ ($c > 0$) is asymptotically stable.",
                [
                    sol(r"Choose mechanical energy $V(\theta, \omega) = \frac{1}{2}\omega^{2} + (1 - \cos\theta)$, which satisfies $V(0, 0) = 0$ and $V > 0$ for $0 < |\theta| < \pi$. Along trajectories, $\dot{V} = \omega\dot{\omega} + \omega\sin\theta = \omega(-c\omega - \sin\theta) + \omega\sin\theta = -c\omega^{2} \leq 0$. The only complete trajectory where $\omega \equiv 0$ is $\theta \equiv 0$, so by LaSalle's Invariance Principle all nearby trajectories converge asymptotically to $(0, 0)$!"),
                ]
            ),
        ],
    }

    s4 = {
        "num": "32.4",
        "title": "Graded Mastery Problems (32.1 – 32.6)",
        "blocks": [
            tier("Tier 1: Calculus of Variations & Classical Curves"),
            *prob("32.1", "Brachistochrone Problem Setup via Beltrami Identity",
                  r"A bead slides frictionlessly from $(0, 0)$ to $(x_{1}, y_{1})$ under gravity ($v = \sqrt{2gy}$). Show the time functional reduces to the cycloid ODE $y(1 + (y')^{2}) = C$.",
                  r"Travel time is $T[y] = \int \frac{\sqrt{1+(y')^{2}}}{\sqrt{2gy}}\,dx$. Since $L = \sqrt{\frac{1+(y')^{2}}{y}}$ has no explicit $x$, Beltrami gives $L - y'\frac{\partial L}{\partial y'} = \frac{1}{\sqrt{y(1+(y')^{2})}} = k \implies y(1 + (y')^{2}) = C$. Substituting $y = \frac{C}{2}(1 - \cos\theta)$ integrates to the inverted cycloid!"),
            *prob("32.2", "Minimal Surface of Revolution (Catenoid)",
                  r"Minimize surface area $2\pi\int y\sqrt{1+(y')^{2}}\,dx$ between two coaxial rings.",
                  r"Beltrami gives $\frac{y}{\sqrt{1+(y')^{2}}} = c \implies y' = \sqrt{(y/c)^{2} - 1}$, whose exact solution is the hyperbolic cosine catenary $y(x) = c\cosh\!\left(\frac{x - x_{0}}{c}\right)$."),
            tier("Tier 2: Laplace Transforms & ODE Systems"),
            *prob("32.3", "Matrix Exponential of a Defective Jordan Block",
                  r"Compute $e^{At}$ explicitly for $A = \begin{pmatrix}\lambda & 1 \\ 0 & \lambda\end{pmatrix}$.",
                  r"Split $A = \lambda I + N$ where $N = \begin{pmatrix}0 & 1 \\ 0 & 0\end{pmatrix}$ commutes with $\lambda I$ and satisfies $N^{2} = 0$. Hence $e^{At} = e^{\lambda t I}e^{Nt} = e^{\lambda t}(I + tN) = e^{\lambda t}\begin{pmatrix}1 & t \\ 0 & 1\end{pmatrix}$."),
            *prob("32.4", "Laplace Convolution Theorem Application",
                  r"Use convolution to invert $H(s) = \frac{1}{s(s + a)}$ ($a > 0$).",
                  r"Write $H(s) = \frac{1}{s}\cdot\frac{1}{s+a} = \mathcal{L}\{1\}\cdot\mathcal{L}\{e^{-at}\}$. By convolution, $h(t) = \int_{0}^{t} 1\cdot e^{-a\tau}\,d\tau = \frac{1 - e^{-at}}{a}$."),
            tier("Tier 3: Nonlinear Dynamics & Conservation Laws"),
            *prob("32.5", "Noether's Theorem for Central Force Angular Momentum",
                  r"For $L(r, \theta, \dot{r}, \dot{\theta}) = \frac{1}{2}m(\dot{r}^{2} + r^{2}\dot{\theta}^{2}) - U(r)$, identify the cyclic coordinate and conserved quantity.",
                  r"Because $\theta$ does not appear in $L$ ($\partial L/\partial\theta = 0$, rotational symmetry), Euler–Lagrange yields $\frac{d}{dt}\!\left(\frac{\partial L}{\partial\dot{\theta}}\right) = 0 \implies m r^{2}\dot{\theta} = \text{const}$ — Kepler's Second Law of conserved angular momentum!"),
            *prob("32.6", "Poincaré–Bendixson Limit Cycle in Polar Coordinates",
                  r"Show that $\dot{r} = r(1 - r^{2})$, $\dot{\theta} = 1$ possesses a globally attracting limit cycle on $r = 1$.",
                  r"For $0 < r < 1$, $\dot{r} > 0$ (spirals outward); for $r > 1$, $\dot{r} < 0$ (spirals inward); on $r = 1$, $\dot{r} = 0$ and $\dot{\theta} = 1$ traces a periodic unit circle orbit attracting every non-zero initial state."),
        ],
    }

    return make_chapter(
        32,
        "Calculus of Variations, Laplace Transforms & Dynamical Systems",
        "From Optimal Curves to Frequency-Domain Physics & Stability",
        r"The Calculus of Variations extends differentiation from numbers to entire functions via the Euler–Lagrange equation and Noether's symmetry theorem, while Laplace transforms and Lyapunov functions unlock exact closed-form dynamics and stability guarantees for linear and nonlinear ODE systems.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 33 — LEBESGUE MEASURE, MATHEMATICAL STATISTICS, MARTINGALES & CAUSALITY
# =========================================================================

def ch33():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"$(\Omega, \mathcal{F}, \mathbb{P})$",
             r"Kolmogorov probability triple: sample space $\Omega$, event $\sigma$-algebra $\mathcal{F}$, and measure $\mathbb{P}$.",
             r"Lebesgue measure $\mu([a, b]) = b - a$, while $\mu(\mathbb{Q}) = 0$."],
            [r"$\mathcal{I}(\theta)$ & CRLB",
             r"Fisher Information measuring log-likelihood curvature; bounds every unbiased estimator via $\operatorname{Var}(\hat{\theta}) \geq \mathcal{I}(\theta)^{-1}$.",
             r"For $n$ i.i.d. $\mathcal{N}(\mu, \sigma^{2})$ draws, $\mathcal{I}(\mu) = n/\sigma^{2}$."],
            [r"$\mathbb{E}[M_{t} \mid \mathcal{F}_{s}] = M_{s}$",
             r"Martingale ('fair game'): given all information up to time $s$, your best forecast of the future value is today's value.",
             r"Symmetric random walk $S_{n}$ and Brownian motion $W_{t}$."],
            [r"$P(Y \mid \operatorname{do}(X = x))$",
             r"Pearl's interventional distribution (forcing $X = x$ by graph surgery), distinct from passive observation $P(Y \mid X = x)$.",
             r"Backdoor adjustment: $\sum_{z} P(Y \mid X=x, Z=z)P(Z=z)$."],
        ],
    )

    s1 = {
        "num": "33.1",
        "title": "Lebesgue Measure, Dominated Convergence, MLE, Cramér–Rao & Neyman–Pearson",
        "blocks": [
            intuition(r"Riemann integration slices the x-axis into vertical columns, which breaks down on wildly discontinuous functions like $\mathbf{1}_{\mathbb{Q}}(x)$. Lebesgue integration instead slices the y-axis by value — measuring how big the set of inputs achieving each height is — unlocking effortless limit-integral swaps and rigorous probability theory."),
            para(r"On a measure space $(X, \mathcal{F}, \mu)$, the Lebesgue integral obeys three cornerstone limit theorems: the Monotone Convergence Theorem ($0 \leq f_{n} \uparrow f \implies \int f_{n} \to \int f$), Fatou's Lemma ($\int \liminf f_{n} \leq \liminf \int f_{n}$), and Lebesgue's Dominated Convergence Theorem (if $f_{n} \to f$ a.e. and $|f_{n}| \leq g \in L^{1}(\mu)$, then $\lim \int f_{n}\,d\mu = \int f\,d\mu$)."),
            para(r"In Mathematical Statistics, Maximum Likelihood Estimation selects $\hat{\theta}_{\mathrm{MLE}} = \arg\max_{\theta}\sum_{i=1}^{n}\ln p_{\theta}(x_{i})$. Under regularity, $\sqrt{n}(\hat{\theta}_{\mathrm{MLE}} - \theta_{0}) \xrightarrow{d} \mathcal{N}(0, \mathcal{I}_{1}(\theta_{0})^{-1})$, achieving the Cramér–Rao Lower Bound asymptotically. For testing $H_{0}: \theta = \theta_{0}$ vs. $H_{1}: \theta = \theta_{1}$ at significance level $\alpha$, the Neyman–Pearson Lemma proves that the Likelihood Ratio Test $\Lambda(x) = \frac{p_{\theta_{1}}(x)}{p_{\theta_{0}}(x)} > k_{\alpha}$ achieves the absolute maximum statistical power among all level-$\alpha$ tests."),
            display(r"$\operatorname{Var}(\hat{\theta}) \geq \frac{1}{\mathcal{I}(\theta)}, \qquad \mathcal{I}(\theta) = \mathbb{E}\!\left[\left(\frac{\partial}{\partial\theta}\ln p_{\theta}(X)\right)^{2}\right] = -\mathbb{E}\!\left[\frac{\partial^{2}}{\partial\theta^{2}}\ln p_{\theta}(X)\right].$"),
            walkthrough("Checking Cramér–Rao Efficiency of the Poisson MLE", [
                r"Given $X_{1}, \dots, X_{n} \stackrel{\text{i.i.d.}}{\sim} \mathrm{Poisson}(\lambda)$, the log-likelihood is $\ell(\lambda) = \sum_{i=1}^{n}(X_{i}\ln\lambda - \lambda - \ln X_{i}!)$.",
                r"Setting $\ell'(\lambda) = \frac{1}{\lambda}\sum X_{i} - n = 0$ yields the unbiased estimator $\hat{\lambda}_{\mathrm{MLE}} = \bar{X}$ with variance $\operatorname{Var}(\bar{X}) = \lambda / n$.",
                r"Computing Fisher information: $\ell''(\lambda) = -\frac{1}{\lambda^{2}}\sum X_{i}$, so $\mathcal{I}(\lambda) = -\mathbb{E}[\ell''(\lambda)] = \frac{n\lambda}{\lambda^{2}} = \frac{n}{\lambda}$. Thus $\mathcal{I}(\lambda)^{-1} = \lambda/n = \operatorname{Var}(\bar{X})$ — exact CRLB efficiency!"
            ]),
            pitfall(r"Dominated Convergence requires a SINGLE integrable dominating envelope $g \in L^{1}$ independent of $n$! For the traveling bump $f_{n}(x) = \mathbf{1}_{[n, n+1]}(x)$, $f_{n}(x) \to 0$ pointwise everywhere, yet $\int f_{n} = 1 \neq 0$ because $\sup_{n} f_{n} = \mathbf{1}_{[1,\infty)} \notin L^{1}$."),
            *thm(
                "33.1",
                "Cramér–Rao Lower Bound via Cauchy–Schwarz on the Score Function",
                [
                    para(r"For any unbiased estimator $T(X)$ of $\theta$ ($\mathbb{E}_{\theta}[T] = \theta$) under smooth support regularity, $\operatorname{Var}_{\theta}(T) \geq \mathcal{I}(\theta)^{-1}$."),
                ],
                "Score Covariance & Cauchy–Schwarz",
                r"Let $S(\theta) = \partial_{\theta}\ln p_{\theta}(X)$ be the score function. Differentiating $\int p_{\theta}(x)\,dx = 1$ gives $\mathbb{E}[S(\theta)] = 0$, so $\operatorname{Var}(S) = \mathcal{I}(\theta)$. Differentiating $\int T(x)p_{\theta}(x)\,dx = \theta$ gives $\mathbb{E}[T(X)S(\theta)] = 1$, hence $\operatorname{Cov}(T, S) = 1$. Applying Cauchy–Schwarz $|\operatorname{Cov}(T, S)|^{2} \leq \operatorname{Var}(T)\operatorname{Var}(S)$ gives $1 \leq \operatorname{Var}(T)\cdot\mathcal{I}(\theta) \implies \operatorname{Var}(T) \geq \mathcal{I}(\theta)^{-1}$. $\blacksquare$"
            ),
        ],
    }

    s2 = {
        "num": "33.2",
        "title": "Filtrations, Martingales, Optional Stopping & Concentration",
        "blocks": [
            intuition(r"A filtration $\mathcal{F}_{t}$ is simply the expanding ledger of all history revealed up to time $t$. A martingale is a mathematically fair game: no matter how clever your betting strategy or when you decide to quit (without peeking into the future), your expected fortune remains anchored to where you started."),
            para(r"An adapted integrable process $(M_{t})_{t\geq 0}$ with respect to filtration $(\mathcal{F}_{t})$ is a martingale if $\mathbb{E}[M_{t} \mid \mathcal{F}_{s}] = M_{s}$ for all $s \leq t$. A random time $\tau$ is a stopping time if the event $\{\tau \leq t\} \in \mathcal{F}_{t}$ depends only on past and present information (never future peeking)."),
            display(r"$\mathbb{E}[M_{\tau}] = \mathbb{E}[M_{0}] \quad (\text{Doob's Optional Stopping Theorem}), \qquad \mathbb{P}(|M_{n} - M_{0}| \geq t) \leq 2\exp\!\left(-\frac{t^{2}}{2\sum_{k=1}^{n} c_{k}^{2}}\right).$"),
            walkthrough("Solving Two-Boundary Gambler's Ruin in Three Lines via Optional Stopping", [
                r"Let $S_{n}$ be a fair random walk starting at $S_{0} = k$ ($0 < k < N$), stopping at $\tau = \inf\{n : S_{n} \in \{0, N\}\}$.",
                r"Since $S_{n}$ is a bounded martingale up to $\tau$ ($0 \leq S_{n \wedge \tau} \leq N$) and $\mathbb{E}[\tau] < \infty$, Doob's Optional Stopping Theorem guarantees $\mathbb{E}[S_{\tau}] = S_{0} = k$.",
                r"Let $p = \mathbb{P}(S_{\tau} = N)$. Then $N\cdot p + 0\cdot(1-p) = k \implies p = k / N$ immediately — zero recurrence algebra needed!"
            ]),
            pitfall(r"Stopping Time Counterexample (Doubling Martingale Strategy): In a fair coin game, stopping at $\tau = \inf\{n : S_{n} = +1\}$ gives $S_{\tau} = 1 \neq 0 = S_{0}$! Why didn't Optional Stopping hold? Because $S_{n \wedge \tau}$ is NOT uniformly integrable and $\mathbb{E}[\tau] = \infty$ (unbounded bankroll risk!)."),
            *thm(
                "33.2",
                "Doob's Optional Stopping Theorem (Bounded Stopping Time) & Quadratic Variation",
                [
                    para(r"If $(M_{n})$ is a martingale and $\tau \leq K$ is a bounded stopping time, then $\mathbb{E}[M_{\tau}] = \mathbb{E}[M_{0}]$. Moreover, for standard Brownian motion $W_{t}$, both $W_{t}^{2} - t$ and $\exp(\theta W_{t} - \frac{1}{2}\theta^{2}t)$ are continuous martingales."),
                ],
                "Martingale Transform Identity",
                r"Write $M_{\tau} = M_{0} + \sum_{n=1}^{K} \mathbf{1}_{\{\tau \geq n\}}(M_{n} - M_{n-1})$. Notice that $\{\tau \geq n\} = \{\tau \leq n-1\}^{c} \in \mathcal{F}_{n-1}$ is predictable! Taking expectations via the Tower Property gives $\mathbb{E}[\mathbf{1}_{\{\tau \geq n\}}\mathbb{E}[M_{n} - M_{n-1} \mid \mathcal{F}_{n-1}]] = 0$ for every term, so $\mathbb{E}[M_{\tau}] = \mathbb{E}[M_{0}]$. For Brownian motion, $\mathbb{E}[(W_{t} - W_{s})^{2} \mid \mathcal{F}_{s}] = t - s$, giving $\mathbb{E}[W_{t}^{2} - t \mid \mathcal{F}_{s}] = W_{s}^{2} - s$. $\blacksquare$"
            ),
        ],
    }

    s3 = {
        "num": "33.3",
        "title": "Mechanism Design (Vickrey Auctions) & Pearl's Structural Causal Inference",
        "blocks": [
            intuition(r"Correlation tells you what happens when you watch a system passively (barometers drop before rain); causality tells you what happens when you reach in and intervene (smashing the barometer does not cause a storm!). Mechanism design flips game theory backward: instead of predicting how players behave in a fixed game, you engineer the rules so honesty is every player's mathematically optimal strategy."),
            para(r"In Judea Pearl's Structural Causal Models (SCMs), variables live on a directed acyclic graph (DAG) $G$. Observing $X = x$ conditions passively on $P(Y \mid X = x)$, whereas intervening $\operatorname{do}(X = x)$ performs graph surgery: delete all incoming arrows into $X$ and clamp $X = x$. If a set $Z$ satisfies the Backdoor Criterion (no node in $Z$ is a descendant of $X$, and $Z$ blocks every backdoor path from $X$ to $Y$), the causal effect is identified directly from observational data:"),
            display(r"$P(Y \mid \operatorname{do}(X = x)) = \sum_{z} P(Y \mid X = x, Z = z)\,P(Z = z).$"),
            walkthrough("Resolving Simpson's Paradox via Backdoor Adjustment", [
                r"Suppose Drug $X$ appears to lower recovery rate $Y$ overall, yet improves recovery for BOTH mild patients ($Z = 0$) and severe patients ($Z = 1$) because doctors assign Drug $X$ mostly to severe cases ($Z \to X$ and $Z \to Y$).",
                r"The naive conditional $P(Y \mid X = 1)$ mixes treatment efficacy with severity confounding along the open backdoor path $X \leftarrow Z \to Y$.",
                r"Conditioning on $Z$ blocks the backdoor path, and averaging by population severity weights $P(Z)$ via the Backdoor Formula recovers the true positive causal effect $P(Y = 1 \mid \operatorname{do}(X = 1)) > P(Y = 1 \mid \operatorname{do}(X = 0))$."
            ]),
            pitfall(r"Collider Bias Warning: Never blindly control for every measured variable! If $Z$ is a common EFFECT ($X \to Z \leftarrow Y$, a collider), conditioning on $Z$ OPENS a spurious correlation path between independent variables $X$ and $Y$ (Berkson's Paradox)."),
            *thm(
                "33.3",
                "Dominant-Strategy Truthfulness of the Vickrey Second-Price Auction",
                [
                    para(r"In a sealed-bid second-price auction where the highest bidder wins and pays the second-highest bid $b_{-i}^{*} = \max_{j \neq i} b_{j}$, bidding one's true private valuation $b_{i} = v_{i}$ is a weakly dominant strategy for every player."),
                ],
                "Case Analysis vs. Competing Max Bid",
                r"Fix any opponent bids with maximum $B = \max_{j \neq i} b_{j}$. Truthful bidding $b_{i} = v_{i}$ earns utility $u(v_{i}) = \max(v_{i} - B, 0)$. Consider overbidding $b_{i} > v_{i}$: it changes the outcome ONLY if $v_{i} < B < b_{i}$, in which case player $i$ wins and pays $B > v_{i}$, suffering negative utility $v_{i} - B < 0 = u(v_{i})$. Consider underbidding $b_{i} < v_{i}$: it changes the outcome ONLY if $b_{i} < B < v_{i}$, in which case player $i$ loses a profitable auction and gets $0 < v_{i} - B = u(v_{i})$. Thus $u(v_{i}) \geq u(b_{i})$ for all $b_{i}$ and all opponent bids! $\blacksquare$"
            ),
        ],
    }

    s4 = {
        "num": "33.4",
        "title": "Worked Examples & Mastery Problems (33.1 – 33.6)",
        "blocks": [
            *ex(
                "33.1",
                "Beta–Binomial Conjugate Bayesian Updating",
                r"A coin with unknown bias $\theta \sim \operatorname{Beta}(\alpha, \beta)$ lands heads $k$ times in $n$ independent tosses. Derive the exact posterior distribution and posterior mean.",
                [
                    sol(r"By Bayes' Theorem, $p(\theta \mid k) \propto \theta^{k}(1-\theta)^{n-k} \cdot \theta^{\alpha - 1}(1-\theta)^{\beta - 1} = \theta^{(\alpha + k) - 1}(1-\theta)^{(\beta + n - k) - 1}$, which is exactly $\operatorname{Beta}(\alpha + k,\; \beta + n - k)$. Its posterior mean $\frac{\alpha + k}{\alpha + \beta + n}$ smoothly interpolates between prior mean $\frac{\alpha}{\alpha+\beta}$ and empirical frequency $\frac{k}{n}$."),
                ]
            ),
            *ex(
                "33.2",
                "Expected Hitting Time of Symmetric Random Walk via Quadratic Martingale",
                r"For a fair $\pm 1$ random walk starting at $S_{0} = k \in (0, N)$ and stopping at $\tau = \inf\{n : S_{n} \in \{0, N\}\}$, compute $\mathbb{E}[\tau]$.",
                [
                    sol(r"Verify $M_{n} = S_{n}^{2} - n$ is a martingale: $\mathbb{E}[(S_{n} \pm 1)^{2} - (n+1) \mid \mathcal{F}_{n}] = S_{n}^{2} + 1 - n - 1 = S_{n}^{2} - n$. By Optional Stopping, $\mathbb{E}[S_{\tau}^{2} - \tau] = k^{2}$. Since $\mathbb{P}(S_{\tau} = N) = k/N$, $\mathbb{E}[S_{\tau}^{2}] = N^{2}(k/N) = kN$, giving $\mathbb{E}[\tau] = kN - k^{2} = k(N - k)$!"),
                ]
            ),
            tier("Tier 1–3: Measure, Statistics, Martingales & Causality Problems"),
            *prob("33.1", "Lebesgue Integral of the Dirichlet Indicator Function",
                  r"Compute $\int_{[0, 1]} \mathbf{1}_{\mathbb{Q}}(x)\,d\mu(x)$ under Lebesgue measure and explain why the Riemann integral fails.",
                  r"Because $\mathbb{Q} \cap [0, 1]$ is countable, countable additivity gives $\mu(\mathbb{Q} \cap [0, 1]) = \sum_{q} \mu(\{q\}) = 0$, so the Lebesgue integral is $0$. Under Riemann integration, every subinterval contains both rationals and irrationals, locking upper Darboux sum $U = 1 \neq 0 = L$."),
            *prob("33.2", "Neyman–Pearson Test for Normal Mean Shift",
                  r"Derive the most powerful level-$\alpha$ test of $H_{0}: \mu = 0$ vs. $H_{1}: \mu = \mu_{1} > 0$ for $X_{1}, \dots, X_{n} \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(\mu, 1)$.",
                  r"The log-likelihood ratio is $\ln\Lambda(x) = \mu_{1}\sum X_{i} - \frac{n}{2}\mu_{1}^{2}$, which is strictly increasing in $\bar{X}$. Hence Neyman–Pearson rejects $H_{0}$ iff $\sqrt{n}\bar{X} > z_{1-\alpha}$ — uniformly most powerful for every $\mu_{1} > 0$!"),
            *prob("33.3", "Azuma–Hoeffding Bound on Random Walk Deviation",
                  r"For $S_{n} = \sum_{i=1}^{n} \xi_{i}$ with $\xi_{i} \in \{-1, +1\}$ i.i.d. fair signs, bound $\mathbb{P}(|S_{n}| \geq \sqrt{2n\ln(2/\delta)})$.",
                  r"Each martingale difference satisfies $|S_{k} - S_{k-1}| = 1 = c_{k}$. Applying Azuma–Hoeffding with $t = \sqrt{2n\ln(2/\delta)}$ yields $\mathbb{P}(|S_{n}| \geq t) \leq 2\exp(-t^{2}/(2n)) = \delta$."),
            *prob("33.4", "Identifying a Confounder vs. Mediator vs. Collider",
                  r"In causal DAGs, contrast controlling for $Z$ in (a) Fork $X \leftarrow Z \to Y$, (b) Chain $X \to Z \to Y$, and (c) Collider $X \to Z \leftarrow Y$.",
                  r"(a) Fork: MUST adjust for $Z$ to block confounding. (b) Chain: DO NOT adjust for mediator $Z$ if estimating total causal effect (it blocks the causal pathway!). (c) Collider: DO NOT adjust for $Z$ (conditioning opens a spurious non-causal path between $X$ and $Y$)."),
        ],
    }

    return make_chapter(
        33,
        "Lebesgue Measure, Mathematical Statistics, Martingales & Causal Inference",
        "From Measure-Theoretic Foundations to Optimal Decisions & Causality",
        r"This chapter unifies the four pillars of modern rigorous uncertainty: Lebesgue integration, finite-sample optimality in statistics (Cramér–Rao & Neyman–Pearson), continuous-time martingale theory, and strategic/causal reasoning via Vickrey mechanisms and Pearl's do-calculus.",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 34 — ALGEBRAIC TOPOLOGY, ALGEBRAIC GEOMETRY & CATEGORY THEORY
# =========================================================================

def ch34():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"$\pi_{1}(X, x_{0})$",
             r"Fundamental group: equivalence classes of loops in space $X$ up to continuous deformation (homotopy).",
             r"$\pi_{1}(S^{1}) \cong \mathbb{Z}$ (winding numbers); $\pi_{1}(S^{2}) = \{0\}$."],
            [r"$H_{k}(X),\; \beta_{k}$",
             r"$k$-th Homology group $\ker\partial_{k}/\operatorname{im}\partial_{k+1}$ counting $k$-dimensional holes; Betti number $\beta_{k} = \operatorname{rank} H_{k}$.",
             r"Torus $T^{2}$: $\beta_{0}=1, \beta_{1}=2, \beta_{2}=1$, $\chi = 0$."],
            [r"$V(I),\; I(X)$",
             r"Dictionary between polynomial ideals $I \subseteq \mathbb{C}[x_{1},\dots,x_{n}]$ and their geometric zero-sets (varieties) $V(I)$.",
             r"Hilbert's Nullstellensatz: $I(V(J)) = \sqrt{J}$."],
            [r"$\operatorname{Nat}(\operatorname{Hom}(A, -), F)$",
             r"Natural transformations from the representable functor $\operatorname{Hom}(A, -)$ to $F$; canonically isomorphic to $F(A)$.",
             r"Yoneda Lemma: an object is determined completely by its arrows."],
        ],
    )

    s1 = {
        "num": "34.1",
        "title": "Homotopy, Fundamental Group π₁(X), Simplicial Homology & Brouwer Fixed Point",
        "blocks": [
            intuition(r"Algebraic Topology turns rubber-sheet shapes into algebraic fingerprints. If two spaces have different fundamental groups or different counts of holes (Betti numbers), then no matter how cleverly you stretch or bend one without tearing, it can NEVER become the other."),
            para(r"Two loops $\gamma_{0}, \gamma_{1}: [0, 1] \to X$ based at $x_{0}$ are homotopic if one continuously deforms into the other via $H: [0, 1]^{2} \to X$ fixing endpoints at $x_{0}$. Under loop concatenation, homotopy classes form the fundamental group $\pi_{1}(X, x_{0})$. For higher-dimensional holes, a chain complex $\cdots \xrightarrow{\partial_{k+1}} C_{k}(X) \xrightarrow{\partial_{k}} C_{k-1}(X) \to \cdots$ obeys the universal law $\partial^{2} = 0$ ('the boundary of a boundary is empty'), defining homology groups $H_{k}(X) = \ker(\partial_{k})/\operatorname{im}(\partial_{k+1})$, Betti numbers $\beta_{k} = \operatorname{rank} H_{k}(X)$, and the topological Euler–Poincaré invariant:"),
            display(r"$\partial_{k} \circ \partial_{k+1} = 0, \qquad H_{k}(X) = \frac{\ker\partial_{k}}{\operatorname{im}\partial_{k+1}}, \qquad \chi(X) = \sum_{k \geq 0} (-1)^{k}\beta_{k}.$"),
            walkthrough("Computing Simplicial Homology H₀(S¹) and H₁(S¹) by Hand", [
                r"Triangulate the circle $S^{1}$ as a hollow triangle: 3 vertices $v_{0}, v_{1}, v_{2}$ ($C_{0} = \mathbb{Z}^{3}$), 3 oriented edges $e_{0} = [v_{1}, v_{2}], e_{1} = [v_{2}, v_{0}], e_{2} = [v_{0}, v_{1}]$ ($C_{1} = \mathbb{Z}^{3}$), and NO 2-simplices ($C_{2} = 0$).",
                r"The boundary operator $\partial_{1}([v_{i}, v_{j}]) = v_{j} - v_{i}$ maps $a e_{0} + b e_{1} + c e_{2} \mapsto (b-c)v_{0} + (c-a)v_{1} + (a-b)v_{2}$. Setting this to $0$ forces $a = b = c$, so $H_{1}(S^{1}) = \ker\partial_{1} = \mathbb{Z}(e_{0}+e_{1}+e_{2}) \cong \mathbb{Z}$ ($\beta_{1} = 1$: one 1D loop hole!).",
                r"Meanwhile $\operatorname{im}\partial_{1} = \{(n_{0}, n_{1}, n_{2}) : n_{0}+n_{1}+n_{2} = 0\}$ has rank $2$, so $H_{0}(S^{1}) = \mathbb{Z}^{3}/\operatorname{im}\partial_{1} \cong \mathbb{Z}$ ($\beta_{0} = 1$: one connected component), giving $\chi(S^{1}) = 1 - 1 = 0$."
            ]),
            pitfall(r"Homotopy equivalence is strictly coarser than homeomorphism: a solid disk $D^{2}$, the plane $\mathbb{R}^{2}$, and a single point $\{*\}$ are all homotopy-equivalent (contractible, same $\pi_{1}$ and $H_{k}$), even though they are not homeomorphic!"),
            *thm(
                "34.1",
                "Fundamental Group π₁(S¹) ≅ ℤ & Brouwer's 2D Fixed-Point Theorem",
                [
                    para(r"The fundamental group of the circle is $\pi_{1}(S^{1}, 1) \cong (\mathbb{Z}, +)$ via integer winding numbers. Consequently, every continuous map $f: D^{2} \to D^{2}$ from the closed unit disk to itself has at least one fixed point $f(x^{*}) = x^{*}$."),
                ],
                "Functorial Retraction Contradiction",
                r"Suppose for contradiction that $f(x) \neq x$ for every $x \in D^{2}$. Define a continuous retraction $r: D^{2} \to S^{1}$ by shooting a ray starting at $f(x)$ through $x$ until it intersects the boundary circle $S^{1}$. For $x \in S^{1}$, $r(x) = x$, so $r \circ \iota = \mathrm{id}_{S^{1}}$ where $\iota: S^{1} \hookrightarrow D^{2}$ is boundary inclusion. Applying the functor $\pi_{1}$ produces homomorphisms $\mathbb{Z} \cong \pi_{1}(S^{1}) \xrightarrow{\iota_{*}} \pi_{1}(D^{2}) = \{0\} \xrightarrow{r_{*}} \pi_{1}(S^{1}) \cong \mathbb{Z}$ whose composite $r_{*} \circ \iota_{*} = \mathrm{id}_{\mathbb{Z}}$ would have to factor through the trivial group $\{0\}$ — impossible! Hence $f$ MUST have a fixed point. $\blacksquare$"
            ),
        ],
    }

    s2 = {
        "num": "34.2",
        "title": "Affine & Projective Varieties, Zariski Topology, Nullstellensatz & Bézout's Theorem",
        "blocks": [
            intuition(r"Algebraic Geometry builds an exact two-way dictionary between geometry and polynomial algebra: geometric shapes (curves, surfaces, intersections) become ideals in polynomial rings, and algebraic factorizations become geometric decompositions into irreducible pieces."),
            para(r"Over an algebraically closed field $k = \mathbb{C}$, the affine variety of an ideal $I \subseteq \mathbb{C}[x_{1}, \dots, x_{n}]$ is its common zero-locus $V(I) = \{a \in \mathbb{C}^{n} : f(a) = 0\;\forall f \in I\}$, while the vanishing ideal of a subset $X \subseteq \mathbb{C}^{n}$ is $I(X) = \{f : f(a) = 0\;\forall a \in X\}$. The sets $V(I)$ form the closed sets of the Zariski topology. In complex projective space $\mathbb{P}^{2}(\mathbb{C})$ (where parallel lines meet at infinity), Bézout's Theorem guarantees that two plane curves of degrees $d_{1}$ and $d_{2}$ with no common component intersect in EXACTLY $d_{1}d_{2}$ points counted with multiplicity!"),
            display(r"$I\big(V(J)\big) = \sqrt{J} := \{f \in \mathbb{C}[x_{1},\dots,x_{n}] : f^{m} \in J \text{ for some } m \geq 1\}, \qquad \#(C_{1} \cap C_{2}) = d_{1}d_{2}.$"),
            walkthrough("Decomposing a Reducible Affine Variety in ℂ³", [
                r"Consider the ideal $I = (x^{2} - y^{2},\; xz - yz) \subset \mathbb{C}[x, y, z]$ and factor both generators: $(x - y)(x + y) = 0$ and $z(x - y) = 0$.",
                r"Case 1: $x - y = 0$ satisfies BOTH equations for every $z \in \mathbb{C}$, yielding the 2D plane $P = V(x - y)$.",
                r"Case 2: If $x \neq y$, then $x + y = 0$ and $z = 0$ must both hold, yielding the 1D line $L = V(x + y, z)$. Thus $V(I) = V(x - y) \cup V(x + y, z)$ — a plane and a line crossing at the origin!"
            ]),
            pitfall(r"Why must $k$ be algebraically closed for Nullstellensatz? Over $\mathbb{R}$, the proper ideal $I = (x^{2} + 1) \subsetneq \mathbb{R}[x]$ has EMPTY zero set $V_{\mathbb{R}}(I) = \emptyset$, breaking the Weak Nullstellensatz! Passing to $\mathbb{C}$ restores every missing root."),
            *thm(
                "34.2",
                "Hilbert's Nullstellensatz (Zero-Locus Theorem, 1893)",
                [
                    para(r"Over an algebraically closed field $k$ (such as $\mathbb{C}$): (1) Every proper ideal $I \subsetneq k[x_{1}, \dots, x_{n}]$ has $V(I) \neq \emptyset$, and maximal ideals correspond bijectively to points $a \in k^{n}$ via $\mathfrak{m}_{a} = (x_{1}-a_{1}, \dots, x_{n}-a_{n})$. (2) For every ideal $J$, $I(V(J)) = \sqrt{J}$."),
                ],
                "Rabinowitsch Trick (Weak → Strong)",
                r"Assuming Weak Nullstellensatz, let $f \in I(V(J))$ where $J = (g_{1}, \dots, g_{r})$. Introduce one auxiliary variable $y$ and form the ideal $\tilde{J} = (g_{1}, \dots, g_{r},\; 1 - y f) \subseteq k[x_{1}, \dots, x_{n}, y]$. Since $f$ vanishes wherever all $g_{i}$ vanish, $1 - y f = 1 \neq 0$ at every common zero of the $g_{i}$, so $V(\tilde{J}) = \emptyset$. By Weak Nullstellensatz, $1 \in \tilde{J}$, giving $1 = \sum h_{i}(x, y)g_{i}(x) + h_{0}(x, y)(1 - y f(x))$. Substituting $y = 1/f(x)$ in the fraction field kills the last term; clearing the highest power $f^{m}$ from denominators yields $f(x)^{m} \in J$, so $f \in \sqrt{J}$! $\blacksquare$"
            ),
        ],
    }

    s3 = {
        "num": "34.3",
        "title": "Categories, Functors, Natural Transformations & The Yoneda Lemma",
        "blocks": [
            intuition(r"Category Theory zooms out one level above sets and elements: it ignores what is 'inside' a group, vector space, or topological space, and identifies every mathematical object purely by the web of structure-preserving arrows (morphisms) entering and leaving it."),
            para(r"A category $\mathcal{C}$ consists of objects and associative morphisms with identities ($\mathbf{Set}, \mathbf{Grp}, \mathbf{Vect}_{k}, \mathbf{Top}$). A functor $F: \mathcal{C} \to \mathcal{D}$ maps objects and arrows while preserving composition and identities (such as $\pi_{1}: \mathbf{Top}_{*} \to \mathbf{Grp}$). A natural transformation $\eta: F \Rightarrow G$ is a family of arrows $\eta_{X}: F(X) \to G(X)$ making every naturality square $G(f) \circ \eta_{X} = \eta_{Y} \circ F(f)$ commute simultaneously — formalizing what mathematicians mean by a 'canonical, basis-free' map."),
            display(r"$\operatorname{Nat}\!\big(\operatorname{Hom}_{\mathcal{C}}(A, -),\; F\big) \;\cong\; F(A) \qquad (\text{The Yoneda Lemma}).$"),
            walkthrough("Why Double Dual V ↪ V** Is Natural While V ≅ V* Is Not", [
                r"For any finite-dimensional vector space $V$, define $\mathrm{ev}_{V}: V \to V^{**}$ by $\mathrm{ev}_{V}(v)(\varphi) = \varphi(v)$ — notice NO basis was chosen!",
                r"For any linear map $T: V \to W$, check the naturality square on $v \in V$ and $\psi \in W^{*}$: $((T^{**}\circ\mathrm{ev}_{V})(v))(\psi) = \mathrm{ev}_{V}(v)(\psi \circ T) = \psi(T(v)) = ((\mathrm{ev}_{W}\circ T)(v))(\psi)$.",
                r"The square commutes for EVERY $T$ automatically! By contrast, $V \cong V^{*}$ depends on picking a basis, which breaks commutation under arbitrary invertible maps $T$."
            ]),
            pitfall(r"An isomorphism in a category is an arrow $f: X \to Y$ with a two-sided inverse $g \circ f = \mathrm{id}_{X}$ and $f \circ g = \mathrm{id}_{Y}$. Being merely bijective on underlying sets is NOT enough in general categories (e.g., a continuous bijection in $\mathbf{Top}$ need not have a continuous inverse!)."),
            *thm(
                "34.3",
                "The Yoneda Lemma (Universal Structural Identification)",
                [
                    para(r"For any locally small category $\mathcal{C}$, object $A \in \mathcal{C}$, and covariant functor $F: \mathcal{C} \to \mathbf{Set}$, there is a bijection $\Phi: \operatorname{Nat}(\operatorname{Hom}_{\mathcal{C}}(A, -), F) \xrightarrow{\sim} F(A)$ given by $\Phi(\eta) = \eta_{A}(\mathrm{id}_{A})$, natural in both $A$ and $F$."),
                ],
                "Explicit Two-Sided Inverse Construction",
                r"Given any natural transformation $\eta: h^{A} \Rightarrow F$ (where $h^{A} = \operatorname{Hom}_{\mathcal{C}}(A, -)$), naturality applied to any morphism $f: A \to X$ forces $\eta_{X}(f) = \eta_{X}(h^{A}(f)(\mathrm{id}_{A})) = F(f)(\eta_{A}(\mathrm{id}_{A}))$. Thus the entire natural transformation $\eta$ is completely locked in by the single element $x = \eta_{A}(\mathrm{id}_{A}) \in F(A)$! Conversely, given any $x \in F(A)$, defining $\Psi(x)_{X}(f) := F(f)(x)$ satisfies naturality via $F(g)(F(f)(x)) = F(g \circ f)(x)$ and yields $\Phi \circ \Psi = \mathrm{id}$ and $\Psi \circ \Phi = \mathrm{id}$. $\blacksquare$"
            ),
        ],
    }

    s4 = {
        "num": "34.4",
        "title": "Worked Examples & Mastery Problems (34.1 – 34.6)",
        "blocks": [
            *ex(
                "34.1",
                "Proving ℝ² and ℝ³ Are Not Homeomorphic via π₁",
                r"Prove rigorously that no homeomorphism exists between $\mathbb{R}^{2}$ and $\mathbb{R}^{3}$.",
                [
                    sol(r"Suppose $h: \mathbb{R}^{2} \xrightarrow{\sim} \mathbb{R}^{3}$ were a homeomorphism. Puncturing at $0$ and $p = h(0)$ induces a homeomorphism $\mathbb{R}^{2}\setminus\{0\} \xrightarrow{\sim} \mathbb{R}^{3}\setminus\{p\}$. Now $\mathbb{R}^{2}\setminus\{0\}$ deformation retracts onto $S^{1}$ ($\pi_{1} \cong \mathbb{Z}$), while $\mathbb{R}^{3}\setminus\{p\}$ deformation retracts onto $S^{2}$ ($\pi_{1} = \{0\}$). Since $\mathbb{Z} \not\cong \{0\}$, no homeomorphism exists!"),
                ]
            ),
            *ex(
                "34.2",
                "Cayley's Group Embedding Theorem as a 2-Line Corollary of Yoneda",
                r"Deduce Cayley's Theorem (every group $G$ embeds into $\operatorname{Sym}(G)$) directly from the Yoneda Lemma.",
                [
                    sol(r"View $G$ as a one-object category $\mathbf{B}G$ with unique object $*$ and $\operatorname{Hom}(*, *) = G$. The Yoneda embedding maps $G = \operatorname{Hom}(*, *)$ faithfully into $\operatorname{Nat}(h^{*}, h^{*})$, where $h^{*}(*) = G$. Because every arrow in $\mathbf{B}G$ is invertible, each $g \in G$ acts as a bijection $L_{g}: x \mapsto gx$, yielding an injective homomorphism $G \hookrightarrow \operatorname{Sym}(G)$!"),
                ]
            ),
            tier("Tier 1–3: Algebraic Topology, Geometry & Category Problems"),
            *prob("34.1", "Fundamental Group of the Torus T² = S¹ × S¹",
                  r"Compute $\pi_{1}(T^{2})$ and contrast it with the figure-eight space $S^{1} \vee S^{1}$.",
                  r"By the product formula, $\pi_{1}(S^{1} \times S^{1}) \cong \pi_{1}(S^{1}) \times \pi_{1}(S^{1}) \cong \mathbb{Z}^{2}$ (abelian, since the square 2-cell imposes $aba^{-1}b^{-1} = 1$). By contrast, $S^{1} \vee S^{1}$ has no 2-cell, giving the non-abelian free group $F_{2}$."),
            *prob("34.2", "Euler Characteristic of a Genus-g Orientable Surface",
                  r"Given $\beta_{0}(\Sigma_{g}) = 1$, $\beta_{1}(\Sigma_{g}) = 2g$, $\beta_{2}(\Sigma_{g}) = 1$, verify $\chi(\Sigma_{g}) = 2 - 2g$.",
                  r"$\chi(\Sigma_{g}) = \beta_{0} - \beta_{1} + \beta_{2} = 1 - 2g + 1 = 2 - 2g$. For the sphere ($g=0$), $\chi = 2$; for the torus ($g=1$), $\chi = 0$; for a 2-holed torus ($g=2$), $\chi = -2$."),
            *prob("34.3", "Bézout Intersection of a Circle and a Parabola in ℙ²(ℂ)",
                  r"Explain why $x^{2} + y^{2} = 1$ and $y = x^{2} + 5$ (disjoint in $\mathbb{R}^{2}$) still intersect in $2 \times 2 = 4$ points in $\mathbb{P}^{2}(\mathbb{C})$.",
                  r"Substituting $x^{2} = y - 5$ into $x^{2} + y^{2} = 1$ gives $y^{2} + y - 6 = (y + 3)(y - 2) = 0$. At $y = 2$, $x^{2} = -3 \implies x = \pm i\sqrt{3}$ (2 complex points); at $y = -3$, $x^{2} = -8 \implies x = \pm 2i\sqrt{2}$ (2 more complex points) — exactly $4$ complex intersections!"),
            *prob("34.4", "Universal Property of the Categorical Product",
                  r"Verify that Cartesian product $A \times B$ in $\mathbf{Set}$ satisfies the categorical universal property of products.",
                  r"Given projections $\pi_{1}: A \times B \to A$, $\pi_{2}: A \times B \to B$ and any pair of maps $f: Z \to A$, $g: Z \to B$, there exists a UNIQUE map $h(z) = (f(z), g(z)): Z \to A \times B$ making $\pi_{1}\circ h = f$ and $\pi_{2}\circ h = g$ commute."),
        ],
    }

    return make_chapter(
        34,
        "Algebraic Topology, Algebraic Geometry & Category Theory",
        "Shapes as Algebra, Polynomials as Geometry, Mathematics as Arrows",
        r"Modern pure mathematics unifies geometry, algebra, and structure through three grand frameworks: Algebraic Topology (homotopy $\pi_{1}$ and homology $H_{k}$), Algebraic Geometry (varieties and Hilbert's Nullstellensatz), and Category Theory (functors, naturality, and the Yoneda Lemma).",
        st,
        [s1, s2, s3, s4],
    )


# =========================================================================
# CHAPTER 35 — COMPUTABILITY, COMPLEXITY THEORY, GÖDEL INCOMPLETENESS & CHAOS
# =========================================================================

def ch35():
    st = sym_table(
        "Plain-English Symbol Decoder",
        ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        [
            [r"$A_{\mathrm{TM}},\; H_{\mathrm{TM}}$",
             r"The Halting Problem: deciding whether an arbitrary Turing Machine $M$ halts on input $w$ — provably impossible!",
             r"Diagonalizing $D(\langle D\rangle)$ forces an inescapable paradox."],
            [r"$\mathsf{P} \subseteq \mathsf{NP}$",
             r"$\mathsf{P}$: solvable in polynomial time; $\mathsf{NP}$: candidate solutions verifiable in polynomial time.",
             r"3-$\mathsf{SAT}$ & $\mathsf{CLIQUE}$ are $\mathsf{NP}$-complete (Cook–Levin)."],
            [r"$T \nvdash G_{T},\; T \nvdash \operatorname{Con}(T)$",
             r"Gödel's Incompleteness: any consistent arithmetic system has true unprovable sentences and cannot prove its own consistency.",
             r"Self-referential Gödel sentence: '$G_{T}$ is not provable in $T$.'"],
            [r"$\lambda = \lim \frac{1}{N}\sum \ln|f'(x_{n})|$",
             r"Lyapunov exponent measuring exponential divergence $e^{\lambda n}$ of nearby chaotic trajectories.",
             r"Logistic map $x_{n+1} = 4x_{n}(1-x_{n})$ has exact $\lambda = \ln 2 > 0$."],
        ],
    )

    s1 = {
        "num": "35.1",
        "title": "Turing Machines, Undecidability of the Halting Problem & Rice's Theorem",
        "blocks": [
            intuition(r"Some mathematical questions are not merely hard — they are provably impossible for ANY computer algorithm to solve in general. Alan Turing proved in 1936 that no universal bug-checker can ever decide whether an arbitrary program halts or loops forever, using the exact same diagonal trick Cantor invented for uncountable sets!"),
            para(r"A Turing Machine $M = (Q, \Sigma, \Gamma, \delta, q_{0}, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ formalizes the exact mathematical notion of an algorithm (Church–Turing Thesis). A language $L$ is decidable if some Turing Machine halts on every input with the right yes/no answer, and recursively enumerable (recognizable) if a machine accepts every $w \in L$ while possibly looping on $w \notin L$. Rice's Theorem generalizes undecidability dramatically: EVERY non-trivial semantic property of the language $L(M)$ computed by a program is undecidable!"),
            display(r"$H_{\mathrm{TM}} = \{\langle M, w \rangle : M \text{ halts on } w\} \text{ is undecidable}, \qquad A_{\mathrm{TM}} \leq_{m} L \implies L \text{ is undecidable}.$"),
            walkthrough("Proving L_empty = {⟨M⟩ : L(M) = ∅} Is Undecidable by Reduction", [
                r"Suppose a decider $E(\langle M \rangle)$ could decide whether an arbitrary program accepts zero inputs.",
                r"Given any Halting instance $\langle M, w \rangle$, build a wrapper program $M_{M, w}(x)$ that ignores $x$, simulates $M$ on $w$, and accepts iff $M$ accepts $w$.",
                r"If $M$ accepts $w$, then $L(M_{M,w}) = \Sigma^{*} \neq \emptyset$ so $E$ rejects; otherwise $L(M_{M,w}) = \emptyset$ so $E$ accepts. Flipping $E$'s output would decide $A_{\mathrm{TM}}$ — contradiction!"
            ]),
            pitfall(r"Rice's Theorem applies strictly to SEMANTIC properties of the language $L(M)$ (input-output behavior), NOT syntactic properties of the source code $\langle M \rangle$ (such as 'does $M$ have at most 50 states?', which is trivially decidable by counting!)."),
            *thm(
                "35.1",
                "Undecidability of the Halting Problem (Turing, 1936)",
                [
                    para(r"No Turing Machine $H$ can take an arbitrary pair $\langle M, w \rangle$ and always halt with $\mathrm{ACCEPT}$ if $M$ halts on $w$ and $\mathrm{REJECT}$ otherwise."),
                ],
                "Self-Referential Diagonal Machine",
                r"Assume for contradiction that a halting decider $H(\langle M, w \rangle)$ exists. Construct a diagonal machine $D(\langle M \rangle)$ that runs $H(\langle M, \langle M \rangle \rangle)$: if $H$ outputs $\mathrm{ACCEPT}$ (predicting $M$ halts on its own code), $D$ deliberately enters an infinite loop; if $H$ outputs $\mathrm{REJECT}$, $D$ immediately halts. Now run $D$ on its own encoding $\langle D \rangle$: $D(\langle D \rangle)$ halts $\iff H(\langle D, \langle D \rangle \rangle) = \mathrm{REJECT} \iff D(\langle D \rangle)$ loops forever — contradiction! Therefore no halting decider $H$ can exist. $\blacksquare$"
            ),
        ],
    }

    s2 = {
        "num": "35.2",
        "title": "Gödel's Incompleteness Theorems & Computational Complexity (P vs. NP)",
        "blocks": [
            intuition(r"Kurt Gödel showed that any consistent formal rulebook powerful enough to do elementary arithmetic can encode statements ABOUT its own proofs as integers — allowing it to construct a self-referential sentence saying 'I cannot be proved inside this system.' Meanwhile, Complexity Theory asks whether verifying a solution fast ($\mathsf{NP}$) implies finding one fast ($\mathsf{P}$)."),
            para(r"By Gödel numbering, every formula and finite proof sequence in Peano Arithmetic maps bijectively to a unique natural number, making 'number $p$ codes a valid proof of formula $n$' a primitive recursive arithmetic relation $\operatorname{Prov}_{T}(p, n)$. Meanwhile, in Computational Complexity, $\mathsf{P}$ denotes decision problems solvable in polynomial time $O(n^{k})$ on a deterministic Turing Machine, and $\mathsf{NP}$ denotes problems whose YES-certificates can be verified in polynomial time. A problem $L \in \mathsf{NP}$ is $\mathsf{NP}$-complete if every $A \in \mathsf{NP}$ reduces to $L$ in polynomial time ($A \leq_{p} L$)."),
            display(r"$\mathsf{P} \subseteq \mathsf{NP} \subseteq \mathsf{PSPACE} \subseteq \mathsf{EXPTIME}, \qquad 3\text{-}\mathsf{SAT} \leq_{p} \mathsf{CLIQUE} \leq_{p} \mathsf{VERTEX\ COVER}.$"),
            walkthrough("Polynomial-Time Reduction 3-SAT ≤ₚ CLIQUE in Three Steps", [
                r"Given a 3-CNF formula $\phi = C_{1} \land C_{2} \land \dots \land C_{k}$ with 3 literals per clause, create $3k$ graph vertices — one vertex per literal occurrence grouped into $k$ clause triples.",
                r"Connect two vertices $(u \in C_{i},\; v \in C_{j})$ by an edge iff they belong to DIFFERENT clauses ($i \neq j$) AND are NOT contradictory literals ($u \neq \neg v$).",
                r"Any $k$-clique must select exactly one consistent literal from each of the $k$ clauses, setting them True to satisfy $\phi$! Conversely, every satisfying assignment yields a $k$-clique. Since construction is $O(k^{2})$, $\mathsf{CLIQUE}$ is $\mathsf{NP}$-complete!"
            ]),
            pitfall(r"Incompleteness does NOT apply to weak decidable theories! Presburger Arithmetic (addition only, no multiplication) and Tarski's first-order theory of real closed fields $(\mathbb{R}, +, \times)$ are BOTH complete and decidable — Gödel's trap requires both addition AND multiplication over $\mathbb{N}$!"),
            *thm(
                "35.2",
                "Gödel's First & Second Incompleteness Theorems (1931)",
                [
                    para(r"Let $T$ be any consistent, effectively axiomatizable formal theory capable of expressing Peano Arithmetic. (1) There exists a true arithmetic sentence $G_{T}$ such that $T \nvdash G_{T}$ and $T \nvdash \neg G_{T}$. (2) $T$ cannot prove its own consistency statement $\operatorname{Con}(T)$."),
                ],
                "Computability Proof via Halting Undecidability",
                r"Suppose for contradiction that $T$ were both consistent and complete. Then we could decide the Halting Problem $H_{\mathrm{TM}}$ algorithmically: given $\langle M, w \rangle$, encode 'machine $M$ halts on $w$' as an arithmetic sentence $\varphi_{M,w}$ and enumerate all finite proofs in $T$ in lexicographic order. By completeness, we would eventually find either a proof of $\varphi_{M,w}$ (output ACCEPT) or a proof of $\neg\varphi_{M,w}$ (output REJECT); by consistency, the answer is guaranteed right — contradicting Turing's Theorem 35.1! Formalizing the implication $\operatorname{Con}(T) \implies G_{T}$ inside $T$ shows that if $T \vdash \operatorname{Con}(T)$, then $T \vdash G_{T}$, forcing $T$ to be inconsistent (Second Incompleteness Theorem). $\blacksquare$"
            ),
            *thm(
                "35.3",
                "Cook–Levin Theorem (NP-Completeness of Boolean Satisfiability, 1971)",
                [
                    para(r"Boolean Satisfiability ($\mathsf{SAT}$, and its restricted 3-literal form $3\text{-}\mathsf{SAT}$) is $\mathsf{NP}$-complete. Consequently, $\mathsf{P} = \mathsf{NP}$ if and only if $3\text{-}\mathsf{SAT}$ admits a deterministic polynomial-time algorithm."),
                ],
                "Computation Tableau Encoding",
                r"Checking a truth assignment for $\mathsf{SAT}$ takes linear time, so $\mathsf{SAT} \in \mathsf{NP}$. Conversely, given any $A \in \mathsf{NP}$ verified by a nondeterministic Turing Machine $N$ in $n^{k}$ steps, represent the entire $n^{k} \times n^{k}$ space-time computation tableau using $O(n^{2k})$ Boolean indicator variables $x_{i,j,s}$ ('cell $j$ at step $i$ holds symbol/state $s$'). Express four constraints in CNF: valid start configuration, unique symbol per cell, legal local $2 \times 3$ transition windows matching $\delta$, and appearance of $q_{\mathrm{acc}}$ — producing a polynomial-size CNF formula satisfiable iff $N$ accepts $w$. $\blacksquare$"
            ),
        ],
    }

    s3 = {
        "num": "35.3",
        "title": "Deterministic Chaos, Bifurcation Cascades, Lyapunov Exponents & Fractals",
        "blocks": [
            intuition(r"Chaos is NOT randomness — it is completely deterministic evolution that stretches and folds phase space like baker's dough, amplifying microscopic $10^{-16}$ rounding errors exponentially ($e^{\lambda t}$) until long-term forecasts become impossible even with exact equations."),
            para(r"For a 1D iterated map $x_{n+1} = f(x_{n})$, the Lyapunov exponent $\lambda(x_{0}) = \lim_{N\to\infty}\frac{1}{N}\sum_{n=0}^{N-1}\ln|f'(x_{n})|$ quantifies average exponential divergence of infinitesimal perturbations: $\lambda > 0$ signals deterministic chaos. As the control parameter $r$ increases in the Logistic Map $x_{n+1} = r x_{n}(1 - x_{n})$, stable equilibria undergo an infinite cascade of period-doubling bifurcations ($r_{1}=3,\; r_{2}=1+\sqrt{6}\approx 3.449,\; \dots$) accumulating at $r_{\infty} \approx 3.56995$ at the universal Feigenbaum ratio $\delta = \lim \frac{r_{k}-r_{k-1}}{r_{k+1}-r_{k}} \approx 4.6692016$."),
            display(r"$\lambda(x_{0}) = \lim_{N \to \infty}\frac{1}{N}\sum_{n=0}^{N-1}\ln|f'(x_{n})|, \qquad d_{H}(F) = \lim_{\varepsilon \to 0}\frac{\ln N(\varepsilon)}{\ln(1/\varepsilon)}.$"),
            figure(
                17,
                "assets/img/figures/fig-17-ch35.png",
                r"Figure 17 (Encyclopedia Vol. V Visual Anchor): (Left) Logistic map bifurcation cascade $x_{n+1} = rx_{n}(1 - x_{n})$ transitioning through universal period-doubling to deterministic chaos past the Feigenbaum threshold $r_{\infty} \approx 3.57$. (Right) Empirical implied volatility skew and term structure across maturities compared against flat Black–Scholes volatility."
            ),
            walkthrough("Finding the Exact First Period-Doubling Threshold r = 3", [
                r"Fixed points of $f_{r}(x) = rx(1 - x)$ solve $x^{*} = rx^{*}(1 - x^{*})$, giving $x^{*} = 0$ and $x^{*} = 1 - 1/r$ (for $r > 1$).",
                r"Compute stability via the multiplier $f_{r}'(x) = r(1 - 2x)$ at $x^{*} = 1 - 1/r$: $f_{r}'(1 - 1/r) = r(1 - 2 + 2/r) = 2 - r$.",
                r"Stability requires $|2 - r| < 1 \iff 1 < r < 3$. Exactly at $r = 3$, the multiplier crosses $-1$, destabilizing the fixed point and giving birth to an alternating period-2 cycle!"
            ]),
            pitfall(r"Deterministic chaos requires nonlinearity AND sufficient phase-space dimension: by Poincaré–Bendixson, continuous-time autonomous ODEs in $\mathbb{R}^{2}$ can NEVER be chaotic (trajectories cannot cross!). Chaos in continuous flows begins at dimension $3$ (such as the Lorenz system $\dot{x} = \sigma(y-x), \dot{y} = x(\rho-z)-y, \dot{z} = xy-\beta z$), whereas discrete maps like the logistic map are already chaotic in 1D!"),
            *thm(
                "35.4",
                "Exact Chaos & Lyapunov Exponent λ = ln 2 of the Logistic Map at r = 4",
                [
                    para(r"Under $x_{n} = \sin^{2}(\pi\theta_{n})$, the logistic map $x_{n+1} = 4x_{n}(1 - x_{n})$ conjugates smoothly to the angle-doubling map $\theta_{n+1} = 2\theta_{n} \pmod{1}$, proving its exact Lyapunov exponent is $\lambda = \ln 2 \approx 0.6931 > 0$."),
                ],
                "Trigonometric Topological Conjugacy",
                r"Substitute $x_{n} = \sin^{2}(\pi\theta_{n})$ into the right-hand side: $4x_{n}(1 - x_{n}) = 4\sin^{2}(\pi\theta_{n})\cos^{2}(\pi\theta_{n}) = (2\sin(\pi\theta_{n})\cos(\pi\theta_{n}))^{2} = \sin^{2}(2\pi\theta_{n}) = \sin^{2}(\pi\theta_{n+1})$, where $\theta_{n+1} = 2\theta_{n} \pmod{1}$! Because every step doubles $\theta_{n}$ in binary (shifting bits left by 1 position), every single iteration multiplies infinitesimal errors by $2$, yielding exact Lyapunov exponent $\lambda = \ln 2 > 0$ — destroying exactly $1$ full bit of initial-condition precision per iteration! $\blacksquare$"
            ),
        ],
    }

    s4 = {
        "num": "35.4",
        "title": "Worked Examples & Mastery Problems (35.1 – 35.6)",
        "blocks": [
            *ex(
                "35.1",
                "Hausdorff / Box-Counting Fractal Dimension of the Middle-Thirds Cantor Set",
                r"Compute the exact fractal dimension of the standard Cantor set $C \subset [0, 1]$ constructed by repeatedly removing the open middle third of every interval.",
                [
                    sol(r"After $k$ steps, $C$ is covered by $N(\varepsilon_{k}) = 2^{k}$ disjoint closed intervals each of length $\varepsilon_{k} = 3^{-k}$. Therefore $d_{H}(C) = \lim_{k\to\infty}\frac{\ln(2^{k})}{\ln(3^{k})} = \frac{\ln 2}{\ln 3} \approx 0.6309$ — strictly between a 0D finite point cloud and a 1D line segment, even though its Lebesgue length is $0$!"),
                ]
            ),
            *ex(
                "35.2",
                "Divergence & Volume Contraction of the 3D Lorenz Strange Attractor",
                r"Compute the phase-space divergence $\nabla \cdot F$ of the Lorenz system $\dot{x} = \sigma(y - x)$, $\dot{y} = x(\rho - z) - y$, $\dot{z} = xy - \beta z$ ($\sigma=10, \beta=8/3$) and deduce the volume of its attractor.",
                [
                    sol(r"$\nabla \cdot F = \frac{\partial\dot{x}}{\partial x} + \frac{\partial\dot{y}}{\partial y} + \frac{\partial\dot{z}}{\partial z} = -\sigma - 1 - \beta = -\frac{41}{3} < 0$. By Liouville's Theorem, any 3D volume shrinks exponentially as $V(t) = V(0)e^{-(\sigma+1+\beta)t} \to 0$, forcing all trajectories onto a zero-volume fractal strange attractor of dimension $\approx 2.06$!"),
                ]
            ),
            tier("Tier 1–3: Computability, Complexity, Gödel & Chaos Problems"),
            *prob("35.1", "Tarski's Undefinability of Arithmetic Truth",
                  r"Explain why no formula $\operatorname{True}(x)$ in Peano Arithmetic can define the exact set of Gödel numbers of all true arithmetic sentences.",
                  r"If $\operatorname{True}(x)$ existed, the Diagonal Lemma would construct a Liar sentence $L$ satisfying $L \iff \neg\operatorname{True}(\ulcorner L \urcorner)$, immediately contradicting the truth equivalence $L \iff \operatorname{True}(\ulcorner L \urcorner)$!"),
            *prob("35.2", "Non-Recursively Enumerable Complement of the Halting Problem",
                  r"Prove that $\overline{A_{\mathrm{TM}}}$ is NOT even recursively enumerable (recognizable).",
                  r"A language is decidable iff both $L$ and $\overline{L}$ are recognizable (run both recognizers in parallel). Since $A_{\mathrm{TM}}$ is recognizable (simulate $M$ on $w$) yet undecidable, its complement $\overline{A_{\mathrm{TM}}}$ cannot be recognizable!"),
            *prob("35.3", "Polynomial Reduction CLIQUE ≤ₚ INDEPENDENT SET",
                  r"Prove $\mathsf{INDEPENDENT\ SET}$ is $\mathsf{NP}$-complete given that $\mathsf{CLIQUE}$ is $\mathsf{NP}$-complete.",
                  r"Given $(G, k)$, construct the complement graph $\overline{G}$ (flip every edge/non-edge in $O(|V|^{2})$ time). A subset $S \subseteq V$ is a $k$-clique in $G$ iff $S$ is an independent set of size $k$ in $\overline{G}$."),
            *prob("35.4", "Mandelbrot Set Escape Criterion",
                  r"For $f_{c}(z) = z^{2} + c$ with $z_{0} = 0$, show that if $|z_{n}| > \max(2, |c|)$ for some $n$, then $|z_{k}| \to \infty$ (so $c$ lies outside the Mandelbrot set).",
                  r"Let $R = \max(2, |c|)$ and write $|z_{n}| = R + \delta$ ($\delta > 0$). By reverse triangle inequality, $|z_{n+1}| = |z_{n}^{2} + c| \geq |z_{n}|^{2} - |c| \geq |z_{n}|(|z_{n}| - 1) \geq (1 + \delta)|z_{n}|$, growing exponentially to $\infty$!"),
        ],
    }

    return make_chapter(
        35,
        "Computability, Complexity Theory, Gödel Incompleteness & Chaos",
        "The Fundamental Limits of Algorithms, Proofs & Prediction",
        r"Mathematics reaches its deepest self-awareness when it proves its own boundaries: Turing's Halting Problem marks the edge of computation, Gödel's Incompleteness marks the edge of formal provability, Cook–Levin frames P vs. NP, and Lyapunov chaos marks the edge of deterministic prediction.",
        st,
        [s1, s2, s3, s4],
    )


def main():
    with open(TREATISE_JS, "r", encoding="utf-8") as fh:
        raw = fh.read().strip()

    prefix = "window.TREATISE = "
    assert raw.startswith(prefix), "Unexpected treatise.js prefix"
    payload = raw[len(prefix):]
    if payload.endswith(";"):
        payload = payload[:-1]
    data = json.loads(payload)

    # Remove any prior Ch. 31-35 so this script is 100% idempotent
    data["chapters"] = [c for c in data["chapters"] if c["num"] < 31]

    new_chapters = [ch31(), ch32(), ch33(), ch34(), ch35()]
    data["chapters"].extend(new_chapters)

    # Update Volume V metadata to encompass Ch. 23-35
    vol5 = next(v for v in data["volumes"] if v["id"] == 5)
    vol5["name"] = "Pure Math, Geometry, Statistics, Topology, Logic & Chaos"
    vol5["chapters"] = list(range(23, 36))
    vol5["blurb"] = (
        "Number Theory & Cryptography · Abstract Algebra & Galois · Graph Theory · "
        "Real, Complex & Functional Analysis · Manifolds, Lie Groups & Variations · "
        "PDEs, Game Theory, Time Series & Kalman · Logic & Cardinality · "
        "Lebesgue, Statistics, Martingales & Causality · Algebraic Topology, "
        "Algebraic Geometry & Category Theory · Computability, Gödel & Chaos"
    )

    # Recompute exact metadata statistics
    chapters = data["chapters"]
    stats = {
        "chapters": len(chapters),
        "sections": sum(len(c["sections"]) for c in chapters),
        "theorems": sum(
            1 for c in chapters for s in c["sections"]
            for b in s["blocks"] if b["type"] == "theorem"
        ),
        "examples": sum(
            1 for c in chapters for s in c["sections"]
            for b in s["blocks"] if b["type"] == "example"
        ),
        "problems": sum(
            1 for c in chapters for s in c["sections"]
            for b in s["blocks"] if b["type"] in ("problem", "exam")
        ),
        "displays": sum(
            1 for c in chapters for s in c["sections"]
            for b in s["blocks"] if b["type"] == "display"
        ),
        "figures": sum(
            1 for c in chapters for s in c["sections"]
            for b in s["blocks"] if b["type"] == "figure"
        ),
        "pages": 334,
    }
    data["meta"]["stats"] = stats
    data["meta"]["source"] = "TheUnabridgedEncyclopediaofMathematics.pdf"

    with open(TREATISE_JS, "w", encoding="utf-8") as fh:
        fh.write("window.TREATISE = ")
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write(";\n")

    print(f"Updated {TREATISE_JS} ({os.path.getsize(TREATISE_JS)/1024:.0f} KB)")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
