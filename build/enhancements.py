"""Complete syllabus fidelity enhancements applied during build.py:
  1. Chapter motivation boxes (Ch 1-10) & Plain-English Symbol Decoder /
     Master Rosetta Stone tables (Ch 11-22)
  2. All 12 high-resolution multi-panel figures extracted from the treatise PDF
  3. Clean, exact LaTeX for all 11 Volume IV Theorems (11.1-21.1) + Tier 4 dividers
  4. All 30 Tier 1/2/3 dividers for Chapters 1-10 graded practice problems
  5. Clean, verified LaTeX solutions for all 60 remaining PDF-garbled problems
"""
import re


def md_runs(text):
    runs = []
    for part in re.split(r"(\$[^$]+\$)", text):
        if not part:
            continue
        if len(part) > 1 and part[0] == "$" and part[-1] == "$":
            runs.append({"k": "math", "latex": part[1:-1]})
        else:
            runs.append({"k": "text", "v": part})
    return runs


def para(text):
    return {"type": "para", "runs": md_runs(text)}


def display(text):
    return {"type": "display", "runs": md_runs(text)}


def sol(text, label="Step-by-Step Solution"):
    return {"type": "solution", "label": label, "runs": md_runs(text)}


def proof(title, text):
    return {"type": "proof", "title": title, "runs": md_runs(text)}


def verify(text):
    return {"type": "verify", "label": "Verification & Structural Takeaway",
            "runs": md_runs(text)}


# =========================================================================
# 1. CHAPTER MOTIVATION CALLOUTS (Ch 1-10) & SYMBOL / ROSETTA TABLES (Ch 11-22)
# =========================================================================

INTRO_BOXES = {
    1: {
        "title": "Why Sets, Relations, and Functions Are the Bedrock of All Mathematics",
        "body": (
            r"Every object in modern mathematics — whether a real number, a geometric curve, "
            r"a probability space $(\Omega, \mathcal{F}, \mathbb{P})$, or a deep neural network "
            r"$f_{\theta}: \mathbb{R}^{d} \to \mathbb{R}^{k}$ — is constructed out of sets and "
            r"mappings between sets. We begin with axiomatic set operations, De Morgan duality, "
            r"and inclusion-exclusion, then classify binary relations into equivalence partitions, "
            r"and finally establish when a function $f: A \to B$ is bijective and possesses a "
            r"well-defined inverse $f^{-1}$."
        ),
    },
    2: {
        "title": "Why Complex Numbers & Polynomial Inequalities Govern Engineering, Quantum Physics & Finance",
        "body": (
            r"Real polynomials like $x^{2} + 1 = 0$ fail to have real roots, blocking the "
            r"factorization of matrices and differential operators. Adjoining the imaginary unit "
            r"$i = \sqrt{-1}$ makes $\mathbb{C}$ algebraically closed (every degree-$n$ polynomial "
            r"has exactly $n$ complex roots) and turns 2D plane rotations into simple multiplication "
            r"by $e^{i\theta}$. Meanwhile, quadratic location-of-roots and wavy-curve inequalities "
            r"govern stability regions of dynamical systems, variance positivity, and no-arbitrage bounds."
        ),
    },
    3: {
        "title": "Why Combinatorics, Binomial Expansions & Series Power Probability, Algorithms & Finance",
        "body": (
            r"Counting discrete configurations (permutations, combinations, stars-and-bars, "
            r"derangements) is the foundation of discrete probability, binomial option trees, and "
            r"algorithm complexity. Meanwhile, the Binomial Theorem and Geometric / "
            r"Arithmetico-Geometric series yield bond annuities, perpetuities, and Taylor approximations."
        ),
    },
    4: {
        "title": "Why Matrices & Determinants Are the Language of Linear Systems, Geometry & Neural Networks",
        "body": (
            r"A matrix $A \in \mathbb{R}^{m \times n}$ is a linear transformation that stretches, "
            r"rotates, and projects space, while its determinant $\det(A)$ measures the signed "
            r"$n$-dimensional volume scaling factor of that transformation. If $\det(A) = 0$, "
            r"$A$ crushes space onto a lower-dimensional hyperplane and cannot be inverted; if "
            r"$\det(A) \neq 0$, volume is preserved up to scale and $A^{-1} = \frac{1}{\det A}\operatorname{adj}(A)$ "
            r"uniquely reverses the map."
        ),
    },
    5: {
        "title": "Why Coordinate Geometry & Conics Connect Classical Geometry to Optimization & Physics",
        "body": (
            r"René Descartes' invention of coordinates turns every geometric locus into an algebraic "
            r"equation $F(x, y) = 0$. In machine learning and optimization, straight lines are decision "
            r"hyperplanes $w^{T}x + b = 0$, circles and ellipses are level sets of quadratic loss "
            r"functions $(x - \mu)^{T}\Sigma^{-1}(x - \mu) = c$, and parabolas and hyperbolas govern "
            r"projectile trajectories, gravitational orbits, and hyperbolic market-impact curves."
        ),
    },
    6: {
        "title": "Why Differential Calculus Is the Engine of Physics, Optimization & Deep Learning",
        "body": (
            r"Differential calculus studies how functions change locally when their input is perturbed "
            r"by an infinitesimal $dx$. Every gradient descent step $\theta_{t+1} = \theta_{t} - \eta \nabla \mathcal{L}(\theta_{t})$ "
            r"in training an LLM and every Delta–Gamma option hedge $\Delta = \frac{\partial V}{\partial S}$, "
            r"$\Gamma = \frac{\partial^{2} V}{\partial S^{2}}$ on a trading desk is a direct application "
            r"of the derivatives and Taylor expansions mastered in this chapter."
        ),
    },
    7: {
        "title": "Why Integration & Differential Equations Govern Continuous Probability, Physics & Finance",
        "body": (
            r"By the Fundamental Theorem of Calculus, integration is the inverse of differentiation — "
            r"accumulating infinitesimal slices $f(x)\,dx$ into areas, volumes, expected values "
            r"$\mathbb{E}[g(X)] = \int g(x)f_{X}(x)\,dx$, and discounted option prices. Differential "
            r"equations describe laws of motion in time and asset price, from Newton's mechanics to "
            r"the Vasicek interest-rate model and the Black–Scholes PDE."
        ),
    },
    8: {
        "title": "Why Trigonometry & Inverse Trig Govern Waves, Rotations, Signal Processing & Transformers",
        "body": (
            r"Trigonometry begins with ratios of a right triangle, extends to periodic waves on the "
            r"unit circle $x^{2} + y^{2} = 1$, and culminates in Fourier analysis and Rotary Position "
            r"Embeddings (RoPE) in modern Large Language Models. Inverse trigonometric functions "
            r"restrict domains to principal monotone branches so angles can be uniquely recovered "
            r"from ratios and integrated in calculus."
        ),
    },
    9: {
        "title": "Why 3D Vectors, Hyperplanes & Linear Programming Power Computer Vision & Operations Research",
        "body": (
            r"Vectors generalize numbers to multi-dimensional directed quantities with magnitude and "
            r"direction. The dot product measures alignment and orthogonal projection, the cross product "
            r"constructs surface normals in 3D graphics, and Linear Programming optimizes linear "
            r"objectives over polyhedral constraints in supply chains and arbitrage detection."
        ),
    },
    10: {
        "title": "Why Statistics & Conditional Probability Are the Core of Data Science & Quantitative Finance",
        "body": (
            r"Descriptive statistics compresses noisy datasets into location ($\bar{x}$, Median) and "
            r"dispersion ($\sigma^{2}$, CV), while Kolmogorov's probability axioms and Bayes' Theorem "
            r"provide the formal mathematical rules for updating beliefs $P(H \mid E)$ when new market "
            r"or sensor evidence $E$ arrives."
        ),
    },
}

