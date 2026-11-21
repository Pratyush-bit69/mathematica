"""Deep, beginner-friendly pedagogical teaching blocks (Plain-English Intuition,
Concrete Numerical Walkthrough, and Common Pitfall) for all 39 theory sections
of Volumes IV and V (Chapters 11–30) of MATHEMATICA.
"""

PEDAGOGY_VOL4_5 = {
    "11.1": {
        "intuition": (
            r"An injection guarantees you never collide two distinct inputs onto the same output, "
            r"while a surjection guarantees every target value is reachable; together they form a bijection, "
            r"which is the exact prerequisite for a clean two-way dictionary (an invertible function). "
            r"The logistic sigmoid $\sigma(z)$ and its inverse the logit $\ln(p/(1-p))$ form such a bijection "
            r"between unbounded real scores (log-odds) and strict probabilities in $(0, 1)$. "
            r"When extending this idea to $K$ classes via softmax, raw exponentials easily overflow floating-point memory, "
            r"so subtracting the maximum score first turns an explosive sum into a smooth, shift-invariant calculation."
        ),
        "walkthrough_title": "Overflow-Safe Log-Sum-Exp & Softmax on Huge Logits",
        "walkthrough": [
            r"Take raw classifier logits $z = (1000, 1001, 999)$. Directly evaluating $e^{1001}$ overflows IEEE-754 float64 (whose ceiling is near $e^{709.78}$), producing NaN.",
            r"Factor out the maximum logit $m = \max_i z_i = 1001$, shifting the vector to $z - m = (-1, 0, -2)$ so every exponent is $\le 0$.",
            r"Sum the shifted exponentials: $S = e^{-1} + e^{0} + e^{-2} \approx 0.3679 + 1 + 0.1353 = 1.5032$.",
            r"Recover $\mathrm{LSE}(z) = 1001 + \ln(1.5032) \approx 1001.4076$, and divide each shifted exponential by $S$ to get exact softmax probabilities $(0.2447, 0.6652, 0.0900)$.",
        ],
        "pitfall": (
            r"Applying $\ln$ or logit directly to hard classifier outputs $p \in \{0, 1\}$ or unshifted exponentials crashes production loss functions. "
            r"For instance, computing $\ln(1 - \sigma(40))$ in float64 rounds $\sigma(40)$ to $1.0$ and returns $-\infty$, "
            r"whereas the log-sum-exp identity $-\ln(1 + e^{40}) \approx -40$ remains finite and accurate."
        ),
    },
    "11.2": {
        "intuition": (
            r"Three master inequalities quietly govern almost every bound in probability, finance, and machine learning. "
            r"AM-GM says the arithmetic mean always beats or equals the geometric mean, which explains why volatile compounding "
            r"always trails average return; Cauchy-Schwarz says a dot product never exceeds the product of lengths, "
            r"capping portfolio Sharpe ratios and correlation; and Jensen's inequality says curving a random variable "
            r"through a convex bowl raises its average. "
            r"Meanwhile, complex roots of unity spread evenly around the unit circle like clock ticks, turning oscillations and Fourier transforms into pure geometry."
        ),
        "walkthrough_title": "Volatility Drag via Jensen's Inequality and AM-GM",
        "walkthrough": [
            r"Consider an asset whose wealth multiplier $X$ is $1$ or $9$ with equal probability $1/2$.",
            r"Its arithmetic average multiplier is $\mathbb{E}[X] = \frac{1 + 9}{2} = 5$, so $\ln(\mathbb{E}[X]) = \ln 5 \approx 1.6094$.",
            r"Because $\ln$ is strictly concave, compute the expected log-return: $\mathbb{E}[\ln X] = \frac{1}{2}(\ln 1 + \ln 9) = \ln 3 \approx 1.0986 < 1.6094$.",
            r"Exponentiating gives the geometric mean $\sqrt{1 \cdot 9} = 3 < 5$: the gap $1.6094 - 1.0986 = 0.5108$ is pure Jensen volatility drag.",
        ],
        "pitfall": (
            r"Do not confuse the arithmetic expected return with the long-run compound growth rate. "
            r"A strategy that alternates $+50\%$ and $-50\%$ has arithmetic mean return $0$ per period, "
            r"yet $1.5 \times 0.5 = 0.75$ loses $25$ percent of capital every two steps because AM strictly exceeds GM."
        ),
    },
    "11.3": {
        "intuition": (
            r"Every convex bowl can be described in two equivalent ways: by listing its height at every point $x$, "
            r"or by recording the tightest intercept of every tangent line with slope $y$ that supports the bowl from below. "
            r"That dual slope-intercept view is the Fenchel conjugate $f^*(y)$, and taking the conjugate twice recovers the tightest convex envelope beneath $f$. "
            r"Similarly, polynomial root localization traps every hidden complex root inside explicit disks using only the coefficients, "
            r"or as eigenvalues of a single companion matrix."
        ),
        "walkthrough_title": "Fenchel Biconjugate Round-Trip on a Quadratic",
        "walkthrough": [
            r"Start with $f(x) = 2x^2$ ($a = 4$) and evaluate its Fenchel conjugate $f^*(y) = \sup_x (xy - 2x^2)$ at slope $y = 6$.",
            r"Set the derivative $6 - 4x = 0$ to find the maximizing point $x^* = 1.5$.",
            r"Substitute back: $f^*(6) = 6(1.5) - 2(1.5)^2 = 9 - 4.5 = 4.5$, matching the closed form $y^2 / 8$ at $y = 6$.",
            r"Conjugate once more at $x = 2$: $f^{**}(2) = \sup_y (2y - y^2/8)$ peaks at $y^* = 8$ with value $2(8) - 64/8 = 8 = 2(2)^2 = f(2)$.",
        ],
        "pitfall": (
            r"Biconjugation $f^{**} = f$ holds only when $f$ is convex and lower semicontinuous. "
            r"For the non-convex double well $f(x) = (x^2 - 1)^2$, $f^{**}(x)$ flattens the middle hump into $0$ on $[-1, 1]$, "
            r"so $f^{**}(0) = 0 \neq 1 = f(0)$."
        ),
    },
    "12.1": {
        "intuition": (
            r"Taylor's theorem approximates any smooth curve near a base point by matching its height, slope, curvature, and higher twists, "
            r"while the Lagrange remainder turns that local polynomial into a rigorous worst-case error certificate. "
            r"When you need to integrate a bell curve that has no elementary antiderivative, squaring the Gaussian integral shifts it into 2D polar coordinates "
            r"where the radius integral becomes elementary. "
            r"And when an integral depends on an external parameter, Leibniz's rule lets you differentiate straight through the integral sign."
        ),
        "walkthrough_title": "2nd-Order Taylor Approximation of exp(0.2) with Error Bound",
        "walkthrough": [
            r"Expand $f(x) = e^x$ around $0$ up to degree $2$: $P_2(x) = 1 + x + \frac{1}{2}x^2$.",
            r"Evaluate at $x = 0.2$: $P_2(0.2) = 1 + 0.2 + 0.02 = 1.22$.",
            r"Compute the Lagrange remainder $R_2(0.2) = \frac{e^{\xi}}{3!}(0.2)^3 = \frac{0.008}{6} e^{\xi}$ for some $\xi \in (0, 0.2)$.",
            r"Since $1 < e^{\xi} < e^{0.2} < 1.25$, the true error is guaranteed to lie in $(0.00133, 0.00167)$; indeed $e^{0.2} \approx 1.22140$, an error of $0.00140$.",
        ],
        "pitfall": (
            r"Infinite smoothness does not guarantee a Taylor series converges to the original function away from the expansion point. "
            r"The classic counterexample $f(x) = e^{-1/x^2}$ (with $f(0)=0$) has $f^{(n)}(0) = 0$ for every $n \ge 0$, "
            r"so its Taylor series around $0$ is identically $0$ even though $f(x) > 0$ for all $x \neq 0$."
        ),
    },
    "12.2": {
        "intuition": (
            r"Automatic differentiation is not finite differences and not symbolic algebra: it walks the computation graph of elementary ops using the exact chain rule. "
            r"Forward-mode (JVP) pushes sensitivity forward from one input to all outputs in a single pass, which wins when inputs are few and outputs are many. "
            r"Reverse-mode (VJP, backpropagation) pulls sensitivity backward from one scalar loss to millions of weights in a single pass, "
            r"which is why every modern neural network trains with reverse-mode autodiff."
        ),
        "walkthrough_title": "One-Pass Reverse-Mode VJP on a Two-Input Graph",
        "walkthrough": [
            r"Evaluate $y = \ln(x_1 x_2 + x_1)$ at $(x_1, x_2) = (2, 3)$: intermediate nodes are $a = x_1 x_2 = 6$, $b = a + x_1 = 8$, and $y = \ln(8) \approx 2.0794$.",
            r"Seed the reverse pass at the output with $\bar{y} = 1$, then pull back through $y = \ln b$ to get $\bar{b} = \bar{y}/b = 1/8 = 0.125$.",
            r"Pull back across $b = a + x_1$: both parents receive $\bar{a} = 0.125$ and direct contribution $\bar{x}_1 \leftarrow 0.125$.",
            r"Pull back across $a = x_1 x_2$: $\bar{x}_1 \leftarrow 0.125 + \bar{a} x_2 = 0.125 + 0.375 = 0.50$, and $\bar{x}_2 = \bar{a} x_1 = 0.25$, yielding the full gradient $(0.5, 0.25)$ in one sweep.",
        ],
        "pitfall": (
            r"Reverse-mode must cache intermediate activations ($a$ and $b$ above) during the forward pass to evaluate derivatives backward, "
            r"so deep networks run out of GPU memory long before they run out of FLOPs unless activation checkpointing recomputes selected layers."
        ),
    },
    "13.1": {
        "intuition": (
            r"Memorizing dozens of trigonometric formulas is unnecessary when every angle lives as a point $(\cos\theta, \sin\theta)$ on the unit circle. "
            r"Because multiplying complex numbers $e^{i\alpha} e^{i\beta} = e^{i(\alpha+\beta)}$ simply adds their rotation angles, "
            r"every angle-addition, double-angle, and product-to-sum identity drops out in two lines of basic algebra. "
            r"Meanwhile, the $\sqrt{n}/2$ pattern for $0^\circ, 30^\circ, 45^\circ, 60^\circ, 90^\circ$ locks every landmark angle into instant recall."
        ),
        "walkthrough_title": "Deriving cos(75 deg) and sin(75 deg) via Complex Multiplication",
        "walkthrough": [
            r"Decompose $75^\circ = 45^\circ + 30^\circ$ into two unit-circle landmarks: $e^{i45^\circ} = \frac{\sqrt{2}}{2}(1 + i)$ and $e^{i30^\circ} = \frac{\sqrt{3}}{2} + \frac{1}{2}i$.",
            r"Multiply them directly: $e^{i75^\circ} = \frac{\sqrt{2}}{4}(1 + i)(\sqrt{3} + i)$.",
            r"Expand real and imaginary parts: $\frac{\sqrt{2}}{4}[(\sqrt{3} - 1) + i(\sqrt{3} + 1)]$.",
            r"Read off both values immediately: $\cos 75^\circ = \frac{\sqrt{6}-\sqrt{2}}{4} \approx 0.2588$ and $\sin 75^\circ = \frac{\sqrt{6}+\sqrt{2}}{4} \approx 0.9659$.",
        ],
        "pitfall": (
            r"Forgetting radians vs. degrees or quadrant signs destroys derivative and inverse-trig calculations. "
            r"Evaluating $\arcsin(\sin(5\pi/6))$ returns $\pi/6$, not $5\pi/6$, because $\arcsin$ is restricted to $[-\pi/2, \pi/2]$."
        ),
    },
    "13.2": {
        "intuition": (
            r"Poisson summation reveals a profound duality: sampling a signal at regular ticks in time replicates its frequency spectrum at regular shifts in frequency. "
            r"If you sample faster than twice the highest frequency present, those shifted copies never overlap, so a clean low-pass filter recovers the continuous wave with zero error. "
            r"That is the Nyquist-Shannon sampling theorem, explaining both digital audio fidelity and why undersampled spinning wheels appear to turn backward."
        ),
        "walkthrough_title": "Aliasing of a 6 Hz Signal Sampled at 10 Hz",
        "walkthrough": [
            r"Take a pure cosine $x(t) = \cos(2\pi \cdot 6 t)$ with maximum frequency $f_{\max} = 6\text{ Hz}$; Nyquist requires $f_s > 12\text{ Hz}$.",
            r"Undersample at $f_s = 10\text{ Hz}$ ($\Delta t = 0.1\text{ s}$), producing samples $x[n] = \cos(2\pi \cdot 0.6 n)$.",
            r"At $n = 1$ ($t = 0.1\text{ s}$), $x[1] = \cos(1.2\pi) \approx -0.8090$; at $n = 2$, $x[2] = \cos(2.4\pi) = \cos(0.4\pi) \approx +0.3090$.",
            r"Notice $\cos(2\pi \cdot 0.6 n) = \cos(2\pi (1 - 0.6) n) = \cos(2\pi \cdot 4 (0.1 n))$: the $6\text{ Hz}$ tone is indistinguishable from a $4\text{ Hz}$ alias.",
        ],
        "pitfall": (
            r"Sampling at the exact Nyquist frequency $f_s = 2 f_{\max}$ is NOT enough if the phase aligns with zero crossings. "
            r"Sampling $x(t) = \sin(2\pi \cdot 5 t)$ at $10\text{ Hz}$ ($t = 0, 0.1, 0.2, \dots$) produces $\sin(\pi n) = 0$ at every single sample."
        ),
    },
    "14.1": {
        "intuition": (
            r"Every rectangular matrix $A$ splits input space into the vectors it preserves (row space) and the vectors it crushes (nullspace), "
            r"and splits output space into reachable targets (column space) and unreachable residuals (left nullspace). "
            r"Least squares simply drops a perpendicular from your noisy target $b$ onto the column space, making the residual orthogonal to every column. "
            r"Meanwhile, the Spectral Theorem rotates symmetric matrices onto orthogonal axes, SVD generalizes that rotation-stretch-rotation picture to any rectangular matrix, "
            r"and Cholesky factors positive-definite covariance matrices into triangular square roots."
        ),
        "walkthrough_title": "Ordinary Least Squares & Orthogonality of the Residual",
        "walkthrough": [
            r"Fit a line $y = c_0 + c_1 t$ to points $(-1, 1), (0, 2), (1, 4)$, so $A$ has columns $(1,1,1)^T$ and $(-1,0,1)^T$ and $b = (1, 2, 4)^T$.",
            r"Form the normal matrix $A^T A = \mathrm{diag}(3, 2)$ and right-hand side $A^T b = (7, 3)^T$.",
            r"Solve $\hat{c} = (A^T A)^{-1} A^T b = (7/3, 3/2)^T \approx (2.333, 1.500)^T$, giving predictions $\hat{b} = (5/6, 7/3, 23/6)^T$.",
            r"Compute the residual $r = b - \hat{b} = (1/6, -1/3, 1/6)^T$ and verify $A^T r = (0, 0)^T$: $r$ lies strictly in the left nullspace $\mathcal{N}(A^T)$.",
        ],
        "pitfall": (
            r"Forming $(A^T A)^{-1} A^T b$ explicitly in numerical code squares the condition number $\kappa(A)$ to $\kappa(A)^2$ and destroys precision. "
            r"For nearly collinear features (e.g., $\kappa(A) = 10^8$), normal equations lose all $16$ digits of float64 accuracy, whereas QR or SVD solves it cleanly."
        ),
    },
    "14.2": {
        "intuition": (
            r"Instead of solving a high-degree characteristic polynomial, the Rayleigh-Ritz principle turns eigenvalues into an optimization game: "
            r"the largest eigenvalue of a symmetric matrix is simply the maximum stretch $x^T A x / x^T x$ over all unit directions, "
            r"and subsequent eigenvalues maximize the same stretch in directions orthogonal to earlier winners. "
            r"Loewner matrix calculus extends ordinary scalar derivatives to matrix-valued maps, letting you differentiate eigenvalues, log-determinants, and inverses analytically."
        ),
        "walkthrough_title": "Rayleigh Quotient Bounds on a 2x2 Symmetric Matrix",
        "walkthrough": [
            r"Take symmetric $A$ with rows $(5, 2)$ and $(2, 2)$, whose true eigenvalues satisfy $\lambda^2 - 7\lambda + 6 = 0$, giving $\lambda_1 = 6, \lambda_2 = 1$.",
            r"Probe the Rayleigh quotient $R(x) = \frac{x^T A x}{x^T x}$ along the naive axis $x_0 = (1, 0)^T$: $R(x_0) = 5/1 = 5$, trapped strictly inside $[1, 6]$.",
            r"Test the eigenvector $x_1 = (2, 1)^T$: $A x_1 = (12, 6)^T = 6 x_1$, so $R(x_1) = 30 / 5 = 6 = \lambda_{\max}$.",
            r"Test the orthogonal direction $x_2 = (1, -2)^T$: $R(x_2) = (5 - 8 + 8)/5 = 1 = \lambda_{\min}$, confirming the variational sandwich.",
        ],
        "pitfall": (
            r"The Rayleigh quotient theorem requires $A$ to be symmetric (or Hermitian). "
            r"For the non-symmetric shear matrix with rows $(0, 1)$ and $(0, 0)$, both eigenvalues are $0$, yet at $x = (1, 1)^T$ the Rayleigh quotient is $R(x) = 1/2 > 0$."
        ),
    },
    "15.1": {
        "intuition": (
            r"Bayes' theorem is disciplined belief updating: multiply how plausible a hypothesis was before seeing data by how well it explains the evidence, then renormalize. "
            r"Six core distributions cover most stochastic modeling (Bernoulli, Binomial, Poisson, Exponential, Normal, Log-Normal), "
            r"while the Law of Total Variance splits uncertainty cleanly into average within-group noise plus between-group spread. "
            r"Finally, the Central Limit Theorem explains why sums stabilize into Gaussians, and KL divergence measures the extra coding bits wasted by a wrong model."
        ),
        "walkthrough_title": "Bayesian Base-Rate Reality Check on a 99 Percent Accurate Test",
        "walkthrough": [
            r"Suppose a rare condition has base prevalence $P(D) = 0.01$, test sensitivity $P(+ \mid D) = 0.99$, and false-positive rate $P(+ \mid D^c) = 0.05$.",
            r"Compute true-positive mass: $0.01 \times 0.99 = 0.0099$.",
            r"Compute false-positive mass: $0.99 \times 0.05 = 0.0495$, so total positive probability is $P(+) = 0.0099 + 0.0495 = 0.0594$.",
            r"Update via Bayes' rule: $P(D \mid +) = 0.0099 / 0.0594 = 1/6 \approx 16.67$ percent — five out of six positives are still false alarms.",
        ],
        "pitfall": (
            r"Confusing $P(+ \mid D)$ with $P(D \mid +)$ (the prosecutor's fallacy) ignores base rates and overstates certainty. "
            r"Even more subtly, KL divergence is asymmetric: $\mathrm{KL}(P \| Q) \neq \mathrm{KL}(Q \| P)$, so minimizing the wrong direction forces mode-averaging instead of mode-seeking."
        ),
    },
    "15.2": {
        "intuition": (
            r"Chebyshev's inequality uses only variance and gives slow polynomial tail decay $1/t^2$, which is far too weak for high-dimensional learning guarantees. "
            r"Chernoff bounding exponentiates the variable first, applies Markov's inequality, and optimizes the tilt parameter $\lambda$ to turn light tails into exponential decay $\exp(-n t^2 / (2\sigma^2))$. "
            r"Donsker-Varadhan duality pushes this further, expressing KL divergence as a supremum over exponential tilts that underpins PAC-Bayes bounds and distributionally robust finance."
        ),
        "walkthrough_title": "Chernoff vs. Chebyshev Tail Bound for 100 Coin Flips",
        "walkthrough": [
            r"Let $\bar{X} = \frac{1}{n}\sum_{i=1}^{n} X_i$ average $n = 100$ independent $\pm 1$ Rademacher flips ($1$-sub-Gaussian, $\sigma^2 = 1$).",
            r"Bound the probability of a $t = 0.30$ deviation, $\mathbb{P}(\bar{X} \ge 0.30)$.",
            r"Chebyshev uses $\mathrm{Var}(\bar{X}) = 1/100 = 0.01$, giving $\mathbb{P}(|\bar{X}| \ge 0.30) \le 0.01 / 0.09 \approx 0.1111$.",
            r"Chernoff's sub-Gaussian bound gives $\mathbb{P}(\bar{X} \ge 0.30) \le \exp(-100 \cdot 0.30^2 / 2) = e^{-4.5} \approx 0.0111$ — ten times tighter.",
        ],
        "pitfall": (
            r"Applying a sub-Gaussian Chernoff bound to heavy-tailed financial returns (like Student-$t$ with $\nu = 3$ or Pareto jumps) fails catastrophically, "
            r"because their moment generating function $\mathbb{E}[e^{\lambda X}] = \infty$ for every $\lambda > 0$."
        ),
    },
    "16.1": {
        "intuition": (
            r"Smoothness $L$ measures the sharpest curvature of a loss landscape, while strong convexity $\mu$ measures its flattest direction; "
            r"their ratio $\kappa = L/\mu$ (the condition number) dictates how severely gradient descent zig-zags in narrow valleys. "
            r"AdamW pre-scales coordinates to tame ill-conditioning while decoupling weight decay, KKT conditions extend zero-gradient optimality to inequality constraints, "
            r"Lasso induces sparsity with $\ell_1$ corners, and Markowitz and Kelly optimize risk-adjusted mean-variance and log-wealth."
        ),
        "walkthrough_title": "Zig-Zag Contraction Rate on an Ill-Conditioned Valley",
        "walkthrough": [
            r"Minimize $f(x, y) = \frac{1}{2}(x^2 + 100 y^2)$ starting from $(x_0, y_0) = (10, 1)$, so $\mu = 1$, $L = 100$, and $\kappa = 100$.",
            r"The optimal constant step size is $\eta = \frac{2}{\mu + L} = \frac{2}{101} \approx 0.0198$.",
            r"Evaluate $\nabla f(10, 1) = (10, 100)$ and update: $x_1 = 10 - 0.0198(10) = 9.802$, $y_1 = 1 - 0.0198(100) = -0.980$.",
            r"Both coordinates shrink by only $\frac{L-\mu}{L+\mu} = \frac{99}{101} \approx 0.9802$ per step, requiring $\approx 115$ iterations just to cut error tenfold.",
        ],
        "pitfall": (
            r"Choosing a step size larger than $2/L$ causes immediate divergence, and ignoring decoupled weight decay in Adam leaks $\ell_2$ penalties into adaptive step scaling. "
            r"Also, betting twice the Kelly fraction $2 f^*$ yields zero asymptotic log-growth and guarantees wild drawdowns."
        ),
    },
    "16.2": {
        "intuition": (
            r"Overparameterized neural networks are full of flat directions and non-convex saddles, yet gradient descent still drives training loss to zero globally. "
            r"The Polyak-Łojasiewicz (PL) condition explains why: as long as gradient norm squared grows at least linearly with remaining excess loss, "
            r"gradient descent converges exponentially fast without needing global convexity or a unique minimizer. "
            r"Alongside it, KKT geometry states that at a constrained optimum, any improving direction must point outside the feasible cone."
        ),
        "walkthrough_title": "PL Linear Convergence Even When the Hessian Is Singular",
        "walkthrough": [
            r"Consider $f(x_1, x_2) = \frac{1}{2}(x_1 + 2x_2 - 3)^2$, which has a whole line of minimizers and $\mu_{\text{strong}} = 0$ (not strongly convex).",
            r"Its gradient is $\nabla f(x) = (x_1 + 2x_2 - 3) v$ with $v = (1, 2)^T$ and $\|v\|^2 = 5$, so $L = 5$ and $\frac{1}{2}\|\nabla f(x)\|^2 = 5 f(x)$ ($\mu_{\text{PL}} = 5$).",
            r"Start at $(0, 0)$ where $f(0, 0) = 4.5$ and $\nabla f(0, 0) = (-3, -6)^T$.",
            r"Take one step with $\eta = 1/L = 0.2$: $x^{(1)} = (0, 0) - 0.2(-3, -6) = (0.6, 1.2)$, hitting $0.6 + 2(1.2) - 3 = 0$ and $f(x^{(1)}) = 0$ in one step.",
        ],
        "pitfall": (
            r"Remember that KKT conditions are necessary only under a constraint qualification (such as LICQ or Slater's condition). "
            r"Minimizing $x$ subject to $x^2 \le 0$ has optimum $x^* = 0$, yet $\nabla(x) = 1$ cannot equal $-\lambda \nabla(x^2) = 0$ for any multiplier $\lambda$, because the constraint gradient vanishes."
        ),
    },
    "17.1": {
        "intuition": (
            r"Brownian motion is so jagged that over a tiny tick $dt$, its typical wiggle scales as $\sqrt{dt}$ rather than $dt$. "
            r"Squaring that wiggle produces $(dW_t)^2 = dt$ — tiny oscillations add up deterministically over time instead of vanishing! "
            r"Itô's Lemma simply adds this second-derivative $\frac{1}{2} f''(W_t)\,dt$ correction to the ordinary chain rule, "
            r"which explains why log-normal stock models need a $-\frac{1}{2}\sigma^2$ drift adjustment and yields the Black-Scholes-Merton PDE."
        ),
        "walkthrough_title": "Why Itô's Lemma Needs the +dt Correction on W_t^2",
        "walkthrough": [
            r"Apply Itô's Lemma to $f(W_t) = W_t^2$, where $f'(x) = 2x$ and $f''(x) = 2$.",
            r"The differential is $d(W_t^2) = 2W_t\,dW_t + \frac{1}{2}(2)(dW_t)^2 = 2W_t\,dW_t + dt$.",
            r"Integrate from $0$ to $t = 0.25$: $W_{0.25}^2 = 2\int_0^{0.25} W_s\,dW_s + 0.25$.",
            r"Taking expectations kills the martingale integral, leaving $\mathbb{E}[W_{0.25}^2] = 0.25$ — whereas ordinary calculus would falsely predict $0$.",
        ],
        "pitfall": (
            r"Applying ordinary calculus rules to stochastic integrals creates arbitrage and wrong hedge ratios. "
            r"If you omit the $-\frac{1}{2}\sigma^2 t$ Itô correction in Geometric Brownian Motion ($\sigma = 0.40, t = 1$), "
            r"your median terminal price forecast will be inflated by $\exp(0.08) \approx 8.3$ percent."
        ),
    },
    "17.2": {
        "intuition": (
            r"Derivatives are priced by replication, not by forecasting whether the stock will go up or down. "
            r"If a dynamic portfolio of stock and cash matches the option payoff in every future state, the no-arbitrage price today must equal the portfolio's setup cost — "
            r"completely independent of investors' risk preferences! "
            r"Numeraire invariance generalizes this: changing your measuring unit (cash, zero-coupon bond, or the stock itself) shifts the probability measure while leaving today's price ratios untouched."
        ),
        "walkthrough_title": "One-Step Binomial Replication vs. Risk-Neutral Pricing",
        "walkthrough": [
            r"Assume $r = 0$, $S_0 = 100$, and next-step stock is $S_u = 120$ or $S_d = 80$. Value a call struck at $K = 100$ ($C_u = 20, C_d = 0$).",
            r"Solve for hedge shares $\Delta = \frac{C_u - C_d}{S_u - S_d} = \frac{20 - 0}{120 - 80} = 0.50$, and cash position $B = C_d - \Delta S_d = 0 - 0.5(80) = -40$.",
            r"Verify both outcomes: up state gives $0.5(120) - 40 = 20$, down state gives $0.5(80) - 40 = 0$; setup cost today is $0.5(100) - 40 = 10$.",
            r"Check with risk-neutral probability $q = \frac{100 - 80}{120 - 80} = 0.5$: $\mathbb{E}^{\mathbb{Q}}[C_1] = 0.5(20) + 0.5(0) = 10$, regardless of true physical probabilities.",
        ],
        "pitfall": (
            r"Using the real-world physical probability $p$ (say $p = 0.70$) inside expected discounted payoffs prices the option at $0.70(20) = 14$ instead of $10$, "
            r"allowing anyone to sell the option for $14$, buy the replicating portfolio for $10$, and pocket $4$ risk-free."
        ),
    },
    "18.1": {
        "intuition": (
            r"Real pricing models rarely have closed-form solutions, so engineers turn equations into iterative loops and grids. "
            r"Newton-Raphson uses local slope (vega) to invert Black-Scholes prices into implied volatility in just a few steps; "
            r"RK4 and Milstein sharpen time-stepping of ODEs and SDEs; Crank-Nicolson averages present and future time slices for second-order PDE accuracy; "
            r"and Monte Carlo averages random paths with error shrinking as $1/\sqrt{N}$."
        ),
        "walkthrough_title": "One Newton-Raphson Implied Volatility Update",
        "walkthrough": [
            r"Suppose a call trades in the market at $C_{\mathrm{mkt}} = 9.16$, and our initial volatility guess is $\sigma_0 = 0.20$.",
            r"Evaluate Black-Scholes at $\sigma_0 = 0.20$: model price $C(0.20) = 8.40$ and option vega $\mathcal{V}(0.20) = \partial C / \partial \sigma = 38.0$.",
            r"Compute the Newton step $\Delta \sigma = -\frac{C(0.20) - C_{\mathrm{mkt}}}{\mathcal{V}(0.20)} = -\frac{8.40 - 9.16}{38.0} = +0.02$.",
            r"Update $\sigma_1 = 0.20 + 0.02 = 0.22$ ($22$ percent implied volatility), typically accurate to several decimal places after 2–3 iterations.",
        ],
        "pitfall": (
            r"Deep out-of-the-money options have near-zero vega ($\mathcal{V} \approx 10^{-10}$), causing Newton-Raphson to divide by nearly zero and jump to negative or infinite volatility. "
            r"Production solvers bracket the root first and fall back to bisection or Brent's method whenever Newton steps leave the bracket."
        ),
    },
    "18.2": {
        "intuition": (
            r"Why does an explicit PDE finite-difference grid suddenly explode into jagged spikes when you nudge $\Delta t$ slightly higher? "
            r"Von Neumann analysis decomposes the grid error into spatial Fourier waves $e^{i k j \Delta x}$ and tracks each wave's single-step multiplier $G(\theta)$. "
            r"If even the fastest-oscillating checkerboard wave ($\theta = \pi$) has $|G(\pi)| > 1$, tiny floating-point roundoff doubles over and over until the grid overflows."
        ),
        "walkthrough_title": "Checkerboard Mode Blow-Up at Courant Number r = 0.6",
        "walkthrough": [
            r"For explicit FTCS on the heat equation $u_t = \alpha u_{xx}$, the amplification factor is $G(\theta) = 1 - 4 r \sin^2(\theta/2)$ where $r = \alpha \Delta t / \Delta x^2$.",
            r"Test the highest-frequency Nyquist mode $\theta = \pi$ ($\sin(\pi/2) = 1$) with $r = 0.6 > 0.5$: $G(\pi) = 1 - 4(0.6)(1) = -1.4$.",
            r"A tiny $10^{-6}$ checkerboard roundoff error grows after $20$ time steps to $(-1.4)^{20} \cdot 10^{-6} \approx +8.37 \times 10^{-4}$, and after $50$ steps to $\approx 310$.",
            r"Lowering $r$ to $0.4 \le 0.5$ gives $G(\pi) = 1 - 1.6 = -0.6$ ($|G| < 1$), damping every Fourier wave cleanly.",
        ],
        "pitfall": (
            r"Even unconditionally stable Crank-Nicolson ($|G(\theta)| \le 1$ for all $r$) suffers spurious oscillations at sharp payoff kinks (like digital options) when $r$ is huge, "
            r"because $G(\pi) \to -1$ instead of $0$; use a few Rannacher implicit Euler half-steps first to damp high frequencies."
        ),
    },
    "19.1": {
        "intuition": (
            r"Self-attention is a soft, differentiable database lookup: each token broadcasts a Query vector, compares it against every Key vector via dot products, "
            r"turns those similarity scores into attention weights via softmax, and mixes the corresponding Value vectors. "
            r"Scaling by $1/\sqrt{d_k}$ keeps those dot products from growing so large that softmax saturates into zero gradients. "
            r"Residual connections act as gradient highways, RMSNorm stabilizes activation scale without subtracting means, and FlashAttention tiles SRAM blocks so exact attention never materializes the full $N \times N$ matrix in slow HBM."
        ),
        "walkthrough_title": "2-Token Scaled Dot-Product Attention by Hand",
        "walkthrough": [
            r"Let $d_k = 4$ (scale factor $1/\sqrt{4} = 0.5$), query $q_1 = (2, 0, 2, 0)$, keys $k_1 = (1, 0, 1, 0)$ and $k_2 = (0, 1, 0, 1)$, and values $v_1 = (10, 0), v_2 = (0, 20)$.",
            r"Compute raw dot products $q_1 \cdot k_1 = 4$ and $q_1 \cdot k_2 = 0$, then scale by $0.5$ to obtain logits $(2, 0)$.",
            r"Apply softmax: $w_1 = \frac{e^2}{e^2 + 1} \approx \frac{7.389}{8.389} \approx 0.8808$ and $w_2 = 1 - w_1 \approx 0.1192$.",
            r"Blend the values: $\mathrm{Attn}(q_1) = 0.8808(10, 0) + 0.1192(0, 20) = (8.808, 2.384)$.",
        ],
        "pitfall": (
            r"Omitting the $1/\sqrt{d_k}$ scaling when $d_k = 128$ inflates dot-product variance by $128\times$ ($\mathrm{std} \approx 11.3$), "
            r"pushing softmax weights toward $(1, 0, \dots, 0)$ where the Jacobian $p_i(\delta_{ij} - p_j)$ vanishes and training stalls."
        ),
    },
    "19.2": {
        "intuition": (
            r"Deep networks live or die by signal propagation: if each layer multiplies activation variance by $0.9$, signal vanishes by depth $50$; "
            r"if it multiplies by $1.1$, activations explode. "
            r"Variance-preserving initialization calibrates weight standard deviation to fan-in (and the $1/2$ factor for ReLU) so variance stays pinned near $1.0$ across depth. "
            r"Meanwhile, computing the exact Jacobian of attention with respect to scores explains why residual scaling $1/\sqrt{2L}$ and Pre-Norm architectures keep deep Transformers trainable."
        ),
        "walkthrough_title": "He vs. Xavier Weight Variance at Width 512",
        "walkthrough": [
            r"Consider a dense layer $y = \mathrm{ReLU}(W x)$ with $d_{\mathrm{in}} = 512$ independent inputs of unit variance ($\mathbb{E}[x_j^2] = 1$) and $W_{ij} \sim \mathcal{N}(0, \sigma_w^2)$.",
            r"Before ReLU, pre-activations have variance $\mathrm{Var}(z_i) = d_{\mathrm{in}} \sigma_w^2 = 512 \sigma_w^2$.",
            r"ReLU zeroes the negative half of a symmetric Gaussian, cutting output variance in half: $\mathrm{Var}(y_i) = \frac{1}{2}(512)\sigma_w^2 = 256 \sigma_w^2$.",
            r"Setting $\mathrm{Var}(y_i) = 1$ gives He init $\sigma_w = \sqrt{2/512} = 1/16 = 0.0625$; using Xavier ($\sigma_w^2 = 1/512$) through $30$ ReLU layers shrinks variance by $(1/2)^{30} \approx 9.3 \times 10^{-10}$.",
        ],
        "pitfall": (
            r"Adding $L$ residual blocks $x_{l+1} = x_l + F(x_l)$ without normalization or $1/\sqrt{L}$ branch scaling makes activation variance grow linearly as $1 + L$, "
            r"forcing Post-Norm Transformers to rely on fragile learning-rate warmup while Pre-Norm trains smoothly."
        ),
    },
    "20.1": {
        "intuition": (
            r"Sequential decision making boils down to balancing immediate reward against future value. "
            r"Bellman's operator is a $\gamma$-contraction: repeatedly applying one-step lookahead pulls any value guess monotonically closer to the unique optimal value $V^*$. "
            r"When action spaces are huge or continuous, policy gradients nudge probabilities of better-than-average trajectories upward (with PPO clipping to prevent destructive updates), "
            r"while Almgren-Chriss optimal execution trades off price-impact cost against market-risk variance along a deterministic liquidation curve."
        ),
        "walkthrough_title": "Bellman Value Iteration on a 2-State Contraction Loop",
        "walkthrough": [
            r"Take 2 states with discount $\gamma = 0.5$, rewards $r(1) = 4, r(2) = 0$, and deterministic cycle $1 \to 2 \to 1$. Start with $V^{(0)} = (0, 0)$.",
            r"Apply $V^{(k+1)}(1) = 4 + 0.5 V^{(k)}(2)$ and $V^{(k+1)}(2) = 0 + 0.5 V^{(k)}(1)$: iteration 1 gives $(4, 0)$, iteration 2 gives $(4, 2)$, iteration 3 gives $(5, 2)$.",
            r"Solve the exact fixed point $V^*(1) = 4 + 0.5(0.5 V^*(1)) \implies 0.75 V^*(1) = 4$, so $V^* = (16/3, 8/3) \approx (5.333, 2.667)$.",
            r"Notice the error after 3 steps is $\|V^{(3)} - V^*\|_\infty = \frac{2}{3} = (0.5)^3 \|V^{(0)} - V^*\|_\infty$, confirming exact $\gamma$-contraction.",
        ],
        "pitfall": (
            r"Combining off-policy bootstrapping (Q-learning), function approximation (neural nets), and continuous experience replay — the deadly triad — breaks contraction guarantees "
            r"and can cause Q-values to diverge to infinity unless stabilized by target networks or Double-Q clipping."
        ),
    },
    "20.2": {
        "intuition": (
            r"The Hamilton-Jacobi-Bellman (HJB) equation is the continuous-time limit of Bellman's principle: at every instant $dt$, "
            r"you choose the control $u_t$ that minimizes instantaneous running cost plus the expected infinitesimal drift of your future value function $V$. "
            r"Because it reduces an infinite-horizon optimization over entire control paths to a single local PDE, "
            r"a verification theorem proves that any smooth solution to HJB automatically gives both the global minimum cost and the optimal feedback law."
        ),
        "walkthrough_title": "Solving a Linear-Quadratic HJB Equation Explicitly",
        "walkthrough": [
            r"Minimize $\int_0^\infty (x_t^2 + u_t^2)\,dt$ subject to $\dot{x}_t = u_t$ starting from $x_0 = 3$.",
            r"Try quadratic ansatz $V(x) = c x^2$ ($V'(x) = 2cx$). The HJB equation reads $0 = \min_u [x^2 + u^2 + 2cx u]$.",
            r"Differentiate wrt $u$ to get $2u + 2cx = 0 \implies u^* = -cx$; plugging back yields $(1 - c^2)x^2 = 0$, so $c = 1$ (since $V \ge 0$).",
            r"Thus $V(x) = x^2$ and $u^*(x) = -x$, giving trajectory $x_t = 3 e^{-t}$ and total cost $\int_0^\infty (9e^{-2t} + 9e^{-2t})\,dt = 9 = V(3)$.",
        ],
        "pitfall": (
            r"Solving HJB produces multiple algebraic roots (here $c = \pm 1$), and picking the negative root or ignoring boundary/transversality conditions ($\lim_{t\to\infty} \mathbb{E}[V(x_t)] = 0$) "
            r"can validate an unstable policy that blows the state up to infinity."
        ),
    },
    "21.1": {
        "intuition": (
            r"Black-Scholes assumes constant volatility and smooth Gaussian moves, so it cannot explain market crashes or implied-volatility smiles. "
            r"Merton jump-diffusion adds Poisson shocks while subtracting a drift compensator so discounted prices remain fair martingales; "
            r"Heston lets variance itself wander randomly via a mean-reverting square-root process; "
            r"Dupire fits an exact deterministic surface $\sigma_{\mathrm{loc}}(K, T)$ to all quoted option prices; and short-rate models evolve the entire yield curve consistently."
        ),
        "walkthrough_title": "Checking the Heston Feller Positivity Condition",
        "walkthrough": [
            r"In Heston's variance SDE $dv_t = \kappa(\theta - v_t)\,dt + \sigma_v \sqrt{v_t}\,dW_t^v$, take $\kappa = 2.0$, long-run variance $\theta = 0.04$ ($20$ percent vol), and vol-of-vol $\sigma_v = 0.50$.",
            r"Evaluate the Feller condition $2\kappa\theta > \sigma_v^2$: here $2(2.0)(0.04) = 0.16$, while $\sigma_v^2 = 0.25$.",
            r"Since $0.16 < 0.25$, Feller fails: variance $v_t$ hits zero repeatedly, creating numerical bias in naive Euler discretizations.",
            r"Raising mean-reversion speed to $\kappa = 3.5$ gives $2(3.5)(0.04) = 0.28 > 0.25$, ensuring $v_t > 0$ almost surely.",
        ],
        "pitfall": (
            r"In empirical equity option calibration, fitted $\sigma_v$ is almost always large enough that $2\kappa\theta < \sigma_v^2$! "
            r"If you run naive Euler-Maruyama on $v_t$ without full truncation or Milstein/QE schemes, $\sqrt{v_t}$ crashes on negative $v_t$."
        ),
    },
    "21.2": {
        "intuition": (
            r"Itô's Lemma requires smooth functions, yet option payoffs like $(S_T - K)^+$ have a sharp corner at the strike $K$. "
            r"Tanaka's formula bridges that gap by replacing the missing second derivative at the kink with a Dirac spike — the local time $L_t^K$ measuring how intensely the price lingers at $K$. "
            r"Integrating that spike against the Forward Fokker-Planck density turns call prices across strikes and maturities into Dupire's famous local-volatility formula."
        ),
        "walkthrough_title": "Local Time at Zero via Smooth Corner Approximation",
        "walkthrough": [
            r"Approximate $|x|$ by the smooth hyperbola $|x|_\epsilon = \sqrt{x^2 + \epsilon^2}$ with $\epsilon = 0.01$, whose second derivative is $\epsilon^2 (x^2 + \epsilon^2)^{-3/2}$.",
            r"At $x = 0$, the curvature peaks at $1/\epsilon = 100$, while away from $0$ it vanishes; its total integral over $\mathbb{R}$ equals $2$ for every $\epsilon > 0$.",
            r"By Tanaka's formula, $d|W_t| = \mathrm{sgn}(W_t)\,dW_t + dL_t^0$, where the martingale term has mean $0$.",
            r"At $t = 1$, $\mathbb{E}[L_1^0] = \mathbb{E}[|W_1|] = \sqrt{2/\pi} \approx 0.7979$, matching the limiting integral $\int_0^1 \frac{1}{\sqrt{2\pi s}}\,ds = \sqrt{2/\pi}$.",
        ],
        "pitfall": (
            r"Differentiating noisy or sparse market option quotes directly in Dupire's formula $\sigma_{\mathrm{loc}}^2 = \frac{2\partial_T C}{K^2 \partial_{KK} C}$ "
            r"produces negative local variances whenever calendar spreads ($\partial_T C < 0$) or butterfly spreads ($\partial_{KK} C < 0$) violate static arbitrage bounds."
        ),
    },
    "23.1": {
        "intuition": (
            r"Divisibility and the Euclidean algorithm form the arithmetic backbone of cryptography and discrete math. "
            r"Each division step replaces a big pair $(a, b)$ with a smaller pair $(b, a \bmod b)$ that shares the exact same common divisors, "
            r"shrinking numbers exponentially fast without ever factoring them. "
            r"Running those remainder equations in reverse yields Bézout's identity $ax + by = \gcd(a, b)$, which directly constructs modular inverses."
        ),
        "walkthrough_title": "Extended Euclidean Algorithm & Bezout Coefficients",
        "walkthrough": [
            r"Find $\gcd(252, 105)$ and integers $x, y$ with $252x + 105y = \gcd(252, 105)$.",
            r"Divide forward: $252 = 2(105) + 42$, then $105 = 2(42) + 21$, then $42 = 2(21) + 0$, so $\gcd = 21$.",
            r"Back-substitute from the second-to-last step: $21 = 105 - 2(42)$.",
            r"Replace $42 = 252 - 2(105)$: $21 = 105 - 2(252 - 2\cdot 105) = -2(252) + 5(105)$; check $-504 + 525 = 21$.",
        ],
        "pitfall": (
            r"Assuming $a$ always has a modular inverse modulo $m$ is false whenever $\gcd(a, m) > 1$. "
            r"For example, $4x \equiv 1 \pmod{10}$ has no integer solution because $4x - 10y$ is always even and can never equal $1$."
        ),
    },
    "23.2": {
        "intuition": (
            r"Modular arithmetic wraps the infinite integer line onto a finite clock of size $n$. "
            r"Euler-Fermat guarantees that raising any coprime number to the totient power $\phi(n)$ returns cleanly to $1$, "
            r"the Chinese Remainder Theorem splits composite clocks into independent prime-power gears, "
            r"RSA locks messages using the asymmetry between fast exponentiation and hard factoring, and elliptic curves turn points on cubic curves into even smaller, stronger cryptographic groups."
        ),
        "walkthrough_title": "Complete Toy RSA Keygen, Encryption, and Decryption",
        "walkthrough": [
            r"Pick primes $p = 5, q = 11$, giving modulus $n = 55$ and totient $\phi(55) = 4 \cdot 10 = 40$.",
            r"Choose public exponent $e = 3$ ($\gcd(3, 40) = 1$) and invert $3d \equiv 1 \pmod{40}$ to get private key $d = 27$ ($3 \cdot 27 = 81 \equiv 1$).",
            r"Encrypt message $m = 7$: $c = 7^3 \bmod 55 = 343 \bmod 55 = 13$ (since $6 \cdot 55 = 330$).",
            r"Decrypt via repeated squaring mod $55$: $13^2 \equiv 4, 13^4 \equiv 16, 13^8 \equiv 36, 13^{16} \equiv 31$, so $13^{27} \equiv 31 \cdot 36 \cdot 4 \cdot 13 \equiv 16 \cdot 4 \cdot 13 \equiv 9 \cdot 13 \equiv 7 \pmod{55}$.",
        ],
        "pitfall": (
            r"Reducing exponents modulo $n$ instead of modulo $\phi(n)$ breaks every modular power identity. "
            r"Even worse, textbook RSA without randomized padding is deterministic and multiplicative ($E(m_1)E(m_2) = E(m_1 m_2)$), allowing chosen-ciphertext attacks."
        ),
    },
    "24.1": {
        "intuition": (
            r"A group distills the pure essence of reversible symmetry: you can combine moves, there is a do-nothing move, and every move can be undone. "
            r"Any subgroup $H$ slices the full group $G$ into identical, non-overlapping shifts called cosets, "
            r"and because every coset has the exact same size as $H$, Lagrange's theorem forces $|H|$ to divide $|G|$."
        ),
        "walkthrough_title": "Cosets and Non-Normality in the Permutation Group S_3",
        "walkthrough": [
            r"Let $G = S_3$ (all $6$ permutations of $\{1, 2, 3\}$) and subgroup $H = \{e, (1\,2)\}$ of order $2$.",
            r"Form left cosets: $eH = \{e, (1\,2)\}$, $(1\,3)H = \{(1\,3), (1\,2\,3)\}$, and $(2\,3)H = \{(2\,3), (1\,3\,2)\}$ (using right-to-left composition).",
            r"These $3$ disjoint cosets of size $2$ partition $S_3$ cleanly, illustrating Lagrange's formula $6 = 3 \times 2$.",
            r"Compute the right coset $H(1\,3) = \{(1\,3), (1\,3\,2)\} \neq (1\,3)H$: $H$ is not normal, so $G/H$ is not a group.",
        ],
        "pitfall": (
            r"The converse of Lagrange's theorem is false: if $d$ divides $|G|$, $G$ need not contain a subgroup of order $d$. "
            r"The alternating group $A_4$ has order $12$, yet it has no subgroup of order $6$."
        ),
    },
    "24.2": {
        "intuition": (
            r"Groups come alive when they act on objects—shuffling vertices, permuting roots, or rotating space—splitting every set into orbits whose sizes match the index of stabilizers. "
            r"Rings add a second operation (multiplication) alongside addition, fields allow division by every nonzero element (including finite fields $\mathbb{F}_{p^n}$ used in Reed-Solomon codes and AES), "
            r"and Galois theory translates impenetrable field extensions into finite symmetry groups of polynomial roots."
        ),
        "walkthrough_title": "Building the 4-Element Finite Field GF(4) Explicitly",
        "walkthrough": [
            r"Take $p(x) = x^2 + x + 1$ over $\mathbb{F}_2$; test $p(0) = 1 \neq 0$ and $p(1) = 1 + 1 + 1 = 1 \neq 0$, so $p(x)$ is irreducible.",
            r"Adjoin a root $\alpha$ satisfying $\alpha^2 = -\alpha - 1 = \alpha + 1$ (since $-1 \equiv +1 \pmod 2$).",
            r"List the four elements of $\mathbb{F}_4 = \{0, 1, \alpha, \alpha + 1\}$ and multiply $\alpha(\alpha + 1) = \alpha^2 + \alpha = (\alpha + 1) + \alpha = 1$.",
            r"Thus $\alpha^{-1} = \alpha + 1$, and the Frobenius map $\sigma(u) = u^2$ swaps $\alpha \leftrightarrow \alpha + 1$, generating $\mathrm{Gal}(\mathbb{F}_4 / \mathbb{F}_2) \cong \mathbb{Z}/2\mathbb{Z}$.",
        ],
        "pitfall": (
            r"Working in $\mathbb{Z}/n\mathbb{Z}$ for composite $n$ does NOT give a field! "
            r"In $\mathbb{Z}/4\mathbb{Z}$, $2 \cdot 2 \equiv 0 \pmod 4$, so $2$ is a zero divisor with no inverse; $\mathbb{F}_4$ must be built as $\mathbb{F}_2[x]/(x^2+x+1)$ instead."
        ),
    },
    "25.1": {
        "intuition": (
            r"Propositional and predicate logic formalize valid deduction without ambiguity, while graphs strip networks down to nodes and links. "
            r"Trees are minimally connected networks with zero cycles ($E = V - 1$), Eulerian tours walk every edge once precisely when every node has even degree, "
            r"and planar graphs obey Euler's invariant $V - E + F = 2$, which places an ironclad ceiling on how many edges can lie flat without crossings."
        ),
        "walkthrough_title": "Proving K_5 Is Non-Planar via Euler's Formula",
        "walkthrough": [
            r"The complete graph $K_5$ has $V = 5$ vertices and $E = \binom{5}{2} = 10$ edges.",
            r"In any simple connected planar drawing with $V \ge 3$, every face boundary has at least $3$ edges, so counting face sides gives $3F \le 2E$, or $F \le \frac{2}{3}E$.",
            r"Substitute into Euler's formula $V - E + F = 2$: $2 \le V - E + \frac{2}{3}E = V - \frac{1}{3}E$, forcing $E \le 3V - 6$.",
            r"Plug in $V = 5$: any planar graph on $5$ vertices has at most $3(5) - 6 = 9$ edges; since $10 > 9$, $K_5$ cannot be drawn without crossings.",
        ],
        "pitfall": (
            r"Confusing Eulerian tours (visit every edge once, easy degree check) with Hamiltonian cycles (visit every vertex once, NP-complete) is a classic modeling blunder. "
            r"The Petersen graph has uniform degree $3$ (neither Eulerian nor Hamiltonian), while $K_{3,3}$ is Hamiltonian yet non-planar."
        ),
    },
    "25.2": {
        "intuition": (
            r"Spectral graph theory turns a network into its Laplacian matrix $L = D - A$: its eigenvalues measure connectivity bottlenecks, diffusion speed, and spanning-tree counts. "
            r"Max-Flow Min-Cut duality states that the maximum throughput from source to sink equals the capacity of the tightest bottleneck cut separating them, "
            r"while Ramsey theory proves that complete disorder is impossible: any sufficiently large graph must contain either a large clique or a large independent set."
        ),
        "walkthrough_title": "Spectral Connectivity and Spanning Trees of a 4-Cycle",
        "walkthrough": [
            r"Take the 4-cycle $C_4$ ($1-2-3-4-1$): each vertex has degree $2$, so $L = 2I - A$.",
            r"The adjacency matrix $A$ of $C_4$ has eigenvalues $2\cos(2\pi k/4) \in \{2, 0, -2, 0\}$ for $k = 0, 1, 2, 3$.",
            r"Hence the Laplacian eigenvalues are $\lambda_1 = 0, \lambda_2 = 2, \lambda_3 = 2, \lambda_4 = 4$; algebraic connectivity $\lambda_2 = 2 > 0$ proves $C_4$ is connected.",
            r"Apply Kirchhoff's Matrix-Tree Theorem: $\tau(C_4) = \frac{1}{4}\lambda_2 \lambda_3 \lambda_4 = \frac{1}{4}(2)(2)(4) = 4$, matching the $4$ ways to delete one edge.",
        ],
        "pitfall": (
            r"Beware that $L = D - A$ always has smallest eigenvalue $\lambda_1 = 0$ corresponding to the constant vector $\mathbf{1}$; "
            r"the multiplicity of $0$ equals the number of connected components, so connectivity is measured by $\lambda_2$ (the Fiedler value), never $\lambda_1$."
        ),
    },
    "26.1": {
        "intuition": (
            r"Metric spaces abstract distance so continuity, convergence, and geometry work on functions, matrices, and probability measures just as well as on $\mathbb{R}^n$. "
            r"Completeness guarantees Cauchy sequences never fall into missing holes, compactness guarantees continuous functions always attain their extrema, "
            r"and Banach's contraction mapping theorem proves that any map strictly shrinking all distances has a unique fixed point found by simple iteration."
        ),
        "walkthrough_title": "Banach Fixed-Point Iteration for sqrt(2 + x) = x",
        "walkthrough": [
            r"Define $g(x) = \sqrt{2 + x}$ on the complete closed interval $X = [1, 3]$; notice $g(1) = \sqrt{3} \approx 1.732$ and $g(3) = \sqrt{5} \approx 2.236$, so $g(X) \subset X$.",
            r"Bound the contraction constant: $|g'(x)| = \frac{1}{2\sqrt{2+x}} \le \frac{1}{2\sqrt{3}} \approx 0.2887 = k < 1$ on $[1, 3]$.",
            r"Iterate from $x_0 = 1$: $x_1 = \sqrt{3} \approx 1.7321$, $x_2 = \sqrt{3.7321} \approx 1.9319$, $x_3 = \sqrt{3.9319} \approx 1.9829$.",
            r"Error drops by more than $3.4\times$ per step, converging rapidly to the unique fixed point $x^* = 2$.",
        ],
        "pitfall": (
            r"Having $|g(x) - g(y)| < |x - y|$ without a uniform constant $k < 1$ (or on a non-compact domain) does NOT guarantee a fixed point! "
            r"On $[1, \infty)$, $g(x) = x + 1/x$ satisfies $|g'(x)| = 1 - 1/x^2 < 1$ everywhere, yet $g(x) > x$ has no fixed point at all."
        ),
    },
    "26.2": {
        "intuition": (
            r"Riemann integration slices the domain and fails on jagged limits; Lebesgue integration slices the range instead, making limit theorems ($L^p$ completeness) effortless. "
            r"Banach spaces add norm completeness, while Hilbert spaces add an inner product so angles, perpendicular projections, and orthogonal Fourier bases work in infinite dimensions — "
            r"and the spectral theorem decomposes self-adjoint operators along orthogonal eigenspaces."
        ),
        "walkthrough_title": "Orthogonal Hilbert Projection of x^2 onto Linear Polynomials",
        "walkthrough": [
            r"Work in $L^2([-1, 1])$ with inner product $\langle f, g \rangle = \int_{-1}^{1} f(x)g(x)\,dx$, and subspace $V = \mathrm{span}\{1, x\}$.",
            r"Check orthogonality of basis $\{1, x\}$: $\langle 1, x \rangle = \int_{-1}^{1} x\,dx = 0$, with squared norms $\langle 1, 1 \rangle = 2$ and $\langle x, x \rangle = 2/3$.",
            r"Project $f(x) = x^2$ onto $V$: $c_0 = \frac{\langle x^2, 1\rangle}{\langle 1, 1\rangle} = \frac{2/3}{2} = \frac{1}{3}$, and $c_1 = \frac{\langle x^2, x\rangle}{\langle x, x\rangle} = \frac{0}{2/3} = 0$.",
            r"The unique best $L^2$ linear approximation is $\hat{f}(x) = \frac{1}{3}$; check orthogonality $\int_{-1}^1 (x^2 - \frac{1}{3})\cdot 1\,dx = \frac{2}{3} - \frac{2}{3} = 0$.",
        ],
        "pitfall": (
            r"Unlike $\mathbb{R}^n$, bounded closed sets in infinite-dimensional Hilbert spaces are NOT compact, and unbounded operators like differentiation $d/dx$ fail to be continuous. "
            r"The orthonormal sequence $e_n(x) = \sin(n\pi x)$ has $\|e_n\|_2 = 1/\sqrt{2}$ and $\|e_n - e_m\|_2 = 1$ for $n \neq m$, so it contains no convergent subsequence."
        ),
    },
    "27.1": {
        "intuition": (
            r"Complex differentiability is far stricter than real differentiability: the limit $(f(z+h)-f(z))/h$ must match regardless of which 2D direction $h$ approaches zero from. "
            r"Matching horizontal and vertical limits yields the Cauchy-Riemann equations ($u_x = v_y, u_y = -v_x$), "
            r"which force the real and imaginary parts to be orthogonal harmonic twins satisfying Laplace's equation $\Delta u = \Delta v = 0$."
        ),
        "walkthrough_title": "Testing Cauchy-Riemann on z^2 vs. Complex Conjugate",
        "walkthrough": [
            r"Write $f(z) = z^2 = (x^2 - y^2) + i(2xy)$, so $u = x^2 - y^2$ and $v = 2xy$.",
            r"Check Cauchy-Riemann: $u_x = 2x = v_y$ and $u_y = -2y = -v_x$ everywhere, so $z^2$ is entire (holomorphic on all of $\mathbb{C}$).",
            r"Verify harmonicity: $u_{xx} + u_{yy} = 2 + (-2) = 0$ and $v_{xx} + v_{yy} = 0 + 0 = 0$.",
            r"Now test $g(z) = \bar{z} = x - iy$: $u_x = 1$ while $v_y = -1 \neq 1$, proving $\bar{z}$ is real-smooth yet nowhere holomorphic.",
        ],
        "pitfall": (
            r"Satisfying Cauchy-Riemann at a single point does not guarantee holomorphicity unless partials are continuous in an open neighborhood. "
            r"Also, a real-valued function $f(z) = |z|^2 = x^2 + y^2$ has Cauchy-Riemann holding at $(0, 0)$ only, and is holomorphic nowhere."
        ),
    },
    "27.2": {
        "intuition": (
            r"Holomorphic functions are astonishingly rigid: knowing values on a closed loop fixes every value and derivative inside via Cauchy's Integral Formula. "
            r"When isolated singularities sit inside a loop, Laurent series separate regular terms from $1/(z - z_0)$ poles, "
            r"and the Residue Theorem turns nasty real integrals and inverse Laplace/characteristic transforms into simple algebraic residue sums — "
            r"while conformal maps reshape curved domains while preserving angles."
        ),
        "walkthrough_title": "Contour Integration via the Residue Theorem",
        "walkthrough": [
            r"Evaluate $I = \oint_{|z|=2} \frac{e^z}{z(z-1)}\,dz$ counterclockwise around the circle of radius $2$.",
            r"Identify both simple poles $z = 0$ and $z = 1$; since $|0| < 2$ and $|1| < 2$, both lie strictly inside the contour.",
            r"Compute residues: $\mathrm{Res}_{z=0} = \lim_{z\to 0} \frac{e^z}{z-1} = \frac{1}{-1} = -1$, and $\mathrm{Res}_{z=1} = \lim_{z\to 1} \frac{e^z}{z} = e$.",
            r"Sum by the Residue Theorem: $I = 2\pi i (-1 + e) = 2\pi i (e - 1) \approx 10.80\,i$.",
        ],
        "pitfall": (
            r"Forgetting to check which poles lie inside vs. outside the contour, or misidentifying a pole's order, ruins residue calculations. "
            r"For a double pole like $e^{az}/(z-1)^2$, you must take the derivative $\frac{d}{dz}(e^{az})\big|_{z=1} = a e^a$, not just evaluate the numerator."
        ),
    },
    "28.1": {
        "intuition": (
            r"Point-set topology strips geometry down to pure continuity and open sets — telling apart connected, Hausdorff, and compact spaces without rulers. "
            r"Algebraic topology then probes global holes by lassoing spaces with loops: two loops are homotopic if one slides continuously into the other, "
            r"and collecting those loop classes forms the fundamental group $\pi_1(X)$, which detects obstacles a punctured plane cannot hide."
        ),
        "walkthrough_title": "Winding Number Detects Holes in the Punctured Plane",
        "walkthrough": [
            r"Compare $X_1 = \mathbb{R}^2 \setminus \{0\}$ with the sphere $S^2$, using the winding number $W(\gamma) = \frac{1}{2\pi i}\oint_\gamma \frac{dz}{z}$.",
            r"Trace a double loop around the origin: $\gamma(t) = 2 e^{i 4\pi t}$ for $t \in [0, 1]$, so $\gamma'(t) = 8\pi i e^{i 4\pi t}$.",
            r"Integrate: $W(\gamma) = \frac{1}{2\pi i} \int_0^1 \frac{8\pi i e^{i 4\pi t}}{2 e^{i 4\pi t}}\,dt = \int_0^1 2\,dt = 2 \neq 0$.",
            r"Because $W(\gamma) = 2$ is homotopy-invariant in $\pi_1(X_1) \cong \mathbb{Z}$, $\gamma$ cannot contract to a point, whereas on $S^2$ ($\pi_1 = \{0\}$) every loop slides over a pole and shrinks away.",
        ],
        "pitfall": (
            r"Two spaces can share the exact same fundamental group $\pi_1$ while having completely different higher-dimensional holes! "
            r"For instance, $\mathbb{R}^3$ and the $2$-sphere $S^2$ both have trivial $\pi_1 = \{0\}$, yet $S^2$ encloses a 2D cavity ($\pi_2(S^2) \cong \mathbb{Z}$)."
        ),
    },
    "28.2": {
        "intuition": (
            r"Smooth manifolds let calculus run on curved worlds like spheres, configuration spaces, and probability manifolds by stitching flat local coordinate charts together. "
            r"Stokes' theorem unifies Green's, divergence, and classical Stokes into one crisp identity $\int_M d\omega = \int_{\partial M} \omega$, "
            r"curvature measures how parallel transport twists around tiny loops, and Matrix Lie groups link continuous curved symmetries to flat tangent Lie algebras via the matrix exponential."
        ),
        "walkthrough_title": "Matrix Exponential From Tangent Algebra so(2) to Group SO(2)",
        "walkthrough": [
            r"Let $J$ be the $2 \times 2$ $90^\circ$ rotation matrix with rows $(0, -1)$ and $(1, 0)$, so $J^2 = -I$ and $\theta J \in \mathfrak{so}(2)$ is skew-symmetric.",
            r"Sum the Taylor series $\exp(\theta J) = I + \theta J - \frac{\theta^2}{2!}I - \frac{\theta^3}{3!}J + \cdots = (\cos\theta)I + (\sin\theta)J$.",
            r"Evaluate at $\theta = \pi/3$: $\exp(\frac{\pi}{3}J) = \frac{1}{2}I + \frac{\sqrt{3}}{2}J$, whose rows are $(0.5, -0.8660)$ and $(0.8660, 0.5)$.",
            r"Verify group membership: determinant is $0.5^2 + (\sqrt{3}/2)^2 = 1$ and $R^T R = I$, mapping $(1, 0)^T$ cleanly to $(0.5, 0.8660)^T$.",
        ],
        "pitfall": (
            r"Never assume $\exp(A)\exp(B) = \exp(A + B)$ for non-commuting Lie algebra matrices! "
            r"In $\mathfrak{so}(3)$, rotating $90^\circ$ around $x$ then $y$ differs from rotating around $y$ then $x$, governed by the Baker-Campbell-Hausdorff commutator $\frac{1}{2}[A, B]$."
        ),
    },
    "29.1": {
        "intuition": (
            r"Three archetypal PDEs govern physics and finance: the Heat equation smooths sharp spikes exponentially fast forward in time (parabolic), "
            r"the Wave equation propagates disturbances at finite speed without damping (hyperbolic), and Laplace's equation averages every point to its neighbors at equilibrium (elliptic). "
            r"Green's functions act as impulse responses for linear sources, while weak solutions let equations remain meaningful even across kinks and shock fronts."
        ),
        "walkthrough_title": "Parabolic Smoothing of High-Frequency Modes in the Heat Equation",
        "walkthrough": [
            r"Solve $u_t = u_{xx}$ on $[0, \pi]$ with zero endpoints and initial heat profile $u(x, 0) = 4\sin(x) + 2\sin(3x)$.",
            r"Each Fourier mode $\sin(k x)$ decays as $e^{-k^2 t}$, giving exact solution $u(x, t) = 4 e^{-t}\sin(x) + 2 e^{-9t}\sin(3x)$.",
            r"Evaluate at $t = 0.25$: the $k = 1$ fundamental mode retains $e^{-0.25} \approx 0.7788$ of its height (amplitude $3.115$).",
            r"Meanwhile, the $k = 3$ ripple drops by $e^{-2.25} \approx 0.1054$ (to amplitude $0.211$) — illustrating why diffusion smooths jagged data instantly.",
        ],
        "pitfall": (
            r"Running the Heat equation backward in time ($t < 0$) amplifies high frequencies by $e^{+k^2 |t|}$ and is catastrophically ill-posed: "
            r"a microscopic $10^{-6}\sin(10x)$ perturbation explodes to $10^{-6} e^{25} \approx 7.2 \times 10^4$ by $t = -0.25$."
        ),
    },
    "29.2": {
        "intuition": (
            r"In multi-agent games, each player's best move depends on what everyone else is about to do. "
            r"Von Neumann's Minimax theorem proves that in two-player zero-sum games, mixed randomization closes the gap between best guaranteed floor and worst enforced ceiling into a single game value $v^*$. "
            r"More generally, Nash equilibria capture fixed points where no player wants to deviate unilaterally, connecting directly to linear programming duality and generative adversarial dynamics."
        ),
        "walkthrough_title": "Closing the Minimax Gap via Mixed Nash Equilibrium",
        "walkthrough": [
            r"Take row-player payoff matrix $M$ with rows $(3, 0)$ and $(1, 2)$ in a zero-sum game.",
            r"Pure strategies fail to match: row's maximin floor is $\max(\min(3,0), \min(1,2)) = 1$, while column's minimax ceiling is $\min(\max(3,1), \max(0,2)) = 2$.",
            r"Make row indifferent across column moves $q$ and $1-q$: $3q + 0(1-q) = 1q + 2(1-q) \implies 4q = 2$, so $q^* = 0.50$.",
            r"Make column indifferent across row moves $p$ and $1-p$: $3p + 1(1-p) = 0p + 2(1-p) \implies 4p = 1$, giving $p^* = 0.25$ and exact minimax value $v^* = 3(0.50) = 1.50$.",
        ],
        "pitfall": (
            r"In general-sum games, Nash equilibria can be collectively terrible (like Mutual Defect in Prisoner's Dilemma) and are not unique, "
            r"while naive gradient descent-ascent in zero-sum games (like Matching Pennies) orbits endlessly in circles instead of converging to $(0.5, 0.5)$."
        ),
    },
    "30.1": {
        "intuition": (
            r"Weak stationarity means a time series has constant mean and an autocovariance structure that depends only on lag, never on the calendar date. "
            r"Wold's theorem guarantees every purely nondeterministic stationary series is a weighted sum of past white-noise shocks, which parsimonious ARMA$(p, q)$ models approximate tightly. "
            r"When two non-stationary random walks drift together so a fixed linear combination stays mean-reverting, they are cointegrated — the statistical engine behind pairs trading."
        ),
        "walkthrough_title": "Unconditional Variance & Multi-Step Forecast of an AR(1)",
        "walkthrough": [
            r"Consider the AR(1) series $X_t = 0.8 X_{t-1} + \varepsilon_t$ with zero-mean white noise $\mathrm{Var}(\varepsilon_t) = \sigma^2 = 9$.",
            r"Because $|\phi| = 0.8 < 1$, it is weakly stationary with variance $\mathrm{Var}(X_t) = \frac{\sigma^2}{1 - \phi^2} = \frac{9}{1 - 0.64} = \frac{9}{0.36} = 25$ (std dev $5$).",
            r"Autocorrelations decay geometrically: $\rho(1) = 0.8$, $\rho(2) = 0.64$, $\rho(3) = 0.512$.",
            r"Given $X_t = 10$, the minimum-MSE 2-step forecast decays toward $0$: $\hat{X}_{t+2 \mid t} = 0.8^2(10) = 6.4$.",
        ],
        "pitfall": (
            r"Regressing two independent random walks ($I(1)$ series) against each other produces illusory $R^2 > 0.9$ and huge $t$-statistics — Granger-Newbold spurious regression. "
            r"Always test residuals for stationarity (cointegration) or work in differences before trusting correlation."
        ),
    },
    "30.2": {
        "intuition": (
            r"Financial volatility arrives in storms rather than steady drizzle: big shocks cluster together and slowly fade, which ARCH/GARCH models capture by feeding yesterday's squared surprise into today's variance. "
            r"Meanwhile, the Kalman filter tracks hidden states (like true signal, alpha, or position) through noisy measurements by alternating two steps: "
            r"predicting the next state with growing uncertainty, then blending the new observation weighted by the Kalman gain."
        ),
        "walkthrough_title": "One Recursive Scalar Kalman Filter Measurement Update",
        "walkthrough": [
            r"Suppose prior state estimate is $\hat{x}_{t \mid t-1} = 10.0$ with prior variance $P_{t \mid t-1} = 4.0$, and a sensor reads $z_t = 14.0$ with noise variance $R = 4.0$.",
            r"Compute the innovation (surprise): $y_t = z_t - \hat{x}_{t \mid t-1} = 14.0 - 10.0 = 4.0$.",
            r"Compute the Kalman gain: $K_t = \frac{P_{t \mid t-1}}{P_{t \mid t-1} + R} = \frac{4.0}{4.0 + 4.0} = 0.50$ (equal trust in prior and sensor).",
            r"Update mean and covariance: $\hat{x}_{t \mid t} = 10.0 + 0.50(4.0) = 12.0$, and $P_{t \mid t} = (1 - 0.50)(4.0) = 2.0$ — uncertainty halves.",
        ],
        "pitfall": (
            r"In GARCH$(1, 1)$ ($\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2$), forgetting the persistence constraint $\alpha + \beta < 1$ causes unconditional variance $\omega / (1 - \alpha - \beta)$ to explode, "
            r"while in Kalman filtering updating covariance with naive $(I - KH)P$ instead of the symmetric Joseph form can lose positive-definiteness under finite precision."
        ),
    },
}