SYMBOL_TABLES = {
    11: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (CSE Analogy)", "Concrete Simple Example"],
        "rows": [
            [r"$f: X \to Y$ (Bijection)",
             r"Lossless 1-to-1 lookup table where every input $x$ maps to a unique $y$ and can be inverted via $f^{-1}(y) = x$.",
             r"$y = 2x + 3$ has inverse $x = \frac{y-3}{2}$. By contrast, $\operatorname{ReLU}(x) = \max(0, x)$ crushes $-5$ and $-2$ to $0$ (not injective!)."],
            [r"$\sum_{k=1}^{n} a_{k}$ & $\prod_{k=1}^{n} a_{k}$",
             r"A for-loop that adds ($\sum$) or multiplies ($\prod$) terms. Natural log turns $\prod$ into $\sum$: $\ln \prod a_{k} = \sum \ln a_{k}$.",
             r"For $a = [2, 3, 4]$, $\sum a_{k} = 9$ and $\prod a_{k} = 24$."],
            [r"Convex $f(x)$",
             r"Bowl-shaped curve ($\cup$) where the straight line between any two points lies above the curve ($f''(x) \geq 0$).",
             r"For $f(x) = x^{2}$, the average of $1^{2}=1$ and $3^{2}=9$ is $5$, strictly greater than the midpoint squared $2^{2}=4$."],
            [r"Complex $z = x + iy$",
             r"A 2D vector $(x, y)$ where multiplying by $i$ ($i^{2} = -1$) rotates the point $90^{\circ}$ counterclockwise.",
             r"$1 \times i = i$ ($90^{\circ}$); $i \times i = -1$ ($180^{\circ}$); $-1 \times i = -i$ ($270^{\circ}$); $-i \times i = 1$ ($360^{\circ}$)."],
        ],
    },
    12: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (CSE Analogy)", "Concrete Simple Example"],
        "rows": [
            [r"$f'(x) = \frac{df}{dx}$",
             r"Sensitivity multiplier: nudging $x$ by $\Delta x$ changes output $f(x)$ by $\approx f'(x)\,\Delta x$.",
             r"For $f(x) = x^{2}$, $f'(3) = 6$, so nudging $3 \to 3.01$ increases $x^{2}$ by $\approx 6(0.01) = 0.06$ (exact: $9.0601$)."],
            [r"$\nabla f(x) \in \mathbb{R}^{n}$",
             r"Gradient vector: column vector of partial derivatives $\left[\frac{\partial f}{\partial x_{1}}, \ldots, \frac{\partial f}{\partial x_{n}}\right]^{\top}$ pointing steepest uphill.",
             r"For $f(x, y) = x^{2}y + 3y$, $\nabla f = [2xy,\; x^{2}+3]^{\top}$. At $(1, 2)$, $\nabla f = [4, 4]^{\top}$."],
            [r"Jacobian $J_{f}(x)$",
             r"Matrix of all partial derivatives $J_{ij} = \frac{\partial y_{i}}{\partial x_{j}}$ for a vector layer $y = f(x) \in \mathbb{R}^{m}$.",
             r"For a linear neural layer $y = Wx + b$, the Jacobian with respect to $x$ is simply $J_{f}(x) = W$."],
            [r"Hessian $H_{f}(x)$",
             r"Symmetric $n \times n$ matrix of second derivatives $H_{ij} = \frac{\partial^{2} f}{\partial x_{i}\partial x_{j}}$ encoding local curvature.",
             r"For $f(x, y) = 2x^{2} + 5y^{2}$, $H = \begin{pmatrix}4 & 0 \\ 0 & 10\end{pmatrix} \succ 0$ (strictly convex bowl)."],
        ],
    },
    13: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (Zero Jargon)", "Concrete Simple Example"],
        "rows": [
            [r"Radian Angle $\theta$",
             r"Arc-length walked around a circle of radius $1$ ($180^{\circ} = \pi \approx 3.1416\text{ rad}$, $90^{\circ} = \frac{\pi}{2}$, $60^{\circ} = \frac{\pi}{3}$, $45^{\circ} = \frac{\pi}{4}$, $30^{\circ} = \frac{\pi}{6}$).",
             r"Walking $1/4$ around the unit circle is $\theta = \frac{\pi}{2}\text{ rad}$ ($90^{\circ}$), landing at $(x, y) = (0, 1)$."],
            [r"$\cos\theta,\;\sin\theta,\;\tan\theta$",
             r"$\cos\theta = x$-coordinate; $\sin\theta = y$-coordinate; $\tan\theta = \frac{\sin\theta}{\cos\theta} = \frac{y}{x}$ (slope of ray).",
             r"At $\theta = \frac{\pi}{4}$ ($45^{\circ}$), $\cos\frac{\pi}{4} = \sin\frac{\pi}{4} = \frac{\sqrt{2}}{2}$, and slope $\tan\frac{\pi}{4} = 1$."],
            [r"Wave $R\cos(\omega t - \phi)$",
             r"Oscillation with peak height $R$, angular frequency $\omega = 2\pi f$, and phase shift $\phi$.",
             r"$3\cos(\omega t) + 4\sin(\omega t) = 5\cos(\omega t - \phi)$ has peak amplitude $\sqrt{3^{2} + 4^{2}} = 5$."],
            [r"$\sinh x,\;\cosh x,\;\tanh x$",
             r"Real-exponential cousins of trig: $\cosh x = \frac{e^{x}+e^{-x}}{2}$, $\sinh x = \frac{e^{x}-e^{-x}}{2}$, $\tanh x = \frac{\sinh x}{\cosh x} \in (-1, 1)$.",
             r"$\cosh^{2}x - \sinh^{2}x = 1$, and $\frac{d}{dx}\tanh x = \operatorname{sech}^{2}x = 1 - \tanh^{2}x$."],
        ],
    },
    14: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (CSE Analogy)", "Concrete Simple Example"],
        "rows": [
            [r"Matrix-Vector $Ax$",
             r"Weighted sum of the columns of $A$ using the entries of $x$ as weights.",
             r"$\begin{pmatrix}1 & 2 \\ 3 & 4\end{pmatrix}\begin{pmatrix}5 \\ 6\end{pmatrix} = 5\begin{pmatrix}1 \\ 3\end{pmatrix} + 6\begin{pmatrix}2 \\ 4\end{pmatrix} = \begin{pmatrix}17 \\ 39\end{pmatrix}.$"],
            [r"Rank $r$ & $N(A)$",
             r"Rank: number of independent columns. Nullspace $N(A)$: inputs crushed to $Ax = 0$ ($\dim N(A) = n - r$).",
             r"$\begin{pmatrix}1 & 2 \\ 2 & 4\end{pmatrix}$ has rank $1$, and $x = \begin{pmatrix}2 \\ -1\end{pmatrix}$ lies in $N(A)$."],
            [r"Eigenvalue $Av = \lambda v$",
             r"Special direction $v$ that $A$ stretches by $\lambda$ without rotating.",
             r"$\operatorname{tr}(A) = \sum \lambda_{i}$ and $\det(A) = \prod \lambda_{i}$."],
            [r"SVD $A = U\Sigma V^{\top}$",
             r"Factors any $m \times n$ matrix into rotation $V^{\top}$, axis stretches $\sigma_{i} \geq 0$, and rotation $U$.",
             r"Truncating to top $k$ singular values $\sum_{i=1}^{k} \sigma_{i} u_{i} v_{i}^{\top}$ powers PCA and LoRA."],
        ],
    },
    15: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (Zero Jargon)", "Concrete Simple Example"],
        "rows": [
            [r"$\mathbb{P}(A \mid B)$",
             r"Probability of $A$ given $B$ has already occurred: $\frac{\mathbb{P}(A \cap B)}{\mathbb{P}(B)}$.",
             r"Rolling a die: $\mathbb{P}(X=6) = \frac{1}{6}$, but given $X$ is even $\{2, 4, 6\}$, $\mathbb{P}(X=6 \mid \text{even}) = \frac{1}{3}$."],
            [r"$\mathbb{E}[X]$ & $\operatorname{Var}(X)$",
             r"$\mathbb{E}[X] = \mu$ is center of mass; $\operatorname{Var}(X) = \mathbb{E}[X^{2}] - (\mathbb{E}[X])^{2}$ is squared spread.",
             r"If $X \in \{0, 10\}$ with $50\%$ chance each: $\mathbb{E}[X] = 5$, $\mathbb{E}[X^{2}] = 50$, and $\operatorname{Var}(X) = 50 - 25 = 25$."],
            [r"MLE vs. MAP",
             r"MLE: parameters maximizing data likelihood. MAP: MLE plus prior regularization ($\ell_{2}$ Ridge or $\ell_{1}$ Lasso).",
             r"Observing $3$ Heads in $3$ tosses gives $\hat{p}_{\mathrm{MLE}} = 1.0$; adding a $\operatorname{Beta}(2, 2)$ prior gives $\hat{p}_{\mathrm{MAP}} = \frac{4}{5} = 0.80$."],
            [r"$H(P)$ & $D_{\mathrm{KL}}(P \| Q)$",
             r"$H(P) = -\sum P(x)\ln P(x)$ measures surprise; $D_{\mathrm{KL}}(P \| Q) \geq 0$ measures extra nats wasted using $Q$ instead of $P$.",
             r"Minimizing LLM Cross-Entropy $H(P, Q) = H(P) + D_{\mathrm{KL}}(P \| Q)$ is identical to minimizing $D_{\mathrm{KL}}(P \| Q)$."],
        ],
    },
    16: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (Zero Jargon)", "Concrete Simple Example"],
        "rows": [
            [r"Condition Number $\kappa = \frac{L}{\mu}$",
             r"Ratio of steepest wall curvature $L = \lambda_{\max}$ to flattest valley curvature $\mu = \lambda_{\min}$.",
             r"For $f(x, y) = \frac{1}{2}(x^{2} + 100y^{2})$, $\kappa = 100$ (narrow canyon where vanilla SGD zig-zags)."],
            [r"KKT Multiplier $\lambda_{i}^{*}$",
             r"Shadow price: rate at which optimal value improves if constraint $g_{i}(x) \leq 0$ is relaxed.",
             r"Complementary slackness $\lambda_{i}^{*} g_{i}(x^{*}) = 0$: either constraint is active ($g_{i} = 0$) or $\lambda_{i}^{*} = 0$."],
            [r"Soft-Threshold $S_{\lambda}(w)$",
             r"Lasso ($\ell_{1}$) shrinkage operator pulling $w$ toward $0$ by $\lambda$ and setting $|w| \leq \lambda$ to exact $0$.",
             r"$S_{0.5}(1.8) = 1.3$, $S_{0.5}(-1.2) = -0.7$, and $S_{0.5}(0.3) = 0$."],
            [r"Kelly Fraction $f^{*}$",
             r"Bet size maximizing expected log-wealth growth $\mathbb{E}[\ln(1 + fX)]$.",
             r"Continuous Kelly: $f^{*} = \frac{\mu - r_{f}}{\sigma^{2}}$; discrete binary bet ($b:1$ odds): $f^{*} = \frac{bp - q}{b}$."],
        ],
    },
    17: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (Zero Jargon)", "Concrete Simple Example"],
        "rows": [
            [r"$W_{t}$ & $dW_{t}$",
             r"Standard Brownian motion starting at $W_{0} = 0$ with Gaussian increments $dW_{t} = \sqrt{dt}\,Z \sim \mathcal{N}(0, dt)$.",
             r"Over $dt = 0.01\text{ yr}$, $\operatorname{Std}(dW_{t}) = \sqrt{0.01} = 0.10$ ($10\times$ larger than $dt$)."],
            [r"$(dW_{t})^{2} = dt$",
             r"Squaring a random step of $\pm\sqrt{dt}$ gives $(\pm\sqrt{dt})^{2} = +dt$ deterministically!",
             r"Forces second derivatives $\frac{1}{2}\sigma^{2} f''(x)$ into first-order time $dt$ (Itô's Lemma)."],
            [r"Risk-Neutral $\mathbb{Q}$",
             r"Pricing measure where assets grow at risk-free rate $r$ because stock drift $\mu$ is eliminated by delta-hedging.",
             r"$V_{0} = e^{-rT}\mathbb{E}^{\mathbb{Q}}[\Phi(S_{T})]$ is completely independent of real-world drift $\mu$."],
            [r"Greeks $\Delta, \Gamma, \mathcal{V}, \Theta$",
             r"Sensitivities of option value $V(S, t, \sigma)$: $\Delta = \frac{\partial V}{\partial S}$, $\Gamma = \frac{\partial^{2} V}{\partial S^{2}}$, $\mathcal{V} = \frac{\partial V}{\partial \sigma}$, $\Theta = \frac{\partial V}{\partial t}$.",
             r"Shorting $\Delta = N(d_{1})$ shares per Call eliminates first-order price risk $dS_{t}$."],
        ],
    },
    18: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (CSE Analogy)", "Concrete Simple Example"],
        "rows": [
            [r"Machine Epsilon $\varepsilon_{\mathrm{mach}}$",
             r"Smallest gap between $1.0$ and the next floating-point number ($\approx 2.22 \times 10^{-16}$ in FP64).",
             r"Subtracting nearly equal numbers causes catastrophic cancellation."],
            [r"Newton Step $x_{k+1}$",
             r"$x_{k+1} = x_{k} - \frac{g(x_{k})}{g'(x_{k})}$; doubles accurate digits every iteration.",
             r"Solves $C_{\mathrm{BS}}(\sigma) - C_{\mathrm{mkt}} = 0$ via Vega $g'(\sigma) = \mathcal{V}(\sigma)$."],
            [r"Crank–Nicolson PDE",
             r"50–50 average of Explicit and Implicit finite differences; unconditionally stable $O(\Delta t^{2} + \Delta S^{2})$.",
             r"Tridiagonal system solved in $O(M)$ time via the Thomas algorithm."],
            [r"Control Variate $Y^{*}$",
             r"$Y^{*} = Y - \beta^{*}(C - \mathbb{E}[C])$ shrinks Monte Carlo variance by $1 - \rho_{YC}^{2}$.",
             r"$\rho = 0.99$ reduces required simulation paths by $50\times$!"],
        ],
    },
    19: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (LLM Analogy)", "Concrete Simple Example"],
        "rows": [
            [r"$Q, K, V \in \mathbb{R}^{N \times d_{k}}$",
             r"Query ($Q$): what a token looks for; Key ($K$): what each token advertises; Value ($V$): payload passed forward.",
             r"High dot product $q_{i}^{\top}k_{j}$ routes token $j$'s value vector $v_{j}$ into token $i$."],
            [r"$\frac{1}{\sqrt{d_{k}}}$ Scaling",
             r"Restores unit variance $\operatorname{Var}(q^{\top}k / \sqrt{d_{k}}) = 1$ so Softmax does not saturate into a $0/1$ step function.",
             r"For $d_{k} = 64$, dividing by $\sqrt{64} = 8$ prevents vanishing attention gradients."],
            [r"Residual $x + F(x)$",
             r"Additive gradient highway $\frac{\partial x_{l+1}}{\partial x_{l}} = I + \frac{\partial F_{l}}{\partial x_{l}}$ carrying upstream gradients back to Layer 1.",
             r"Even if $\frac{\partial F_{l}}{\partial x_{l}} = 0$, the identity term $I$ preserves gradient flow."],
            [r"RMSNorm",
             r"Normalizes $x$ by root-mean-square length $\sqrt{\frac{1}{d}\sum_{i=1}^{d} x_{i}^{2} + \varepsilon}$ with scale invariance.",
             r"For $x = [3, 3, 3, 3]^{\top}$, $\operatorname{RMS}(x) = 3 \implies \bar{x} = [1, 1, 1, 1]^{\top}$."],
        ],
    },
    20: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (Zero Jargon)", "Concrete Simple Example"],
        "rows": [
            [r"$V^{*}(s)$ & $Q^{*}(s, a)$",
             r"Optimal expected discounted return from state $s$ (or state-action $(s, a)$); Advantage $A(s, a) = Q(s, a) - V(s)$.",
             r"$A(s, a) > 0$ means action $a$ beats the policy's average behavior in state $s$."],
            [r"Bellman Backup $\mathcal{T}$",
             r"$(\mathcal{T}V)(s) = \max_{a}\left[R(s, a) + \gamma\sum_{s'}P(s' \mid s, a)V(s')\right]$ contracts error by $\gamma$ per step.",
             r"$\|\mathcal{T}U - \mathcal{T}V\|_{\infty} \leq \gamma\|U - V\|_{\infty}$."],
            [r"PPO Ratio $r_{t}(\theta)$",
             r"Likelihood ratio $\frac{\pi_{\theta}(a_{t} \mid s_{t})}{\pi_{\mathrm{old}}(a_{t} \mid s_{t})}$ clipped to $[1 - \varepsilon, 1 + \varepsilon]$.",
             r"Halts destructive policy jumps when $r_{t}$ strays outside $[0.8, 1.2]$."],
            [r"Almgren–Chriss $\kappa$",
             r"Urgency $\kappa = \sqrt{\frac{\lambda\sigma^{2}}{\eta}}$ trading off price variance $\lambda\sigma^{2}$ against temporary market impact $\eta$.",
             r"Trajectory $x^{*}(t) = X_{0}\frac{\sinh(\kappa(T - t))}{\sinh(\kappa T)}$ converges to linear TWAP as $\kappa \to 0$."],
        ],
    },
    21: {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning (Zero Jargon)", "Concrete Simple Example"],
        "rows": [
            [r"Volatility Skew",
             r"OTM crash puts ($K < S_{0}$) trade at higher $\sigma_{\mathrm{imp}}$ than ATM calls due to crash jumps and negative spot-vol correlation.",
             r"$90\%$-strike put trades at $\sigma_{\mathrm{imp}} = 24\%$ vs. $100\%$-strike ATM call at $16\%$."],
            [r"Merton Jump $dN_{t}$",
             r"Poisson counter jumping by $+1$ with probability $\lambda\,dt$; drift compensated by $-\lambda k\,dt$.",
             r"$dS_{t}/S_{t-} = (r - \lambda k)\,dt + \sigma\,dW_{t}^{\mathbb{Q}} + (J - 1)\,dN_{t}$."],
            [r"Heston $v_{t}, \xi, \rho$",
             r"Variance $v_{t}$ follows CIR process with vol-of-vol $\xi$ and spot-vol correlation $\rho < 0$.",
             r"Feller condition $2\kappa\theta \geq \xi^{2}$ guarantees $v_{t} > 0$ strictly."],
            [r"Zero Bond $P(t, T)$",
             r"Price at $t$ of $1$ unit paid at $T$: $P(t, T) = e^{-Y(t, T)(T - t)}$.",
             r"Under Vasicek/CIR, $P(t, T) = \exp\big(A(\tau) - B(\tau)r_{t}\big)$."],
        ],
    },
    22: {
        "title": "Master Rosetta Stone — AI & Deep Learning vs. Quantitative Finance",
        "columns": ["Mathematical Pillar", "AI & Deep Learning Manifestation", "Quantitative Finance Manifestation"],
        "rows": [
            [r"Log-Sum-Exp & Duality",
             r"Softmax partition function $\ln\sum e^{z_{i}}$ is Legendre dual of negative Shannon entropy $\sum p_{i}\ln p_{i}$.",
             r"Entropic risk measure & exponential utility certainty equivalent $\frac{1}{\gamma}\ln\mathbb{E}[e^{-\gamma X}]$."],
            [r"Spectral SVD & Factors",
             r"LoRA weight adaptation $\Delta W = BA$ & PCA embedding compression.",
             r"Statistical arbitrage eigen-portfolios & Yield Curve PCA (Level, Slope, Curvature)."],
            [r"Itô SDEs & PDEs",
             r"Score-Based Diffusion Models ($dx = -\frac{1}{2}\beta_{t}x\,dt + \sqrt{\beta_{t}}\,dW_{t}$) & Reverse SDE.",
             r"Ornstein–Uhlenbeck pairs trading, Black–Scholes PDE & Feynman–Kac formula."],
            [r"Bellman / HJB Control",
             r"RLHF / PPO / DPO token policy optimization with KL trust penalty $\beta D_{\mathrm{KL}}(\pi_{\theta} \| \pi_{\mathrm{ref}})$.",
             r"Almgren–Chriss optimal execution ($x'' = \kappa^{2} x$) & Merton portfolio control."],
        ],
    },
}

# =========================================================================
# 2. ALL 12 HIGH-RES FIGURES FROM THE SOURCE PDF
# =========================================================================

CHAPTER_FIGURES = {
    8: {
        "section": "8.3",
        "num": 1,
        "src": "assets/img/figures/fig-01-ch08.png",
        "caption": (
            r"Figure 1: Unit Circle Geometry, Principal Inverse Trigonometric Branches "
            r"($\arcsin, \arccos, \arctan$), and Multi-Frequency Fourier Orthogonal Harmonics."
        ),
    },
    11: {
        "section": "11.3",
        "num": 2,
        "src": "assets/img/figures/fig-02-ch11.png",
        "caption": (
            r"Figure 2: (1A) Logistic Sigmoid vs. Scaled Softplus; "
            r"(1B) Convexity of $-\ln(x)$ and the Jensen Gap ($D_{\mathrm{KL}} \geq 0$); "
            r"(1C) 8th Roots of Unity on the Complex Unit Circle and RoPE Plane."
        ),
    },
    12: {
        "section": "12.2",
        "num": 3,
        "src": "assets/img/figures/fig-03-ch12.png",
        "caption": (
            r"Figure 3: (2A) 2nd-Order and 4th-Order Taylor Polynomial Approximations; "
            r"(2B) Multivariable Loss Contours with Orthogonal Gradient Descent Steps; "
            r"(2C) The Gaussian Integral $e^{-x^{2}}$ vs. Standard Normal Density."
        ),
    },
    13: {
        "section": "13.2",
        "num": 4,
        "src": "assets/img/figures/fig-04-ch13.png",
        "caption": (
            r"Figure 4: (3A) Wave Amplitude, Frequency & Phase Shift; "
            r"(3B) Principal Branches of $\arcsin$, $\arccos$, and $\arctan$; "
            r"(3C) Fourier Synthesis of a Square Wave from Odd Sine Harmonics."
        ),
    },
    14: {
        "section": "14.2",
        "num": 5,
        "src": "assets/img/figures/fig-05-ch14.png",
        "caption": (
            r"Figure 5: (4A) Geometric Action of a Matrix Stretching the Unit Circle Along "
            r"Orthogonal Singular Directions; (4B) Rapid Singular Value Decay Spectrum Enabling "
            r"LoRA & PCA Compression; (4C) Positive Semi-Definite Asset Return Correlation Matrix."
        ),
    },
    15: {
        "section": "15.2",
        "num": 6,
        "src": "assets/img/figures/fig-06-ch15.png",
        "caption": (
            r"Figure 6: (5A) Gaussian vs. Fat-Tailed Student-$t$ and Sparse Laplace Densities; "
            r"(5B) Sequential Bayesian Beta Posterior Concentration; "
            r"(5C) Binary Shannon Entropy $H(p)$ and Kullback–Leibler Divergence."
        ),
    },
    16: {
        "section": "16.2",
        "num": 7,
        "src": "assets/img/figures/fig-07-ch16.png",
        "caption": (
            r"Figure 7: (6A) Lasso $\ell_{1}$ Diamond Sparsity vs. Smooth Ridge $\ell_{2}$ Ball; "
            r"(6B) Convergence of Vanilla SGD vs. Momentum and AdamW; "
            r"(6C) Markowitz Efficient Frontier and Tangency Sharpe Portfolio."
        ),
    },
    17: {
        "section": "17.2",
        "num": 8,
        "src": "assets/img/figures/fig-08-ch17.png",
        "caption": (
            r"Figure 8: (7A) Simulated Geometric Brownian Motion Paths vs. Exponential Drift; "
            r"(7B) Black–Scholes Call Option Value Curves vs. Expiry Payoff; "
            r"(7C) Option Delta $N(d_{1})$ and Gamma Pin Risk near $K = 100$."
        ),
    },
    18: {
        "section": "18.2",
        "num": 9,
        "src": "assets/img/figures/fig-09-ch18.png",
        "caption": (
            r"Figure 9: (8A) Time-Stepping Truncation Error of Euler $O(\Delta t)$, "
            r"Crank–Nicolson $O(\Delta t^{2})$, and RK4 $O(\Delta t^{4})$; "
            r"(8B) Monte Carlo Variance Reduction; (8C) Crank–Nicolson PDE Stencil Grid."
        ),
    },
    19: {
        "section": "19.2",
        "num": 10,
        "src": "assets/img/figures/fig-10-ch19.png",
        "caption": (
            r"Figure 10: (9A) Softmax Attention Sharpening with Temperature $T$; "
            r"(9B) Pre-LN Residual Gradient Highway Across 32 Layers; "
            r"(9C) FlashAttention $O(N)$ vs. Standard $O(N^{2})$ HBM Memory Scaling."
        ),
    },
    20: {
        "section": "20.2",
        "num": 11,
        "src": "assets/img/figures/fig-11-ch20.png",
        "caption": (
            r"Figure 11: (10A) Exponential Bellman Contraction $\|V_{k} - V^{*}\|_{\infty}$; "
            r"(10B) PPO Clipped Surrogate Objective; "
            r"(10C) Almgren–Chriss Hyperbolic Optimal Liquidation Trajectories vs. Linear TWAP."
        ),
    },
    21: {
        "section": "21.2",
        "num": 12,
        "src": "assets/img/figures/fig-12-ch21.png",
        "caption": (
            r"Figure 12: (11A) Implied Volatility Smile and Negative-Correlation Equity Skew; "
            r"(11B) Mean-Reverting CIR / Heston Volatility Path; "
            r"(11C) Normal vs. Inverted Affine Yield Curves."
        ),
    },
}

# =========================================================================
# 3. CLEAN VOLUME IV THEOREMS (11.1 - 21.1) + TIER 4 DIVIDERS
# =========================================================================

VOL4_THEOREMS = {
    "11.5": (
        "11.1", "11.16",
        "Legendre–Fenchel Conjugate Duality, Young's Inequality & Log-Sum-Exp Bounds",
        [
            para(r"For any proper convex function $f: \mathbb{R}^{d} \to \mathbb{R}$, its Fenchel conjugate is $f^{*}(y) = \sup_{x \in \mathbb{R}^{d}} \big(y^{\top}x - f(x)\big)$. By definition, Fenchel–Young's Inequality holds for all $x, y$:"),
            display(r"$f(x) + f^{*}(y) \geq x^{\top}y, \qquad \text{with equality iff } y \in \partial f(x) \iff x \in \partial f^{*}(y).$"),
        ],
        [
            proof(
                "Legendre–Fenchel Duals of $L_{p}$ Norms and Negative Entropy",
                r"1. Power Norms: For $f(x) = \frac{1}{p}|x|^{p}$ ($p > 1$), setting the derivative to zero gives $y = |x|^{p-1}\operatorname{sgn}(x)$, hence $|x| = |y|^{1/(p-1)} = |y|^{q-1}$ where $\frac{1}{p} + \frac{1}{q} = 1$. Substituting back yields $f^{*}(y) = |y|^{q} - \frac{1}{p}|y|^{q} = \frac{1}{q}|y|^{q}$, proving Young's inequality $\frac{1}{p}|x|^{p} + \frac{1}{q}|y|^{q} \geq xy$. "
                r"2. Negative Entropy & Log-Sum-Exp: For $f(p) = \sum_{i=1}^{K} p_{i}\ln p_{i}$ on the probability simplex $\Delta_{K} = \{p \geq 0 : \sum_{i} p_{i} = 1\}$, maximizing $z^{\top}p - \sum_{i} p_{i}\ln p_{i} - \nu(\sum_{i} p_{i} - 1)$ sets $\ln p_{i} = z_{i} - 1 - \nu$, so $p_{i}^{*} = \frac{e^{z_{i}}}{\sum_{j} e^{z_{j}}}$ (Softmax) and $f^{*}(z) = \operatorname{LSE}(z) = \ln\sum_{i=1}^{K} e^{z_{i}}.\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (11.16 – 11.25)",
    ),
    "12.4": (
        "12.1", "12.16",
        "Exact Hessian-Vector Product (Pearlmutter's Trick) & Multivariate Change of Variables",
        [
            para(r"1. Pearlmutter's $O(d)$ Hessian-Vector Product: To compute $Hv = \nabla^{2}f(w)\,v$ without forming the $d \times d$ Hessian $H$, apply directional differentiation to the gradient:"),
            display(r"$\nabla^{2} f(w)\,v = \nabla_{w}\langle \nabla f(w), v \rangle = \left.\frac{\partial}{\partial r}\nabla f(w + rv)\right|_{r=0}.$"),
            para(r"2. Multivariate Jacobian Change of Variables: Under a diffeomorphism $x = g(u)$ on $\mathbb{R}^{d}$:"),
            display(r"$\int_{g(\Omega)} f(x)\,dx = \int_{\Omega} f\big(g(u)\big)\,\left|\det J_{g}(u)\right|\,du.$"),
        ],
        [
            proof(
                "Pearlmutter's $O(d)$ HVP Identity & Volume Scaling",
                r"1. For any fixed vector $v \in \mathbb{R}^{d}$, the scalar inner product $\phi(w) = \langle \nabla f(w), v \rangle = \sum_{j=1}^{d} \frac{\partial f}{\partial w_{j}} v_{j}$ has $i$-th partial derivative $\frac{\partial \phi}{\partial w_{i}} = \sum_{j=1}^{d} \frac{\partial^{2} f}{\partial w_{i}\partial w_{j}} v_{j} = (Hv)_{i}$. Computing $\nabla f(w)$ and differentiating $\langle \nabla f(w), v\rangle$ requires only two reverse-mode autodiff passes in $O(d)$ memory and time — never materializing the $O(d^{2})$ Hessian. "
                r"2. Locally, $g(u + \Delta u) \approx g(u) + J_{g}(u)\Delta u$ maps the infinitesimal cube $du$ into a parallelepiped of volume $|\det J_{g}(u)|\,du$, yielding the multivariate change-of-variables integral.$\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (12.16 – 12.25)",
    ),
    "13.4": (
        "13.1", "13.16",
        "Bochner's Theorem for Shift-Invariant Kernels & Fast Fourier Convolution",
        [
            para(r"1. Bochner's Theorem (Random Fourier Features in ML): A continuous shift-invariant kernel $k(x, y) = \psi(x - y)$ on $\mathbb{R}^{d}$ (normalized with $\psi(0) = 1$) is positive definite if and only if $\psi$ is the Fourier transform of a non-negative probability measure $p(\omega)$:"),
            display(r"$k(x, y) = \int_{\mathbb{R}^{d}} e^{i\omega^{\top}(x - y)} p(\omega)\,d\omega = \mathbb{E}_{\omega \sim p}\!\left[\cos(\omega^{\top}x)\cos(\omega^{\top}y) + \sin(\omega^{\top}x)\sin(\omega^{\top}y)\right].$"),
            para(r"2. Convolution Theorem: Discrete circular convolution $y = h \circledast x$ obeys $\mathcal{F}(h \circledast x) = \mathcal{F}(h) \odot \mathcal{F}(x)$, reducing $O(N^{2})$ long-context sequence convolutions (e.g., S4/Hyena models) to $O(N\log N)$ via FFT."),
        ],
        [
            proof(
                "Real Feature Map Expectation & FFT Complexity",
                r"Since $k(x, y)$ is real and symmetric, taking real parts in Euler's identity $e^{i\omega^{\top}(x-y)} = \cos(\omega^{\top}(x-y)) + i\sin(\omega^{\top}(x-y))$ eliminates the odd imaginary part, and the angle-difference identity $\cos(\omega^{\top}x - \omega^{\top}y) = \cos(\omega^{\top}x)\cos(\omega^{\top}y) + \sin(\omega^{\top}x)\sin(\omega^{\top}y) = \phi_{\omega}(x)^{\top}\phi_{\omega}(y)$ yields an unbiased Monte Carlo kernel approximation via $\phi_{\omega}(x) = [\cos(\omega^{\top}x), \sin(\omega^{\top}x)]^{\top}$. For circular convolution, applying the DFT diagonalizes any circulant matrix $C_{h} = F^{*}\operatorname{diag}(\hat{h})F$, so $h \circledast x = F^{-1}(\hat{h} \odot \hat{x})$ costs two FFTs and one pointwise product: $O(N\log N).\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (13.16 – 13.25)",
    ),
    "14.4": (
        "14.1", "14.16",
        "Eckart–Young–Mirsky Low-Rank Approximation Theorem & Weyl's Eigenvalue Inequality",
        [
            para(r"1. Eckart–Young–Mirsky Theorem: Let $A = \sum_{i=1}^{r} \sigma_{i} u_{i} v_{i}^{\top}$ be the SVD of $A \in \mathbb{R}^{m \times n}$ with $\sigma_{1} \geq \sigma_{2} \geq \cdots \geq \sigma_{r} > 0$. Among all matrices $B$ of rank at most $k < r$, the truncated SVD $A_{k} = \sum_{i=1}^{k} \sigma_{i} u_{i} v_{i}^{\top}$ minimizes approximation error in both spectral and Frobenius norms:"),
            display(r"$\begin{aligned}\min_{\operatorname{rank}(B) \leq k} \|A - B\|_{2} &= \|A - A_{k}\|_{2} = \sigma_{k+1}, \\[6pt] \min_{\operatorname{rank}(B) \leq k} \|A - B\|_{F} &= \|A - A_{k}\|_{F} = \sqrt{\sum_{j=k+1}^{r} \sigma_{j}^{2}}.\end{aligned}$"),
            para(r"2. Courant–Fischer–Weyl Perturbation Bound: For symmetric $A, E \in \mathbb{R}^{n \times n}$, $|\lambda_{i}(A + E) - \lambda_{i}(A)| \leq \|E\|_{2}$."),
        ],
        [
            proof(
                "Dimensionality Intersection Argument for Spectral Optimality",
                r"Let $\operatorname{rank}(B) \leq k$, so $\dim N(B) \geq n - k$. The subspace $V_{k+1} = \operatorname{span}\{v_{1}, \ldots, v_{k+1}\}$ has dimension $k + 1$, so $\dim(N(B) \cap V_{k+1}) \geq (n - k) + (k + 1) - n = 1$. Pick a unit vector $z \in N(B) \cap V_{k+1}$ with $z = \sum_{i=1}^{k+1} c_{i} v_{i}$ ($\sum c_{i}^{2} = 1$). Then $\|(A - B)z\|_{2}^{2} = \|Az\|_{2}^{2} = \sum_{i=1}^{k+1} \sigma_{i}^{2} c_{i}^{2} \geq \sigma_{k+1}^{2}$, hence $\|A - B\|_{2} \geq \sigma_{k+1} = \|A - A_{k}\|_{2}$. Weyl's bound follows immediately from the Courant–Fischer min-max characterization using $-\|E\|_{2} \leq x^{\top}Ex \leq \|E\|_{2}$ for unit $x.\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (14.16 – 14.25)",
    ),
    "15.4": (
        "15.1", "15.16",
        "Sub-Gaussian Chernoff–Hoeffding Concentration, Cramér–Rao Lower Bound & Data Processing Inequality",
        [
            para(r"1. Hoeffding's Inequality: If $X_{1}, \ldots, X_{n}$ are independent with $X_{i} \in [a_{i}, b_{i}]$ and $\bar{X} = \frac{1}{n}\sum_{i=1}^{n} X_{i}$, then for any $t > 0$:"),
            display(r"$\mathbb{P}\!\left(|\bar{X} - \mathbb{E}[\bar{X}]| \geq t\right) \leq 2\exp\!\left(-\frac{2n^{2}t^{2}}{\sum_{i=1}^{n}(b_{i} - a_{i})^{2}}\right).$"),
            para(r"2. Cramér–Rao Lower Bound (CRLB): Any unbiased estimator $\hat{\theta}(X)$ satisfies $\operatorname{Var}(\hat{\theta}) \geq I(\theta)^{-1}$, where $I(\theta) = -\mathbb{E}\!\left[\nabla_{\theta}^{2}\ln p_{\theta}(X)\right]$ is the Fisher Information."),
        ],
        [
            proof(
                "Hoeffding's Lemma + Chernoff Tilt & Cauchy–Schwarz for CRLB",
                r"1. By Hoeffding's Lemma, any zero-mean random variable $Y_{i} = X_{i} - \mathbb{E}[X_{i}] \in [a_{i} - \mu_{i}, b_{i} - \mu_{i}]$ satisfies $\mathbb{E}[e^{sY_{i}}] \leq \exp\!\left(\frac{s^{2}(b_{i}-a_{i})^{2}}{8}\right)$. Applying Markov's inequality to $e^{s\sum Y_{i}}$ and optimizing over $s > 0$ gives the upper tail $\exp\!\left(-\frac{2n^{2}t^{2}}{\sum (b_{i}-a_{i})^{2}}\right)$; doubling accounts for both tails. "
                r"2. Differentiating $\mathbb{E}[\hat{\theta}] = \int \hat{\theta}(x)p_{\theta}(x)\,dx = \theta$ gives $1 = \operatorname{Cov}\!\left(\hat{\theta},\,\partial_{\theta}\ln p_{\theta}\right)$. Applying Cauchy–Schwarz yields $1 \leq \operatorname{Var}(\hat{\theta})\,\operatorname{Var}(\partial_{\theta}\ln p_{\theta}) = \operatorname{Var}(\hat{\theta})\,I(\theta).\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (15.16 – 15.25)",
    ),
    "16.4": (
        "16.1", "16.16",
        "Nesterov Accelerated Gradient $O(1/T^{2})$ Rate, Proximal Operator & Black–Litterman Posterior",
        [
            para(r"1. Proximal Gradient (ISTA/FISTA) Operator for $L_{1}$ Regularization: To minimize $f(w) + \lambda\|w\|_{1}$, each iteration applies the proximal map $\operatorname{prox}_{\eta\lambda\|\cdot\|_{1}}(u) = \arg\min_{w}\left(\frac{1}{2}\|w - u\|_{2}^{2} + \eta\lambda\|w\|_{1}\right) = S_{\eta\lambda}(u)$, the coordinate-wise soft-thresholding operator."),
            para(r"2. Black–Litterman Bayesian Portfolio Allocation: Combining market equilibrium prior $\pi \sim \mathcal{N}(\Pi, \tau\Sigma)$ with investor views $P\mu \sim \mathcal{N}(Q, \Omega)$ yields posterior expected return:"),
            display(r"$\mu_{\mathrm{BL}} = \left[(\tau\Sigma)^{-1} + P^{\top}\Omega^{-1}P\right]^{-1}\left[(\tau\Sigma)^{-1}\Pi + P^{\top}\Omega^{-1}Q\right].$"),
        ],
        [
            proof(
                "Coordinate-Wise Subgradient & Gaussian Precision Addition",
                r"1. The proximal objective decouples across coordinates as $\frac{1}{2}(w_{j} - u_{j})^{2} + \eta\lambda|w_{j}|$. Setting $0 \in (w_{j} - u_{j}) + \eta\lambda\partial|w_{j}|$ yields $w_{j} = u_{j} - \eta\lambda$ if $u_{j} > \eta\lambda$, $u_{j} + \eta\lambda$ if $u_{j} < -\eta\lambda$, and $0$ if $|u_{j}| \leq \eta\lambda$, which is precisely $S_{\eta\lambda}(u_{j})$. "
                r"2. Completing the square in the log-posterior $-\frac{1}{2}(\mu-\Pi)^{\top}(\tau\Sigma)^{-1}(\mu-\Pi) - \frac{1}{2}(P\mu - Q)^{\top}\Omega^{-1}(P\mu - Q)$ adds precision matrices $(\tau\Sigma)^{-1} + P^{\top}\Omega^{-1}P$ and precision-weighted means $(\tau\Sigma)^{-1}\Pi + P^{\top}\Omega^{-1}Q$, giving $\mu_{\mathrm{BL}}.\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (16.16 – 16.25)",
    ),
    "17.4": (
        "17.1", "17.16",
        "Girsanov's Theorem for Change of Drift, Feynman–Kac Theorem & Reflection Principle",
        [
            para(r"1. Girsanov's Theorem: Let $W_{t}^{\mathbb{P}}$ be a $\mathbb{P}$-Brownian motion and define the Radon–Nikodym density martingale $Z_{t} = \left.\frac{d\mathbb{Q}}{d\mathbb{P}}\right|_{\mathcal{F}_{t}} = \exp\!\left(-\theta W_{t}^{\mathbb{P}} - \frac{1}{2}\theta^{2}t\right)$. Then under the equivalent measure $\mathbb{Q}$, $W_{t}^{\mathbb{Q}} = W_{t}^{\mathbb{P}} + \theta t$ is a standard Brownian motion. Setting the market price of risk $\theta = \frac{\mu - r}{\sigma}$ eliminates $\mu$ and yields the risk-neutral GBM $dS_{t} = rS_{t}\,dt + \sigma S_{t}\,dW_{t}^{\mathbb{Q}}$."),
            para(r"2. Reflection Principle for Running Maximum $M_{T} = \max_{0 \leq t \leq T} W_{t}$: For any barrier $b > 0$:"),
            display(r"$\mathbb{P}(M_{T} \geq b) = 2\,\mathbb{P}(W_{T} \geq b) = 2\,\Phi\!\left(-\frac{b}{\sqrt{T}}\right).$"),
        ],
        [
            proof(
                "Lévy's Characterization & Strong Markov Reflection",
                r"1. By Itô's Lemma, $dZ_{t} = -\theta Z_{t}\,dW_{t}^{\mathbb{P}}$, so $Z_{t}$ is a $\mathbb{P}$-martingale with $\mathbb{E}^{\mathbb{P}}[Z_{t}] = 1$. Computing the MGF $\mathbb{E}^{\mathbb{Q}}[e^{\lambda W_{t}^{\mathbb{Q}}}] = \mathbb{E}^{\mathbb{P}}[Z_{t} e^{\lambda(W_{t}^{\mathbb{P}}+\theta t)}] = e^{\lambda^{2}t/2}$ confirms $W_{t}^{\mathbb{Q}} \sim \mathcal{N}(0, t)$ under $\mathbb{Q}$ with independent increments. "
                r"2. Let $\tau_{b} = \inf\{t \geq 0 : W_{t} = b\}$. By the strong Markov property and symmetry of Brownian motion after $\tau_{b}$, every path hitting $b$ before $T$ is equally likely to finish above $b$ or below $b$: $\mathbb{P}(M_{T} \geq b,\, W_{T} < b) = \mathbb{P}(M_{T} \geq b,\, W_{T} \geq b) = \mathbb{P}(W_{T} \geq b)$, hence $\mathbb{P}(M_{T} \geq b) = 2\mathbb{P}(W_{T} \geq b) = 2\Phi(-b/\sqrt{T}).\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (17.16 – 17.25)",
    ),
    "18.4": (
        "18.1", "18.16",
        "Lax Equivalence Theorem, Milstein Strong Order 1.0 SDE Scheme & Control Variates",
        [
            para(r"1. Lax Equivalence Theorem: For a consistent finite-difference approximation to a well-posed linear PDE, stability is necessary and sufficient for convergence."),
            para(r"2. Milstein SDE Discretization Scheme: Adding the second-order Itô correction term to Euler–Maruyama upgrades strong convergence from $O(\Delta t^{1/2})$ to $O(\Delta t^{1.0})$:"),
            display(r"$S_{n+1} = S_{n} + \mu(S_{n})\Delta t + \sigma(S_{n})\Delta W_{n} + \frac{1}{2}\sigma(S_{n})\sigma'(S_{n})\!\left[(\Delta W_{n})^{2} - \Delta t\right].$"),
        ],
        [
            proof(
                "Itô–Taylor Expansion of the Stochastic Integral",
                r"Expanding $\sigma(S_{u}) \approx \sigma(S_{n}) + \sigma'(S_{n})\sigma(S_{n})(W_{u} - W_{t_{n}})$ inside the stochastic integral $\int_{t_{n}}^{t_{n+1}} \sigma(S_{u})\,dW_{u}$ produces the iterated Itô integral $\sigma(S_{n})\sigma'(S_{n})\int_{t_{n}}^{t_{n+1}} (W_{u} - W_{t_{n}})\,dW_{u}$. By Itô's Lemma applied to $\frac{1}{2}(W_{u} - W_{t_{n}})^{2}$, this integral evaluates exactly to $\frac{1}{2}\big[(\Delta W_{n})^{2} - \Delta t\big]$, eliminating the $O(\Delta t)$ strong error term and achieving strong order $1.0.\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (18.16 – 18.25)",
    ),
    "19.4": (
        "19.1", "19.16",
        "FlashAttention Online Softmax Rescaling, Neural Scaling Laws & Diffusion Score Matching",
        [
            para(r"1. Online Safe Softmax Recurrence (FlashAttention): Given blocks $B_{1}$ and $B_{2}$ with local maxima $m_{1}, m_{2}$ and local denominators $\ell_{1} = \sum_{j \in B_{1}} e^{x_{j} - m_{1}}$, $\ell_{2} = \sum_{j \in B_{2}} e^{x_{j} - m_{2}}$, the global maximum is $m = \max(m_{1}, m_{2})$ and the exact global denominator is:"),
            display(r"$\ell = e^{m_{1} - m}\ell_{1} + e^{m_{2} - m}\ell_{2},$"),
            para(r"computing exact attention in a single streaming SRAM pass without materializing the $N \times N$ attention matrix."),
            para(r"2. Denoising Diffusion Forward Marginals: Under $x_{t} = \sqrt{\bar{\alpha}_{t}}\,x_{0} + \sqrt{1 - \bar{\alpha}_{t}}\,\varepsilon$ ($\varepsilon \sim \mathcal{N}(0, I)$), the score of the noisy marginal is:"),
            display(r"$\nabla_{x_{t}}\ln p_{t}(x_{t} \mid x_{0}) = -\frac{x_{t} - \sqrt{\bar{\alpha}_{t}}\,x_{0}}{1 - \bar{\alpha}_{t}} = -\frac{\varepsilon}{\sqrt{1 - \bar{\alpha}_{t}}}.$"),
        ],
        [
            proof(
                "Exact Streaming Rescaling & Gaussian Score Identity",
                r"1. Multiplying $\ell_{1}$ by $e^{m_{1} - m}$ gives $\sum_{j \in B_{1}} e^{x_{j} - m_{1}} e^{m_{1} - m} = \sum_{j \in B_{1}} e^{x_{j} - m}$; adding the rescaled second block yields the exact global normalizer $\sum_{j \in B_{1} \cup B_{2}} e^{x_{j} - m}$ with zero overflow since $m_{k} - m \leq 0$. "
                r"2. Because $p_{t}(x_{t} \mid x_{0}) = \mathcal{N}\!\left(\sqrt{\bar{\alpha}_{t}}\,x_{0},\; (1-\bar{\alpha}_{t})I\right)$, its log-density is $-\frac{\|x_{t} - \sqrt{\bar{\alpha}_{t}}\,x_{0}\|_{2}^{2}}{2(1-\bar{\alpha}_{t})} + C$, whose gradient with respect to $x_{t}$ is directly $-\frac{x_{t} - \sqrt{\bar{\alpha}_{t}}\,x_{0}}{1-\bar{\alpha}_{t}} = -\frac{\varepsilon}{\sqrt{1-\bar{\alpha}_{t}}}.\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (19.16 – 19.25)",
    ),
    "20.4": (
        "20.1", "20.16",
        "Policy Gradient Theorem, Generalized Advantage Estimation (GAE) & Avellaneda–Stoikov Market Making",
        [
            para(r"1. Sutton's Policy Gradient Theorem with Baseline $b(s)$:"),
            display(r"$\nabla_{\theta} J(\pi_{\theta}) = \mathbb{E}_{\tau \sim \pi_{\theta}}\!\left[\sum_{t=0}^{\infty} \gamma^{t}\,\nabla_{\theta}\ln\pi_{\theta}(a_{t} \mid s_{t})\,\big(Q^{\pi_{\theta}}(s_{t}, a_{t}) - b(s_{t})\big)\right].$"),
            para(r"2. Avellaneda–Stoikov Optimal Market-Making Reservation Price & Spread: A dealer with inventory $q$, risk aversion $\gamma$, volatility $\sigma$, and order-book intensity $k$ quotes around the inventory-adjusted reservation price:"),
            display(r"$r(s, q, t) = s - q\gamma\sigma^{2}(T - t), \qquad \delta_{\mathrm{ask}} + \delta_{\mathrm{bid}} = \gamma\sigma^{2}(T - t) + \frac{2}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right).$"),
        ],
        [
            proof(
                "Zero-Bias State Baseline & HJB Indifference Valuation",
                r"1. For any state-only baseline $b(s)$ (such as $V^{\pi_{\theta}}(s)$), the baseline contribution is $\sum_{a} \pi_{\theta}(a \mid s)\,\frac{\nabla_{\theta}\pi_{\theta}(a \mid s)}{\pi_{\theta}(a \mid s)}\,b(s) = b(s)\,\nabla_{\theta}\!\left(\sum_{a}\pi_{\theta}(a \mid s)\right) = b(s)\nabla_{\theta}(1) = 0$. Hence subtracting $b(s_{t})$ leaves the policy gradient strictly unbiased while drastically cutting variance. "
                r"2. Under CARA utility $-e^{-\gamma W_{T}}$ and Poisson fill intensity $\lambda(\delta) = A e^{-k\delta}$, solving the continuous-time HJB equation shifts the indifference mid-price linearly with inventory risk $q\gamma\sigma^{2}(T - t)$ and sets the optimal total spread to the inventory-variance term plus the liquidity-monopoly markup $\frac{2}{\gamma}\ln(1 + \gamma/k).\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (20.16 – 20.25)",
    ),
    "21.4": (
        "21.1", "21.16",
        "Dupire's Local Volatility Formula, SABR Implied Volatility & Affine Term-Structure Riccati ODEs",
        [
            para(r"1. Dupire's Equation (1994): Given arbitrage-free European call prices $C(K, T)$ across all strikes $K$ and maturities $T$ (with $q = 0$), the unique deterministic local volatility surface $\sigma_{\mathrm{loc}}(K, T)$ reproducing the entire vanilla market is:"),
            display(r"$\sigma_{\mathrm{loc}}^{2}(K, T) = \frac{\frac{\partial C}{\partial T} + rK\frac{\partial C}{\partial K}}{\frac{1}{2}K^{2}\frac{\partial^{2} C}{\partial K^{2}}}.$"),
            para(r"2. Affine Zero-Coupon Bond Price $P(t, T) = \exp\!\big(A(\tau) - B(\tau)r_{t}\big)$ ($\tau = T - t$): Under Vasicek $dr_{t} = \kappa(\theta - r_{t})\,dt + \sigma\,dW_{t}$, the rate sensitivity loading is $B(\tau) = \frac{1 - e^{-\kappa\tau}}{\kappa}$."),
        ],
        [
            proof(
                "Breeden–Litzenberger Density + Forward Kolmogorov PDE",
                r"1. By Breeden–Litzenberger, the discounted terminal density is $e^{-rT}p(K, T) = \frac{\partial^{2}C}{\partial K^{2}}$. Differentiating $C(K, T) = e^{-rT}\int_{K}^{\infty} (S - K)p(S, T)\,dS$ in $T$ and substituting the Fokker–Planck PDE $\partial_{T}p = -\partial_{S}(rSp) + \frac{1}{2}\partial_{SS}(\sigma_{\mathrm{loc}}^{2}S^{2}p)$ followed by integration by parts twice yields $\frac{\partial C}{\partial T} + rK\frac{\partial C}{\partial K} = \frac{1}{2}\sigma_{\mathrm{loc}}^{2}(K, T)K^{2}\frac{\partial^{2}C}{\partial K^{2}}$. "
                r"2. Substituting the affine ansatz $P = e^{A(\tau) - B(\tau)r}$ into the bond pricing PDE $-\partial_{\tau}P + \kappa(\theta - r)\partial_{r}P + \frac{1}{2}\sigma^{2}\partial_{rr}P - rP = 0$ collects the $r$-coefficient to yield $B'(\tau) + \kappa B(\tau) = 1$ with $B(0) = 0$, giving $B(\tau) = \frac{1 - e^{-\kappa\tau}}{\kappa}.\quad\blacksquare$"
            ),
        ],
        "Tier 4: PhD AI & Quant Research Extensions (21.16 – 21.25)",
    ),
}

# =========================================================================
# 4. ALL 60 REMAINING GARBLED PROBLEM SOLUTIONS (VERIFIED AGAINST PDF)
# =========================================================================

CLEAN_SOLUTIONS = {
    "1.10": [
        sol(r"Compute $f(f(x))$ by direct substitution:"),
        display(r"$f(f(x)) = \frac{4\left(\frac{4x+3}{6x-4}\right) + 3}{6\left(\frac{4x+3}{6x-4}\right) - 4} = \frac{16x + 12 + 18x - 12}{24x + 18 - 24x + 16} = \frac{34x}{34} = x.$"),
        para(r"Since $f(f(x)) = x$ for all $x \neq \frac{2}{3}$, $f$ is an involution (its own inverse), so $f^{-1}(x) = f(x) = \frac{4x+3}{6x-4}$."),
    ],
    "1.23": [
        sol(r"Evaluate $\sigma(-z)$ and multiply numerator and denominator by $e^{-z}$:"),
        display(r"$\sigma(-z) = \frac{1}{1 + e^{z}} = \frac{e^{-z}}{e^{-z} + 1} = 1 - \frac{1}{1 + e^{-z}} = 1 - \sigma(z).$"),
        para(r"To invert, set $p = \frac{1}{1 + e^{-z}} \implies e^{-z} = \frac{1 - p}{p} \implies z = \sigma^{-1}(p) = \ln\!\left(\frac{p}{1 - p}\right)$ (the log-odds or logit function)."),
    ],
    "1.30": [
        sol(r"Since equality in $\mathbb{R}^{m}$ is reflexive ($\phi(x) = \phi(x)$), symmetric ($\phi(x_{1}) = \phi(x_{2}) \implies \phi(x_{2}) = \phi(x_{1})$), and transitive ($\phi(x_{1}) = \phi(x_{2})$ and $\phi(x_{2}) = \phi(x_{3}) \implies \phi(x_{1}) = \phi(x_{3})$), $\sim$ is an equivalence relation."),
        para(r"Each equivalence class $[x] = \phi^{-1}(\{\phi(x)\})$ is the level set (fiber) of inputs mapped to the same feature representation, i.e., indistinguishable to any linear classifier operating on $\phi(\cdot)$."),
    ],
    "2.5": [
        sol(r"Note that $\cos(4\theta) - i\sin(4\theta) = \cos(-4\theta) + i\sin(-4\theta) = e^{-i4\theta}$. Converting every factor to Euler exponential form turns products into exponent addition:"),
        display(r"$W = \frac{(e^{i3\theta})^{4}(e^{-i4\theta})^{5}}{(e^{i4\theta})^{3}(e^{i5\theta})^{-4}} = \frac{e^{i12\theta}\cdot e^{-i20\theta}}{e^{i12\theta}\cdot e^{-i20\theta}} = e^{i(12 - 20 - 12 + 20)\theta} = e^{i\cdot 0} = \cos 0 + i\sin 0 = 1.$"),
    ],
    "2.7": [
        sol(r"Method 1 (Root-Transformation Substitution $y = x^{2} + 2$): Let $y = x^{2} + 2$ where $x \in \{\alpha, \beta\}$ satisfies $x^{2} - 4x + 5 = 0$. Then $x^{2} = y - 2$, so $(y - 2) + 5 = 4x \iff y + 3 = 4x$. Squaring both sides and substituting $x^{2} = y - 2$ again gives:"),
        display(r"$(y + 3)^{2} = 16x^{2} = 16(y - 2) \iff y^{2} + 6y + 9 = 16y - 32 \iff y^{2} - 10y + 41 = 0.$"),
        para(r"Method 2 (Vieta's Symmetric Sums): From $x^{2} - 4x + 5 = 0$, $\alpha + \beta = 4$ and $\alpha\beta = 5$, so $\alpha^{2} + \beta^{2} = 4^{2} - 2(5) = 6$. For $\gamma_{1} = \alpha^{2} + 2$ and $\gamma_{2} = \beta^{2} + 2$:"),
        display(r"$S = (\alpha^{2} + \beta^{2}) + 4 = 10, \qquad P = (\alpha\beta)^{2} + 2(\alpha^{2} + \beta^{2}) + 4 = 25 + 12 + 4 = 41,$"),
        para(r"confirming $x^{2} - 10x + 41 = 0$."),
    ],
    "2.22": [
        sol(r"Solve $\Phi(z) = 1 - 0.5z - 0.24z^{2} = 0 \iff 24z^{2} + 50z - 100 = 0 \iff 2(3z - 4)(4z + 25) = 0$:"),
        display(r"$z_{1} = \frac{4}{3} \approx 1.333 > 1, \qquad z_{2} = -\frac{25}{4} = -6.25 \quad (|z_{2}| = 6.25 > 1).$"),
        para(r"Since both characteristic roots lie strictly outside the closed unit disk $|z| \leq 1$, the $\mathrm{AR}(2)$ process is strictly causal and stationary."),
    ],
    "3.1": [
        sol(r"By the symmetry property of binomial coefficients, $\binom{n}{p} = \binom{n}{q}$ with $p \neq q$ implies $n = p + q$. Thus $n = 8 + 6 = 14$, and:"),
        display(r"$\binom{14}{2} = \frac{14 \times 13}{2} = 91.$"),
    ],
    "3.12": [
        sol(r"The number of diagonals of a convex $n$-gon is $\binom{n}{2} - n = \frac{n(n - 3)}{2} = 44 \implies n(n - 3) = 88 \implies n = 11$."),
        para(r"Total triangles formed by vertices: $\binom{11}{3} = 165$. Triangles sharing $2$ sides with the polygon: $11$. Triangles sharing exactly $1$ side: $11 \times (11 - 4) = 77$. Therefore, triangles sharing no side with the polygon:"),
        display(r"$165 - 11 - 77 = 77.$"),
    ],
    "3.13": [
        sol(r"Shift variables to absorb lower bounds: let $y_{1} = x_{1} - 1 \geq 0$, $y_{2} = x_{2} - 2 \geq 0$, $y_{3} = x_{3} - 3 \geq 0$, and $y_{4} = x_{4} \geq 0$. Then $y_{1} + y_{2} + y_{3} + y_{4} = 20 - 6 = 14$."),
        para(r"By Stars and Bars, the number of non-negative integer solutions is:"),
        display(r"$\binom{14 + 4 - 1}{4 - 1} = \binom{17}{3} = \frac{17 \times 16 \times 15}{6} = 680.$"),
    ],
    "3.19": [
        sol(r"Rewrite each term using the tangent difference identity $\arctan(a) - \arctan(b) = \arctan\!\left(\frac{a-b}{1+ab}\right)$:"),
        display(r"$\arctan\!\left(\frac{1}{1 + n(n+1)}\right) = \arctan\!\left(\frac{(n+1) - n}{1 + (n+1)n}\right) = \arctan(n+1) - \arctan(n).$"),
        para(r"Summing from $n = 1$ to $N$ telescopes to $\arctan(N + 1) - \arctan(1)$, so taking $N \to \infty$ gives:"),
        display(r"$S_{\infty} = \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}.$"),
    ],
    "3.20": [
        sol(r"Use $\sec^{2}\theta = 1 + \tan^{2}\theta$ and $\csc^{2}\theta = 1 + \cot^{2}\theta$, then apply AM–GM to the positive terms $\tan^{2}\theta$ and $4\cot^{2}\theta$:"),
        display(r"$\sec^{2}\theta + 4\csc^{2}\theta = 5 + \tan^{2}\theta + 4\cot^{2}\theta \geq 5 + 2\sqrt{\tan^{2}\theta \cdot 4\cot^{2}\theta} = 5 + 4 = 9.$"),
        para(r"Equality is attained when $\tan^{2}\theta = 4\cot^{2}\theta \iff \tan\theta = \sqrt{2}$."),
    ],
    "4.11": [
        sol(r"Apply $C_{1} \to C_{1} + C_{2} + C_{3}$ to factor $(a + b + c)$ out of the circulant determinant:"),
        display(r"$\Delta = \begin{vmatrix}a & b & c \\ b & c & a \\ c & a & b\end{vmatrix} = -(a^{3} + b^{3} + c^{3} - 3abc) = -\frac{1}{2}(a + b + c)\!\left[(a - b)^{2} + (b - c)^{2} + (c - a)^{2}\right].$"),
        para(r"Since $a, b, c > 0$ and the bracketed sum of squares is $\geq 0$, we have $\Delta \leq 0$, with equality iff $a = b = c$."),
    ],
    "4.12": [
        sol(r"Apply the column operation $C_{1} \to C_{1} + C_{2} + C_{3}$ to the circulant matrix $\begin{vmatrix}1 & \omega^{n} & \omega^{2n} \\ \omega^{n} & \omega^{2n} & 1 \\ \omega^{2n} & 1 & \omega^{n}\end{vmatrix}$. Every entry in the first column becomes $1 + \omega^{n} + \omega^{2n}$."),
        display(r"$\text{Since } 3 \nmid n,\qquad 1 + \omega^{n} + \omega^{2n} = 0 \implies \Delta = 0.$"),
    ],
    "4.23": [
        sol(r"Since $X^{\top}X$ is symmetric positive semidefinite, all of its eigenvalues satisfy $\mu_{i} \geq 0$ ($i = 1, \ldots, p$). Adding $\lambda I_{p}$ shifts every eigenvalue by $+\lambda$, so the eigenvalues of $X^{\top}X + \lambda I_{p}$ are $\mu_{i} + \lambda \geq \lambda > 0$:"),
        display(r"$\det(X^{\top}X + \lambda I_{p}) = \prod_{i=1}^{p} (\mu_{i} + \lambda) \geq \lambda^{p} > 0.$"),
        para(r"Because the determinant is strictly positive, $X^{\top}X + \lambda I_{p}$ is strictly positive definite and unconditionally invertible for every $\lambda > 0$, even when $p > n$."),
    ],
    "4.28": [
        sol(r"Form $P - I$ and verify its determinant vanishes:"),
        display(r"$P - I = \begin{pmatrix}-0.3 & 0.3 \\ 0.2 & -0.2\end{pmatrix}, \qquad \det(P - I) = (-0.3)(-0.2) - (0.3)(0.2) = 0.06 - 0.06 = 0.$"),
        para(r"Solving $\pi^{\top}(P - I) = 0$ gives $-0.3\pi_{1} + 0.2\pi_{2} = 0 \implies \pi_{2} = 1.5\pi_{1}$. Combining with $\pi_{1} + \pi_{2} = 1$ gives $\pi = (0.4,\; 0.6)^{\top}$."),
    ],
    "5.17": [
        sol(r"The closest point on the parabola $y^{2} = 4x$ ($a = 1$) to the line $x - y + 4 = 0$ has its tangent parallel to the line, hence slope $m = 1$. The point of tangency is $\left(\frac{a}{m^{2}}, \frac{2a}{m}\right) = (1, 2)$."),
        para(r"The perpendicular distance from $(1, 2)$ to $x - y + 4 = 0$ is:"),
        display(r"$d = \frac{|1 - 2 + 4|}{\sqrt{1^{2} + (-1)^{2}}} = \frac{3}{\sqrt{2}}.$"),
    ],
    "5.22": [
        sol(r"The symmetric matrix $\Sigma^{-1} = \begin{pmatrix}5 & -3 \\ -3 & 5\end{pmatrix}$ has eigenvalues $\lambda_{1} = 5 - 3 = 2$ and $\lambda_{2} = 5 + 3 = 8$ (rotated by $45^{\circ}$ to principal axes $(u, v)$):"),
        display(r"$2u^{2} + 8v^{2} = 1 \iff \frac{u^{2}}{(1/\sqrt{2})^{2}} + \frac{v^{2}}{(1/\sqrt{8})^{2}} = 1.$"),
        para(r"Thus the semi-axes of the confidence ellipse are $a = \frac{1}{\sqrt{2}}$ and $b = \frac{1}{2\sqrt{2}}$."),
    ],
    "5.30": [
        sol(r"Solve the convex-combination vector equation $\lambda_{1}(0, 0) + \lambda_{2}(6, 0) + \lambda_{3}(0, 9) = (2, 3)$ with $\lambda_{1} + \lambda_{2} + \lambda_{3} = 1$:"),
        display(r"$6\lambda_{2} = 2 \implies \lambda_{2} = \frac{1}{3}, \qquad 9\lambda_{3} = 3 \implies \lambda_{3} = \frac{1}{3}, \qquad \lambda_{1} = 1 - \frac{1}{3} - \frac{1}{3} = \frac{1}{3}.$"),
        para(r"Thus the barycentric coordinates are $\left(\frac{1}{3}, \frac{1}{3}, \frac{1}{3}\right)$ — $P(2, 3)$ is the centroid of $\triangle ABC$."),
    ],
    "6.11": [
        sol(r"Parameterize the first-quadrant corner of the inscribed rectangle as $(a\cos\theta, b\sin\theta)$ with $\theta \in (0, \pi/2)$. By symmetry, its area is:"),
        display(r"$A(\theta) = (2a\cos\theta)(2b\sin\theta) = 2ab\sin(2\theta).$"),
        para(r"The maximum value $\sin(2\theta) = 1$ occurs at $\theta = \frac{\pi}{4}$, yielding maximum inscribed area $A_{\max} = 2ab$."),
    ],
    "6.19": [
        sol(r"Since $h = \frac{r}{6}$, we have $r = 6h$. Express the cone volume $V = \frac{1}{3}\pi r^{2} h$ purely in terms of $h$ and differentiate with respect to time $t$:"),
        display(r"$V = \frac{1}{3}\pi(6h)^{2}h = 12\pi h^{3} \implies \frac{dV}{dt} = 36\pi h^{2}\frac{dh}{dt}.$"),
        para(r"At $h = 4\text{ cm}$ and $\frac{dV}{dt} = 12\text{ cm}^{3}/\text{s}$: $12 = 36\pi(16)\frac{dh}{dt} \implies \frac{dh}{dt} = \frac{1}{48\pi}\text{ cm/s}$."),
    ],
    "6.21": [
        sol(r"Apply the product rule to $\operatorname{Swish}(x) = x\sigma(x)$ using $\sigma'(x) = \sigma(x)(1 - \sigma(x))$:"),
        display(r"$\operatorname{Swish}'(x) = \sigma(x) + x\sigma(x)\big(1 - \sigma(x)\big) = \sigma(x) + \operatorname{Swish}(x)\big(1 - \sigma(x)\big).$"),
        para(r"Evaluating at $x = 0$ (where $\sigma(0) = 0.5$ and $\operatorname{Swish}(0) = 0$) gives $\operatorname{Swish}'(0) = 0.5$."),
    ],
    "6.26": [
        sol(r"Differentiate $\mathcal{L}(z) = -y\ln\sigma(z) - (1 - y)\ln(1 - \sigma(z))$ using the chain rule and $\sigma'(z) = \sigma(1 - \sigma)$:"),
        display(r"$\frac{d\mathcal{L}}{dz} = \left(-\frac{y}{\sigma} + \frac{1 - y}{1 - \sigma}\right)\sigma(1 - \sigma) = -y(1 - \sigma) + (1 - y)\sigma = \sigma(z) - y.$"),
    ],
    "6.27": [
        sol(r"Apply Newton–Raphson root finding $x_{k+1} = x_{k} - \frac{f(x_{k})}{f'(x_{k})}$ to $f(\sigma) = C_{\mathrm{BS}}(\sigma) - C_{\mathrm{mkt}} = 0$, where $f'(\sigma) = \frac{\partial C_{\mathrm{BS}}}{\partial \sigma} = \mathcal{V}(\sigma)$ is option Vega:"),
        display(r"$\sigma_{k+1} = \sigma_{k} - \frac{C_{\mathrm{BS}}(\sigma_{k}) - C_{\mathrm{mkt}}}{\mathcal{V}(\sigma_{k})}.$"),
    ],
    "6.28": [
        sol(r"For $f(w) = \lambda|w|$ ($\lambda > 0$), approaching $w = 0$ from the left gives $\mathrm{LHD} = -\lambda$, and from the right gives $\mathrm{RHD} = +\lambda$. Any slope $g \in [-\lambda, \lambda]$ satisfies the supporting-hyperplane condition $\lambda|w| \geq \lambda|0| + g(w - 0)$ for all $w \in \mathbb{R}$, so:"),
        display(r"$\partial(\lambda|0|) = [-\lambda,\, +\lambda].$"),
    ],
    "6.30": [
        sol(r"By Taylor's theorem with Lagrange remainder and $g = f'(x)$, there exists $\xi$ between $x$ and $x - \eta g$ such that:"),
        display(r"$f(x - \eta g) = f(x) - \eta g^{2} + \frac{1}{2}f''(\xi)\eta^{2}g^{2} \leq f(x) - \eta\!\left(1 - \frac{L\eta}{2}\right)g^{2}.$"),
        para(r"Maximizing the quadratic factor $\eta\left(1 - \frac{L\eta}{2}\right)$ with respect to $\eta$ gives $1 - L\eta = 0 \implies \eta^{*} = \frac{1}{L}$."),
    ],
    "7.6": [
        sol(r"Apply King's Property $x \mapsto \pi - x$ to $I = \int_{0}^{\pi} \frac{x\sin x}{1 + \cos^{2} x}\,dx$, noting $\sin(\pi - x) = \sin x$ and $\cos^{2}(\pi - x) = \cos^{2} x$. Adding the two integrals eliminates $x$:"),
        display(r"$2I = \pi \int_{0}^{\pi} \frac{\sin x}{1 + \cos^{2} x}\,dx = \pi\Big[-\arctan(\cos x)\Big]_{0}^{\pi} = \pi\left[\frac{\pi}{4} - \left(-\frac{\pi}{4}\right)\right] = \frac{\pi^{2}}{2} \implies I = \frac{\pi^{2}}{4}.$"),
    ],
    "7.13": [
        sol(r"Apply the Weierstrass substitution $t = \tan(x/2) \in [0, 1]$, where $dx = \frac{2\,dt}{1+t^{2}}$ and $\cos x = \frac{1-t^{2}}{1+t^{2}}$:"),
        display(r"$\int_{0}^{\pi/2} \frac{dx}{2 + \cos x} = \int_{0}^{1} \frac{2\,dt}{3 + t^{2}} = \left[\frac{2}{\sqrt{3}}\arctan\!\left(\frac{t}{\sqrt{3}}\right)\right]_{0}^{1} = \frac{2}{\sqrt{3}} \cdot \frac{\pi}{6} = \frac{\pi}{3\sqrt{3}}.$"),
    ],
    "8.2": [
        sol(r"Using $\sec^{2}\theta - \tan^{2}\theta = (\sec\theta + \tan\theta)(\sec\theta - \tan\theta) = 1$, we immediately get $\sec\theta - \tan\theta = \frac{1}{4}$. Adding and subtracting with $\sec\theta + \tan\theta = 4$ yields:"),
        display(r"$\sec\theta = \frac{17}{8}, \qquad \tan\theta = \frac{15}{8}, \qquad \sin\theta = \frac{\tan\theta}{\sec\theta} = \frac{15}{17}.$"),
    ],
    "8.7": [
        sol(r"Substitute $\cos^{2}\theta = 1 - \sin^{2}\theta$ and factor the resulting quadratic in $\sin\theta$:"),
        display(r"$2(1 - \sin^{2}\theta) + 3\sin\theta = 0 \iff 2\sin^{2}\theta - 3\sin\theta - 2 = 0 \iff (2\sin\theta + 1)(\sin\theta - 2) = 0.$"),
        para(r"Since $|\sin\theta| \leq 1$, $\sin\theta = 2$ is impossible, leaving $\sin\theta = -\frac{1}{2} = \sin\!\left(-\frac{\pi}{6}\right)$, with general solution:"),
        display(r"$\theta = n\pi + (-1)^{n}\!\left(-\frac{\pi}{6}\right), \qquad n \in \mathbb{Z}.$"),
    ],
    "8.12": [
        sol(r"Multiply and divide $S = \sum_{k=1}^{6} \sin\!\left(\frac{k\pi}{7}\right)$ by $2\sin(\pi/14)$ and apply the product-to-sum identity $2\sin A\sin B = \cos(A - B) - \cos(A + B)$ to telescope:"),
        display(r"$S = \frac{\cos(\pi/14) - \cos(13\pi/14)}{2\sin(\pi/14)} = \frac{2\cos(\pi/14)}{2\sin(\pi/14)} = \cot\!\left(\frac{\pi}{14}\right).$"),
    ],
    "8.17": [
        sol(r"Since $|\sin x| \leq 1$, intersections with $y = \frac{x}{10}$ occur only for $|x| \leq 10$ (and $3\pi \approx 9.42 < 10 < 3.5\pi$)."),
        para(r"For $x > 0$, the line $y = x/10$ crosses $y = \sin x$ once in $(0, \pi)$ and twice in $(2\pi, 3\pi)$, giving $3$ positive roots. By odd symmetry, there are $3$ negative roots plus $x = 0$, giving $3 + 3 + 1 = 7$ real solutions."),
    ],
    "8.19": [
        sol(r"The series $\sum_{n=1}^{\infty} \big(\arctan\sqrt{n+1} - \arctan\sqrt{n}\big)$ telescopes directly. The $N$-th partial sum is:"),
        display(r"$S_{N} = \arctan\sqrt{N + 1} - \arctan(1) \xrightarrow{N \to \infty} \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}.$"),
    ],
    "8.20": [
        sol(r"Apply the double-angle cosine identity $\cos(2u) = 2\cos^{2} u - 1$ twice:"),
        display(r"$\cos(4\theta) = 2\cos^{2}(2\theta) - 1 = 2(2\cos^{2}\theta - 1)^{2} - 1 = 8\cos^{4}\theta - 8\cos^{2}\theta + 1 = 8x^{4} - 8x^{2} + 1.$"),
    ],
    "8.21": [
        sol(r"Expanding the dot product across the $K$ frequency pairs and applying $\cos(A - B) = \cos A\cos B + \sin A\sin B$:"),
        display(r"$\operatorname{PE}(p)^{\top}\operatorname{PE}(q) = \sum_{k=1}^{K} \Big[\sin(\omega_{k} p)\sin(\omega_{k} q) + \cos(\omega_{k} p)\cos(\omega_{k} q)\Big] = \sum_{k=1}^{K} \cos\!\big(\omega_{k}(p - q)\big),$"),
        para(r"which depends solely on the relative token offset $p - q$."),
    ],
    "8.23": [
        sol(r"Evaluate $\eta_{t} = \eta_{\min} + \frac{1}{2}(\eta_{\max} - \eta_{\min})\big(1 + \cos(\pi t / T)\big)$ and its derivative:"),
        display(r"$\frac{d\eta_{t}}{dt} = -\frac{\pi}{2T}(\eta_{\max} - \eta_{\min})\sin\!\left(\frac{\pi t}{T}\right).$"),
        para(r"At $t = 0$: $\eta_{0} = \eta_{\max}$, $\dot{\eta}_{0} = 0$. At $t = T/2$: $\eta_{T/2} = \frac{1}{2}(\eta_{\max} + \eta_{\min})$, $\dot{\eta}_{T/2} = -\frac{\pi}{2T}(\eta_{\max} - \eta_{\min})$. At $t = T$: $\eta_{T} = \eta_{\min}$, $\dot{\eta}_{T} = 0$ (zero-slope smooth landing)."),
    ],
    "8.27": [
        sol(r"Represent standardized returns as unit vectors on a sphere with angles $\theta_{12} = \arccos(0.8)$ ($\sin\theta_{12} = 0.6$) and $\theta_{23} = \arccos(0.6)$ ($\sin\theta_{23} = 0.8$). By the spherical triangle inequality, $|\theta_{12} - \theta_{23}| \leq \theta_{13} \leq \theta_{12} + \theta_{23}$, so:"),
        display(r"$\rho_{13} \in \big[\cos(\theta_{12} + \theta_{23}),\; \cos(\theta_{12} - \theta_{23})\big] = \big[0.8(0.6) - 0.6(0.8),\; 0.8(0.6) + 0.6(0.8)\big] = [0,\; 0.96].$"),
    ],
    "8.28": [
        sol(r"Substituting $t_{n} = \frac{n}{100}$ and using $2\pi$-periodicity and evenness of cosine:"),
        display(r"$\cos\!\left(2\pi \cdot 90 \cdot \frac{n}{100}\right) = \cos\!\left(2\pi n - 2\pi \cdot \frac{10n}{100}\right) = \cos\!\left(2\pi \cdot 10\,t_{n}\right).$"),
        para(r"Thus a $90\text{ Hz}$ sinusoid sampled at $f_{s} = 100\text{ Hz}$ aliases identically onto $10\text{ Hz}$ (since $90 > f_{s}/2 = 50\text{ Hz}$)."),
    ],
    "9.1": [
        sol(r"Since the vector makes equal acute angles $\alpha = \beta = \gamma$ with all three axes, its direction cosines satisfy $l = m = n > 0$ and $l^{2} + m^{2} + n^{2} = 1$:"),
        display(r"$3l^{2} = 1 \implies l = m = n = \frac{1}{\sqrt{3}}.$"),
    ],
    "9.28": [
        sol(r"Since $z_{i} = u^{\top}x_{i}$ has mean $0$ (data is centered), the sample variance of the projected scalars is:"),
        display(r"$\frac{1}{n}\sum_{i=1}^{n} (u^{\top}x_{i})^{2} = \frac{1}{n}\sum_{i=1}^{n} u^{\top}(x_{i}x_{i}^{\top})u = u^{\top}\!\left(\frac{1}{n}\sum_{i=1}^{n} x_{i}x_{i}^{\top}\right)u = u^{\top}Su.$"),
    ],
    "10.24": [
        sol(r"With $X \sim \operatorname{Binomial}(5, 0.7)$, majority voting succeeds when $X \geq 3$:"),
        display(r"$P(X \geq 3) = \binom{5}{3}(0.7)^{3}(0.3)^{2} + \binom{5}{4}(0.7)^{4}(0.3) + (0.7)^{5} = 0.3087 + 0.36015 + 0.16807 = 0.83692.$"),
        para(r"Ensemble majority voting boosts accuracy from $70.0\%$ to $83.7\%$."),
    ],
    "11.17": [
        sol(r"Let $M = \max_{1 \leq i \leq K} z_{i}$. Since $e^{z_{i}/\tau} > 0$ for all $i$ and $e^{z_{i}/\tau} \leq e^{M/\tau}$, bounding the sum from below by its largest term and from above by $K$ copies of it gives:"),
        display(r"$e^{M/\tau} \leq \sum_{i=1}^{K} e^{z_{i}/\tau} \leq K e^{M/\tau} \implies M \leq \tau\ln\!\left(\sum_{i=1}^{K} e^{z_{i}/\tau}\right) \leq M + \tau\ln K.$"),
    ],
    "12.6": [
        sol(r"Take the natural logarithm and expand $\ln(1 + u) = u + O(u^{2})$ as $u = r/n \to 0$:"),
        display(r"$\lim_{n \to \infty} nt\ln\!\left(1 + \frac{r}{n}\right) = \lim_{n \to \infty} nt\!\left(\frac{r}{n} - O(n^{-2})\right) = rt.$"),
        para(r"By continuity of the exponential function, $\lim_{n \to \infty}\left(1 + \frac{r}{n}\right)^{nt} = e^{rt}$."),
    ],
    "12.7": [
        sol(r"Integrate by parts with $u = x$, $dv = \lambda e^{-\lambda x}\,dx$ ($du = dx$, $v = -e^{-\lambda x}$):"),
        display(r"$\mathbb{E}[X] = \Big[-x e^{-\lambda x}\Big]_{0}^{\infty} + \int_{0}^{\infty} e^{-\lambda x}\,dx = \frac{1}{\lambda}.$"),
        para(r"Similarly, integrating $\mathbb{E}[X^{2}] = \int_{0}^{\infty} x^{2}\lambda e^{-\lambda x}\,dx$ by parts gives $\mathbb{E}[X^{2}] = \frac{2}{\lambda}\mathbb{E}[X] = \frac{2}{\lambda^{2}}$, hence $\operatorname{Var}(X) = \frac{2}{\lambda^{2}} - \frac{1}{\lambda^{2}} = \frac{1}{\lambda^{2}}$."),
    ],
    "12.8": [
        sol(r"Using $\sigma'(z) = \sigma(z)\big(1 - \sigma(z)\big)$, the first derivative simplifies to $\ell'(z) = \sigma(z) - y$. Differentiating once more gives:"),
        display(r"$\ell''(z) = \sigma'(z) = \sigma(z)\big(1 - \sigma(z)\big) > 0 \quad \forall z \in \mathbb{R},$"),
        para(r"proving that binary cross-entropy is strictly convex in the logit $z$."),
    ],
    "12.9": [
        sol(r"Rewrite as $\frac{dx}{dt} + \kappa x = \kappa\theta$ and multiply by the integrating factor $e^{\kappa t}$:"),
        display(r"$\frac{d}{dt}\!\left(e^{\kappa t} x\right) = \kappa\theta e^{\kappa t} \implies e^{\kappa t} x(t) - x_{0} = \theta(e^{\kappa t} - 1) \implies x(t) = \theta + (x_{0} - \theta)e^{-\kappa t}.$"),
    ],
    "12.11": [
        sol(r"Differentiate $\int_{-\infty}^{\infty} e^{-\alpha x^{2}}\,dx = \sqrt{\frac{\pi}{\alpha}}$ with respect to $\alpha$ under the integral sign:"),
        display(r"$-\int_{-\infty}^{\infty} x^{2} e^{-\alpha x^{2}}\,dx = -\frac{1}{2}\sqrt{\pi}\,\alpha^{-3/2} \implies \int_{-\infty}^{\infty} x^{2} e^{-\alpha x^{2}}\,dx = \frac{1}{2}\sqrt{\pi}\,\alpha^{-3/2}.$"),
        para(r"Setting $\alpha = \frac{1}{2\sigma^{2}}$ yields $\sqrt{2\pi}\,\sigma^{3}$; dividing by the normalizing constant $\sqrt{2\pi}\,\sigma$ proves $\mathbb{E}[X^{2}] = \sigma^{2}$."),
    ],
    "12.12": [
        sol(r"For $u(x, t) = (4\pi D t)^{-1/2} e^{-x^{2}/(4Dt)}$, differentiate in space and time:"),
        display(r"$\frac{\partial u}{\partial x} = -\frac{x}{2Dt}u \implies \frac{\partial^{2} u}{\partial x^{2}} = \left(-\frac{1}{2Dt} + \frac{x^{2}}{4D^{2}t^{2}}\right)u, \qquad \frac{\partial u}{\partial t} = \left(-\frac{1}{2t} + \frac{x^{2}}{4Dt^{2}}\right)u = D\frac{\partial^{2} u}{\partial x^{2}}.$"),
    ],
    "12.14": [
        sol(r"Apply the product rule to $f(x) = x\sigma(x)$ using $\sigma'(x) = \sigma(x)(1 - \sigma(x))$:"),
        display(r"$f'(x) = \sigma(x) + x\sigma(x)\big(1 - \sigma(x)\big) = \sigma(x) + f(x)\big(1 - \sigma(x)\big).$"),
    ],
    "12.15": [
        sol(r"Differentiate both sides of $C(\lambda S, \lambda K) = \lambda C(S, K)$ with respect to $\lambda$ by the multivariable chain rule, then evaluate at $\lambda = 1$:"),
        display(r"$S\,\frac{\partial C}{\partial S}(\lambda S, \lambda K) + K\,\frac{\partial C}{\partial K}(\lambda S, \lambda K) = C(S, K) \xrightarrow{\lambda = 1} S\frac{\partial C}{\partial S} + K\frac{\partial C}{\partial K} = C(S, K).$"),
    ],
    "12.21": [
        sol(r"Differentiate $\operatorname{VaR}(\lambda w) = \lambda\operatorname{VaR}(w)$ with respect to $\lambda$ via the multivariable chain rule and evaluate at $\lambda = 1$:"),
        display(r"$\sum_{i=1}^{N} w_{i}\frac{\partial \operatorname{VaR}}{\partial w_{i}}(\lambda w) = \operatorname{VaR}(w) \xrightarrow{\lambda = 1} \operatorname{VaR}(w) = \sum_{i=1}^{N} w_{i}\frac{\partial \operatorname{VaR}}{\partial w_{i}}.$"),
    ],
    "13.1": [
        sol(r"Read coordinates directly from the unit circle $x^{2} + y^{2} = 1$:"),
        display(r"$\text{At } \theta = \pi:\quad (\cos\pi, \sin\pi) = (-1, 0); \qquad \text{At } \theta = \frac{3\pi}{2}:\quad \left(\cos\frac{3\pi}{2}, \sin\frac{3\pi}{2}\right) = (0, -1).$"),
    ],
    "13.6": [
        sol(r"Evaluate $\eta_{t} = \frac{1}{2}\eta_{0}\big(1 + \cos(\pi t / T)\big)$ at each checkpoint:"),
        display(r"$t = 0 \implies \eta_{0}; \quad t = \frac{T}{3}\;\left(\cos\frac{\pi}{3} = 0.5\right) \implies 0.75\,\eta_{0}; \quad t = \frac{T}{2} \implies 0.50\,\eta_{0}; \quad t = T \implies 0.$"),
    ],
    "13.15": [
        sol(r"Let $x = \cos\theta$, so $T_{n}(x) = \cos(n\theta)$. By the sum-to-product identity:"),
        display(r"$\cos\big((n+1)\theta\big) + \cos\big((n-1)\theta\big) = 2\cos\theta\cos(n\theta) \implies T_{n+1}(x) = 2xT_{n}(x) - T_{n-1}(x).$"),
        para(r"Starting from $T_{0}(x) = 1$ and $T_{1}(x) = x$, we obtain $T_{2}(x) = 2x^{2} - 1$ and $T_{3}(x) = 4x^{3} - 3x$."),
    ],
    "13.16": [
        sol(r"By Bochner's Theorem, the Fourier dual of the Gaussian RBF kernel $k(z) = e^{-\|z\|_{2}^{2}/2}$ is the standard multivariate normal density $\omega \sim \mathcal{N}(0, I_{d})$, giving the unbiased 2D random Fourier feature map:"),
        display(r"$\phi_{\omega}(x) = \begin{pmatrix}\cos(\omega^{\top}x) \\ \sin(\omega^{\top}x)\end{pmatrix}, \qquad \mathbb{E}_{\omega \sim \mathcal{N}(0, I_{d})}\!\left[\phi_{\omega}(x)^{\top}\phi_{\omega}(y)\right] = e^{-\|x-y\|_{2}^{2}/2}.$"),
    ],
    "13.19": [
        sol(r"Differentiate $\operatorname{arcsinh}(x) = \ln\!\left(x + \sqrt{x^{2} + 1}\right)$ via the chain rule:"),
        display(r"$\frac{d}{dx}\ln\!\left(x + \sqrt{x^{2} + 1}\right) = \frac{1}{x + \sqrt{x^{2} + 1}}\left(1 + \frac{x}{\sqrt{x^{2} + 1}}\right) = \frac{1}{x + \sqrt{x^{2} + 1}} \cdot \frac{\sqrt{x^{2} + 1} + x}{\sqrt{x^{2} + 1}} = \frac{1}{\sqrt{x^{2} + 1}}.$"),
    ],
    "14.9": [
        sol(r"Setting $\nabla_{w}\!\left(\|Xw - y\|_{2}^{2} + \lambda\|w\|_{2}^{2}\right) = 0$ gives $(X^{\top}X + \lambda I)\hat{w}_{\mathrm{ridge}} = X^{\top}y$. Since $X^{\top}X \succeq 0$ has eigenvalues $\mu_{i} \geq 0$, the eigenvalues of $X^{\top}X + \lambda I$ are:"),
        display(r"$\mu_{i} + \lambda \geq \lambda > 0 \implies X^{\top}X + \lambda I \succ 0 \quad \text{(strictly positive definite and always invertible)}.$"),
    ],
    "14.16": [
        sol(r"For $A = U\Sigma V^{\top}$ with non-zero singular values $\sigma_{1}, \ldots, \sigma_{r}$, the Moore–Penrose pseudoinverse is $A^{+} = V\Sigma^{+}U^{\top}$, where:"),
        display(r"$\Sigma^{+} = \operatorname{diag}\!\left(\sigma_{1}^{-1}, \ldots, \sigma_{r}^{-1}, 0, \ldots, 0\right).$"),
        para(r"Using $U^{\top}U = I$ and $V^{\top}V = I$, we verify $AA^{+}A = U\Sigma V^{\top} V\Sigma^{+} U^{\top} U\Sigma V^{\top} = U(\Sigma\Sigma^{+}\Sigma)V^{\top} = U\Sigma V^{\top} = A$."),
    ],
    "14.19": [
        sol(r"For $A = \begin{pmatrix}4 & -1 & 1 \\ -1 & 5 & 2 \\ 1 & 2 & 6\end{pmatrix}$ (real symmetric, so all eigenvalues are real), the three Gershgorin disks are:"),
        display(r"$|\lambda - 4| \leq |-1| + |1| = 2 \implies [2, 6], \quad |\lambda - 5| \leq 3 \implies [2, 8], \quad |\lambda - 6| \leq 3 \implies [3, 9].$"),
        para(r"Every eigenvalue lies in $[2, 6] \cup [2, 8] \cup [3, 9] = [2, 9] \subset (0, \infty)$, proving $A \succ 0$ without computing $\det(A - \lambda I)$."),
    ],
    "16.20": [
        sol(r"Setting $0$ in the subdifferential of $\frac{1}{2}(w - z)^{2} + \lambda_{1}|w| + \frac{1}{2}\lambda_{2}w^{2}$ gives $(1 + \lambda_{2})w + \lambda_{1}\partial|w| \ni z$, whose unique solution is scaled soft-thresholding:"),
        display(r"$w^{*} = \frac{S_{\lambda_{1}}(z)}{1 + \lambda_{2}} = \frac{\operatorname{sgn}(z)\max(|z| - \lambda_{1},\, 0)}{1 + \lambda_{2}}.$"),
    ],
    "16.22": [
        sol(r"Minimize $d\theta^{\top}\nabla\mathcal{L}(\theta)$ subject to $d\theta^{\top}F(\theta)\,d\theta = \varepsilon^{2}$ via the Lagrangian $d\theta^{\top}\nabla\mathcal{L}(\theta) + \lambda\big(d\theta^{\top}F(\theta)\,d\theta - \varepsilon^{2}\big)$. Setting $\nabla_{d\theta} = 0$ gives $\nabla\mathcal{L}(\theta) + 2\lambda F(\theta)\,d\theta = 0$, hence:"),
        display(r"$d\theta \propto -F(\theta)^{-1}\nabla\mathcal{L}(\theta) \qquad \text{(Amari's Natural Gradient)}.$"),
    ],
}

# =========================================================================
# 5. CHAPTER 1-10 TIER DIVIDERS (30 TIER HEADERS RESTORED)
# =========================================================================

CH1_10_TIERS = {
    "1": ("Tier 1: Core Mathematical Foundations & Analytical Drills", 1, 10),
    "11": ("Tier 2: Advanced Analytical & Olympiad/Honours Mastery", 11, 20),
    "21": ("Tier 3: AI/ML & Quant Engineering Applications", 21, 30),
}


def apply_enhancements(chapters):
    """Apply all syllabus completeness & math-cleanliness enhancements in-place."""
    for ch in chapters:
        num = ch["num"]

        # 1. Attach structured chapter intro (Motivation Box or Symbol / Rosetta Table)
        if num in INTRO_BOXES:
            ib = INTRO_BOXES[num]
            ch["introBox"] = {
                "title": ib["title"],
                "runs": md_runs(ib["body"]),
            }
        if num in SYMBOL_TABLES:
            st = SYMBOL_TABLES[num]
            ch["symbolTable"] = {
                "title": st["title"],
                "columns": st["columns"],
                "rows": [[md_runs(cell) for cell in row] for row in st["rows"]],
            }

        # 2. Attach high-resolution PDF figure to its exact section
        if num in CHAPTER_FIGURES:
            fig = CHAPTER_FIGURES[num]
            for sec in ch["sections"]:
                if sec["num"] == fig["section"]:
                    sec["blocks"].append({
                        "type": "figure",
                        "num": fig["num"],
                        "src": fig["src"],
                        "caption": md_runs(fig["caption"]),
                    })
                    break

        # 3. Replace garbled Volume IV Theorems (11.1 - 21.1) & restore Tier 4 headers
        for sec in ch["sections"]:
            snum = sec["num"]
            if snum in VOL4_THEOREMS:
                th_num, next_prob, th_title, stmt_blks, proof_blks, tier4_title = VOL4_THEOREMS[snum]
                blks = sec["blocks"]
                i_th = next((i for i, b in enumerate(blks)
                             if b.get("type") == "theorem" and b.get("num") == th_num), None)
                j_pr = next((i for i, b in enumerate(blks)
                             if b.get("type") == "problem" and b.get("num") == next_prob), None)
                if i_th is not None and j_pr is not None and i_th < j_pr:
                    first_stmt = stmt_blks[0]["runs"] if stmt_blks else []
                    extra_stmt = stmt_blks[1:]
                    replacement = [
                        {
                            "type": "theorem",
                            "num": th_num,
                            "title": th_title,
                            "open": True,
                            "runs": first_stmt,
                        }
                    ] + extra_stmt + proof_blks + [
                        {"type": "tier", "title": tier4_title}
                    ]
                    blks[i_th:j_pr] = replacement

            # 4. Restore Tier 1 / 2 / 3 dividers in Chapters 1-10 graded practice problems
            if 1 <= num <= 10:
                blks = sec["blocks"]
                new_blks = []
                for b in blks:
                    if b.get("type") == "problem" and b.get("num"):
                        parts = b["num"].split(".")
                        if len(parts) == 2 and parts[1] in CH1_10_TIERS:
                            label, lo, hi = CH1_10_TIERS[parts[1]]
                            if parts[1] == "1":
                                new_blks.append({
                                    "type": "tier",
                                    "title": f"Chapter {num} Graded Practice Problems ({num}.1 – {num}.30) — {label} ({num}.{lo} – {num}.{hi})",
                                })
                            else:
                                new_blks.append({
                                    "type": "tier",
                                    "title": f"{label} ({num}.{lo} – {num}.{hi})",
                                })
                    new_blks.append(b)
                sec["blocks"] = new_blks

            # 5. Clean all 60 remaining garbled problem solutions
            blks = sec["blocks"]
            i = 0
            while i < len(blks):
                b = blks[i]
                if b.get("type") == "problem" and b.get("num") in CLEAN_SOLUTIONS:
                    pnum = b["num"]
                    # Find end of this problem's child blocks
                    j = i + 1
                    while j < len(blks) and blks[j].get("type") not in (
                        "theorem", "example", "problem", "exam", "section", "tier", "figure"
                    ):
                        j += 1
                    # Preserve any leading statement display/para only if problem has no curated statement
                    # Since almost all of these already have b["statement"], replace all children cleanly!
                    blks[i + 1:j] = CLEAN_SOLUTIONS[pnum]
                    i = i + 1 + len(CLEAN_SOLUTIONS[pnum])
                    continue
                i += 1
