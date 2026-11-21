"""Chapter 0 — Absolute Foundations: Arithmetic, Exponents, Algebra & Proof Literacy.

Prepended to Volume I so a learner starting from complete scratch (fractions,
signed numbers, powers, logarithms, algebraic manipulation, and how to read and
write mathematical proofs) can progress smoothly all the way through Chapter 30.
"""
from enhancements import md_runs, para, display, sol, proof


def bullet(text):
    return {"type": "bullet", "runs": md_runs(text)}


def tier(title):
    return {"type": "tier", "title": title}


def intuition(text):
    return {"type": "intuition", "runs": md_runs(text)}


def walkthrough(title, steps):
    return {
        "type": "walkthrough",
        "title": title,
        "steps": [md_runs(s) for s in steps],
    }


def pitfall(text):
    return {"type": "pitfall", "runs": md_runs(text)}


def ex(num, title, q_text, sol_blocks):
    return [
        {"type": "example", "num": num, "title": title, "runs": []},
        {"type": "question", "label": "Question", "runs": md_runs(q_text)},
        *sol_blocks,
    ]


def prob(num, title, stmt_text, sol_text):
    return [
        {"type": "problem", "num": num, "title": title, "runs": md_runs(stmt_text)},
        sol(sol_text),
    ]


def make_chapter0():
    st = {
        "title": "Plain-English Symbol Decoder",
        "columns": ["Symbol / Term", "Plain-English Meaning", "Concrete Simple Example"],
        "rows": [
            [md_runs(c) for c in row]
            for row in [
                [r"$\forall x,\; \exists x$",
                 r"$\forall$ means 'for every single $x$'; $\exists$ means 'there is at least one $x$'.",
                 r"$\forall x \in \mathbb{R},\; x^{2} \geq 0$ (true for every real); $\exists x \in \mathbb{R},\; x^{2} = 9$ (true: $x = 3$)."],
                [r"$P \implies Q$ & $P \iff Q$",
                 r"$\implies$ means 'if $P$ holds, then $Q$ must follow'; $\iff$ ('iff') means both directions hold identically.",
                 r"$x = 3 \implies x^{2} = 9$ (one-way, since $(-3)^{2} = 9$ too), whereas $x + 1 = 4 \iff x = 3$."],
                [r"$a^{m/n}$ & $\log_{b}(y)$",
                 r"Fractional exponent means take the $n$-th root and raise to $m$; logarithm asks 'what power of $b$ gives $y$?'",
                 r"$8^{2/3} = (\sqrt[3]{8})^{2} = 2^{2} = 4$, and $\log_{2}(32) = 5$ because $2^{5} = 32$."],
                [r"$|x|$ (Absolute Value)",
                 r"Distance of $x$ from $0$ on the number line — always non-negative ($|x| \geq 0$).",
                 r"$|-7| = 7$, $|5| = 5$, and $|x - 3| < 2$ means '$x$ is within distance $2$ of $3$', i.e., $1 < x < 5$."],
            ]
        ],
    }

    s1 = {
        "num": "0.1",
        "title": "Signed Numbers, Fractions, Ratios & Order of Operations",
        "blocks": [
            intuition(
                r"Every higher branch of mathematics — calculus, linear algebra, probability, and machine learning — runs on one tiny engine: manipulating numbers and fractions cleanly without losing a sign. Picture numbers on an infinite horizontal ruler (the number line): adding $+3$ steps $3$ units right, adding $-3$ steps $3$ units left, and multiplying by $-1$ flips you to the exact mirror image across $0$ — which is why flipping twice returns you to positive: $(-1)(-1) = +1$."
            ),
            para(r"A fraction $\frac{a}{b}$ ($b \neq 0$) represents $a$ slices of a whole cut into $b$ equal pieces. You can only add or subtract fractions when their slice sizes (denominators) match, whereas multiplication multiplies straight across and division multiplies by the reciprocal:"),
            display(r"$\frac{a}{b} \pm \frac{c}{d} = \frac{ad \pm bc}{bd}, \qquad \frac{a}{b}\cdot\frac{c}{d} = \frac{ac}{bd}, \qquad \frac{a}{b} \div \frac{c}{d} = \frac{a}{b}\cdot\frac{d}{c}.$"),
            bullet(r"Order of Operations (PEMDAS / BODMAS): Always evaluate Parentheses first, then Exponents, then Multiplication & Division (left to right), and finally Addition & Subtraction (left to right)."),
            bullet(r"Distributive Law — The Most Used Law in Algebra: $a(b + c) = ab + ac$. Read left-to-right, it expands parentheses; read right-to-left, it factors out a common term!"),
            walkthrough(
                "Step-by-Step Walkthrough: Fractions, Signs & Order of Operations",
                [
                    r"Evaluate $\frac{2}{3} - \frac{5}{6} + \frac{1}{4}$: The least common denominator of $3, 6, 4$ is $12$. Rewrite each fraction in twelfths: $\frac{2}{3} = \frac{8}{12}$, $\frac{5}{6} = \frac{10}{12}$, $\frac{1}{4} = \frac{3}{12}$. Now combine numerators: $\frac{8 - 10 + 3}{12} = \frac{1}{12}$.",
                    r"Evaluate $20 - 3 \cdot (4 - 6)^{2} \div 2$: Inside parentheses first: $4 - 6 = -2$. Next the exponent: $(-2)^{2} = +4$. Next multiplication & division left-to-right: $3 \cdot 4 = 12$, then $12 \div 2 = 6$. Finally subtract: $20 - 6 = 14$.",
                    r"Divide compound fractions: $\frac{3/5}{9/10} = \frac{3}{5} \cdot \frac{10}{9} = \frac{30}{45} = \frac{2}{3}$ (or cancel early: $3$ with $9$ leaves $3$; $10$ with $5$ leaves $2$, giving $\frac{2}{3}$ immediately).",
                ],
            ),
            pitfall(
                r"NEVER cancel terms across a plus or minus sign! $\frac{x + 6}{6}$ is NOT $x + 1$ unless you divide BOTH terms: $\frac{x + 6}{6} = \frac{x}{6} + \frac{6}{6} = \frac{x}{6} + 1$. Likewise $-3^{2} = -(3^{2}) = -9$, whereas $(-3)^{2} = (-3)(-3) = +9$."
            ),
        ],
    }

    s2 = {
        "num": "0.2",
        "title": "Exponents, Radicals & Logarithms From First Principles",
        "blocks": [
            intuition(
                r"Exponents are just shorthand for repeated multiplication: $2^{4} = 2 \cdot 2 \cdot 2 \cdot 2 = 16$. Every single exponent rule comes from simply counting how many copies are multiplied! Why is $a^{0} = 1$? Because stepping down one power divides by $a$ ($2^{3}=8 \to 2^{2}=4 \to 2^{1}=2 \to 2^{0}=1 \to 2^{-1}=\frac{1}{2}$). And a logarithm $\log_{b}(y)$ simply runs the machine backward: it asks 'what exponent on base $b$ produces $y$?'"
            ),
            display(r"$a^{m}a^{n} = a^{m+n}, \qquad \frac{a^{m}}{a^{n}} = a^{m-n}, \qquad (a^{m})^{n} = a^{mn}, \qquad a^{-n} = \frac{1}{a^{n}}, \qquad a^{1/n} = \sqrt[n]{a}.$"),
            para(r"Because logarithms are exponents, they convert multiplication into addition, division into subtraction, and powers into front multipliers — which is why machine learning minimizes log-likelihoods instead of multiplying millions of tiny probabilities:"),
            display(r"$\log_{b}(xy) = \log_{b}x + \log_{b}y, \qquad \log_{b}\!\left(\frac{x}{y}\right) = \log_{b}x - \log_{b}y, \qquad \log_{b}(x^{r}) = r\log_{b}x, \qquad \log_{b}x = \frac{\ln x}{\ln b}.$"),
            walkthrough(
                "Step-by-Step Walkthrough: Powers, Fractional Roots & Logs",
                [
                    r"Simplify $\frac{16^{3/4} \cdot 2^{-1}}{4^{1/2}}$: Convert every base to $2$ using $16 = 2^{4}$ and $4 = 2^{2}$. Then $16^{3/4} = (2^{4})^{3/4} = 2^{3} = 8$, and $4^{1/2} = (2^{2})^{1/2} = 2^{1} = 2$. Combining exponents: $2^{3 + (-1) - 1} = 2^{1} = 2$.",
                    r"Solve $3^{2x - 1} = 27$: Recognize $27 = 3^{3}$. Since exponential functions with base $3 > 1$ are one-to-one, equate exponents: $2x - 1 = 3 \implies 2x = 4 \implies x = 2$.",
                    r"Evaluate $\log_{2}(8\sqrt{2})$: Write $8\sqrt{2} = 2^{3} \cdot 2^{1/2} = 2^{7/2}$. Asking 'what power of $2$ gives $2^{7/2}$?' immediately gives $\frac{7}{2} = 3.5$.",
                ],
            ),
            pitfall(
                r"Exponents and square roots do NOT distribute over addition! $(a + b)^{2} = a^{2} + 2ab + b^{2} \neq a^{2} + b^{2}$ (check $a=3, b=4$: $(3+4)^{2} = 49 \neq 9 + 16 = 25$), and $\sqrt{a^{2} + b^{2}} \neq a + b$ ($\sqrt{3^{2}+4^{2}} = 5 \neq 7$). Similarly, $\ln(a + b)$ CANNOT be split into $\ln a + \ln b$."
            ),
        ],
    }

    s3 = {
        "num": "0.3",
        "title": "Algebraic Factoring, Equations, Completing the Square & Inequalities",
        "blocks": [
            intuition(
                r"Think of an equation $L = R$ as a balanced two-pan scale: whatever operation you apply to the left pan, you MUST apply identically to the right pan to keep balance. Factoring turns a sum like $x^{2} - 5x + 6$ into a product $(x - 2)(x - 3)$ — and products are magic because a product equals zero if and only if at least one factor is zero!"
            ),
            bullet(r"Three Master Algebraic Identities: $(a \pm b)^{2} = a^{2} \pm 2ab + b^{2}$, difference of squares $a^{2} - b^{2} = (a - b)(a + b)$, and sum/difference of cubes $a^{3} \pm b^{3} = (a \pm b)(a^{2} \mp ab + b^{2})$."),
            bullet(r"Completing the Square (Deriving the Quadratic Formula in 3 Lines): Given $ax^{2} + bx + c = 0$ ($a \neq 0$), divide by $a$, add $\left(\frac{b}{2a}\right)^{2}$ to both sides, and take square roots:"),
            display(r"$\left(x + \frac{b}{2a}\right)^{2} = \frac{b^{2} - 4ac}{4a^{2}} \implies x = \frac{-b \pm \sqrt{b^{2} - 4ac}}{2a}.$"),
            bullet(r"Inequalities & Sign Reversal: Adding or subtracting any number preserves $<$, and multiplying by a positive number preserves $<$. Multiplying or dividing by a NEGATIVE number reverses the number line and FLIPS $<$ to $>$ (e.g., $2 < 5$, but multiplying by $-1$ gives $-2 > -5$)."),
            walkthrough(
                "Step-by-Step Walkthrough: Solving Linear, Quadratic & Absolute-Value Problems",
                [
                    r"Solve $3(2x - 5) = 4x + 7$: Expand left side: $6x - 15 = 4x + 7$. Subtract $4x$ from both sides: $2x - 15 = 7$. Add $15$: $2x = 22$. Divide by $2$: $x = 11$. Check: $3(22 - 5) = 51$ and $4(11) + 7 = 51$.",
                    r"Complete the square on $x^{2} - 6x + 5 = 0$: Half of $-6$ is $-3$, and $(-3)^{2} = 9$. Rewrite as $(x - 3)^{2} - 9 + 5 = 0 \implies (x - 3)^{2} = 4 \implies x - 3 = \pm 2 \implies x = 5$ or $x = 1$.",
                    r"Solve the inequality $4 - 2x \leq 10$: Subtract $4$: $-2x \leq 6$. Divide by $-2$ AND FLIP the sign: $x \geq -3$. Test $x = 0$ (inside $[-3, \infty)$): $4 - 0 = 4 \leq 10$.",
                ],
            ),
            pitfall(
                r"Never divide both sides of an equation by an unknown variable like $x$ without checking $x = 0$ separately! In $x^{2} = 3x$, dividing by $x$ leaves only $x = 3$ and silently DESTROYS the valid solution $x = 0$. Always move everything to one side and factor: $x(x - 3) = 0 \implies x = 0$ or $x = 3$."
            ),
        ],
    }

    s4 = {
        "num": "0.4",
        "title": "How to Read & Write Mathematical Proofs (Logic, Quantifiers & Proof Methods)",
        "blocks": [
            intuition(
                r"A mathematical proof is not scary magic — it is simply an airtight chain of legal moves from assumptions to a conclusion so that NOBODY can ever find a counterexample. Almost every proof in all 31 chapters of this book uses one of just FIVE simple blueprints: Direct Proof, Contrapositive, Contradiction, Exhaustion by Cases, or Mathematical Induction."
            ),
            bullet(r"1. Direct Proof ($P \implies Q$): Assume $P$ is true and algebraically deduce $Q$. Example: 'If $n$ is even, then $n^{2}$ is even' — write $n = 2k$, then $n^{2} = 4k^{2} = 2(2k^{2})$, which is even."),
            bullet(r"2. Contrapositive ($\neg Q \implies \neg P$): Logically 100% identical to $P \implies Q$! Example: To prove 'if $n^{2}$ is even, then $n$ is even', assume $n$ is odd ($n = 2k+1$), then $n^{2} = 4k^{2}+4k+1 = 2(2k^{2}+2k)+1$ is odd."),
            bullet(r"3. Proof by Contradiction: Assume $P$ is true AND $Q$ is false, then derive an impossible absurdity (like $1 = 0$ or 'an integer is both even and odd')."),
            bullet(r"4. Disproof by Counterexample: To disprove a universal claim $\forall x,\, P(x)$, you only need ONE single example where $P(x)$ fails! (e.g., '$n^{2} + n + 41$ is always prime' is disproved instantly by $n = 41$, giving $41 \cdot 43$.)"),
            bullet(r"5. Mathematical Induction (Falling Dominoes): Prove the claim holds for $n = 1$ (first domino falls), and prove 'if it holds for $k$, then it holds for $k+1$' (every domino knocks over the next). Then it holds for EVERY $n \geq 1$!"),
            walkthrough(
                "Step-by-Step Walkthrough: Negating Quantifiers & Spotting Converse Fallacies",
                [
                    r"Negating quantifiers flips $\forall \leftrightarrow \exists$ and negates the predicate: the negation of 'Every prime $> 2$ is odd' ($\forall p > 2,\; p\text{ is odd}$) is 'There exists a prime $> 2$ that is even' ($\exists p > 2,\; p\text{ is even}$).",
                    r"Converse vs. Contrapositive: Statement: 'If it is raining ($P$), the ground is wet ($Q$).' Its CONTRAPOSITIVE ('If the ground is NOT wet, it is NOT raining') is ALWAYS logically equivalent. Its CONVERSE ('If the ground is wet, it is raining') is FALSE — a sprinkler could have wet the ground!",
                    r"Checking Necessary vs. Sufficient: In '$x = 4 \implies x^{2} = 16$', knowing $x = 4$ is SUFFICIENT to guarantee $x^{2} = 16$, while $x^{2} = 16$ is NECESSARY for $x = 4$ (but not sufficient, because $x = -4$ also squares to $16$).",
                ],
            ),
            pitfall(
                r"Checking 5 or 10 examples NEVER proves a 'for all $n$' theorem — it only builds intuition! Conversely, ONE single counterexample completely destroys a 'for all' claim. Also never assume the conclusion you are trying to prove inside your proof (circular reasoning)."
            ),
        ],
    }

    s5 = {
        "num": "0.5",
        "title": "Chapter 0 Worked Examples & Starter Problems (0.1 – 0.8)",
        "blocks": [
            {
                "type": "theorem",
                "num": "0.1",
                "title": "Irrationality of $\\sqrt{2}$ & Infinitude of Primes (Two Classic Proofs by Contradiction)",
                "runs": [],
            },
            para(r"1. $\sqrt{2}$ cannot be written as a ratio of two integers $\frac{p}{q}$ ($\sqrt{2} \notin \mathbb{Q}$)."),
            para(r"2. There are infinitely many prime numbers $2, 3, 5, 7, 11, \ldots$"),
            proof(
                "Parity Contradiction & Euclid's Construction (300 BCE)",
                r"1. Suppose for contradiction that $\sqrt{2} = \frac{p}{q}$ in lowest terms ($\gcd(p, q) = 1$, so $p$ and $q$ are not both even). Squaring gives $p^{2} = 2q^{2}$, so $p^{2}$ is even, hence $p$ is even: write $p = 2k$. Substituting back yields $4k^{2} = 2q^{2} \implies q^{2} = 2k^{2}$, forcing $q$ to be even too! Now both $p$ and $q$ are divisible by $2$, contradicting $\gcd(p, q) = 1$. Therefore $\sqrt{2} \notin \mathbb{Q}$. "
                r"2. Suppose for contradiction that only finitely many primes $p_{1}, p_{2}, \ldots, p_{m}$ exist. Form $N = p_{1} p_{2} \cdots p_{m} + 1 > 1$. Every integer $> 1$ has at least one prime divisor $q$, yet dividing $N$ by any $p_{i}$ leaves remainder $1$, so $q$ cannot be any of $p_{1}, \ldots, p_{m}$ — contradiction! Thus infinitely many primes exist.$\quad\blacksquare$"
            ),
            *ex("0.1", "Simplifying a Multi-Layer Algebraic Fraction",
                r"Simplify $\frac{\frac{1}{x} - \frac{1}{y}}{\frac{1}{x^{2}} - \frac{1}{y^{2}}}$ for $x, y \neq 0$ and $x \neq \pm y$.",
                [
                    sol(r"Multiply numerator and denominator by the common denominator $x^{2}y^{2}$:"),
                    display(r"$\frac{x^{2}y^{2}\left(\frac{1}{x} - \frac{1}{y}\right)}{x^{2}y^{2}\left(\frac{1}{x^{2}} - \frac{1}{y^{2}}\right)} = \frac{xy^{2} - x^{2}y}{y^{2} - x^{2}} = \frac{xy(y - x)}{(y - x)(y + x)} = \frac{xy}{x + y}.$"),
                ]),
            *ex("0.2", "Solving a Logarithmic Equation with Domain Check",
                r"Solve $\log_{2}(x - 1) + \log_{2}(x + 1) = 3$.",
                [
                    sol(r"First state the domain: arguments of logs must be strictly positive, so $x - 1 > 0$ and $x + 1 > 0 \implies x > 1$."),
                    para(r"Combine using $\log_{2}(A) + \log_{2}(B) = \log_{2}(AB)$: $\log_{2}((x - 1)(x + 1)) = 3 \implies x^{2} - 1 = 2^{3} = 8 \implies x^{2} = 9 \implies x = \pm 3$. Since the domain requires $x > 1$, reject $x = -3$, leaving the unique valid solution $x = 3$."),
                ]),
            *ex("0.3", "Proving an Inequality by Completing the Square",
                r"Prove that for all real numbers $a, b \in \mathbb{R}$, $a^{2} + b^{2} \geq 2ab$, with equality iff $a = b$.",
                [
                    sol(r"Move $2ab$ to the left side and recognize the exact square: $a^{2} - 2ab + b^{2} = (a - b)^{2}$. Since the square of any real number is $\geq 0$, $(a - b)^{2} \geq 0 \implies a^{2} + b^{2} \geq 2ab$, with equality iff $a - b = 0 \iff a = b$. (This one-line proof is the 2-variable AM–GM inequality!)"),
                ]),
            tier("Tier 1: Arithmetic, Exponents & Algebra Drills (0.1 – 0.4)"),
            *prob("0.1", "Exact Exponent Evaluation",
                  r"Compute $\left(\frac{27}{8}\right)^{-2/3} + 16^{0.25} - 5^{0}$ without a calculator.",
                  r"First flip the negative exponent: $\left(\frac{27}{8}\right)^{-2/3} = \left(\frac{8}{27}\right)^{2/3} = \left(\frac{2}{3}\right)^{2} = \frac{4}{9}$. Next $16^{1/4} = 2$ (since $2^{4} = 16$) and $5^{0} = 1$. Total: $\frac{4}{9} + 2 - 1 = 1 + \frac{4}{9} = \frac{13}{9}$."),
            *prob("0.2", "Logarithm Simplification",
                  r"Evaluate $\log_{3}(81) - 2\log_{3}(6) + \log_{3}(12)$.",
                  r"Use $2\log_{3}(6) = \log_{3}(36)$ and combine: $\log_{3}\!\left(\frac{81 \cdot 12}{36}\right) = \log_{3}\!\left(\frac{81}{3}\right) = \log_{3}(27) = 3$ (since $3^{3} = 27$)."),
            *prob("0.3", "Difference of Squares Mental Arithmetic",
                  r"Compute $1003^{2} - 997^{2}$ in two seconds using $a^{2} - b^{2} = (a - b)(a + b)$.",
                  r"$1003^{2} - 997^{2} = (1003 - 997)(1003 + 997) = 6 \times 2000 = 12{,}000$."),
            *prob("0.4", "Absolute-Value Inequality on the Number Line",
                  r"Solve $|2x - 5| \leq 7$ and express the solution as an interval.",
                  r"$|2x - 5| \leq 7 \iff -7 \leq 2x - 5 \leq 7$. Add $5$ to all three parts: $-2 \leq 2x \leq 12$. Divide by $2$: $-1 \leq x \leq 6$, i.e., $x \in [-1, 6]$."),
            tier("Tier 2: Equations, Proof Blueprints & First-Principles Thinking (0.5 – 0.8)"),
            *prob("0.5", "Minimum Value of a Quadratic by Completing the Square",
                  r"Find the minimum value of $f(x) = 2x^{2} - 12x + 23$ over all $x \in \mathbb{R}$, and the $x$ where it occurs.",
                  r"Factor $2$ from the $x$-terms and complete the square: $f(x) = 2(x^{2} - 6x) + 23 = 2\big((x - 3)^{2} - 9\big) + 23 = 2(x - 3)^{2} + 5$. Because $2(x - 3)^{2} \geq 0$ always, the minimum value is $5$, attained uniquely at $x = 3$."),
            *prob("0.6", "Rationalizing a Radical Denominator",
                  r"Rationalize the denominator of $\frac{6}{\sqrt{5} - \sqrt{2}}$.",
                  r"Multiply top and bottom by the conjugate $\sqrt{5} + \sqrt{2}$: $\frac{6(\sqrt{5} + \sqrt{2})}{(\sqrt{5})^{2} - (\sqrt{2})^{2}} = \frac{6(\sqrt{5} + \sqrt{2})}{5 - 2} = 2(\sqrt{5} + \sqrt{2})$."),
            *prob("0.7", "Contrapositive Proof of Divisibility",
                  r"Prove that for any integer $n$, if $3n + 2$ is odd, then $n$ is odd.",
                  r"Prove the contrapositive: suppose $n$ is even, so $n = 2k$ for some $k \in \mathbb{Z}$. Then $3n + 2 = 3(2k) + 2 = 2(3k + 1)$, which is even (not odd). Since the contrapositive holds, the original statement is proved."),
            *prob("0.8", "Induction Warm-Up: Sum of First $n$ Odd Numbers",
                  r"Prove by induction that $1 + 3 + 5 + \cdots + (2n - 1) = n^{2}$ for every integer $n \geq 1$.",
                  r"Base case ($n = 1$): LHS $= 1 = 1^{2} =$ RHS. Inductive step: assume $1 + 3 + \cdots + (2k - 1) = k^{2}$. Add the next odd number $(2k + 1)$ to both sides: $1 + 3 + \cdots + (2k - 1) + (2k + 1) = k^{2} + 2k + 1 = (k + 1)^{2}$. By induction, the formula holds for all $n \geq 1$."),
        ],
    }

    return {
        "num": 0,
        "volume": 1,
        "title": "Absolute Foundations: Arithmetic, Exponents, Algebra & Proof Literacy",
        "page": None,
        "intro": [],
        "introBox": {
            "title": "Start Here — Zero Prerequisites Needed",
            "runs": md_runs(
                r"Before sets, calculus, neural networks, or stochastic finance, every mathematician masters four core tools: clean arithmetic with signs and fractions, powers and logarithms, algebraic factoring and balancing equations, and the five universal proof blueprints. Master this foundation chapter and every single page from Chapter 1 to Chapter 30 will open up effortlessly."
            ),
        },
        "symbolTable": st,
        "sections": [s1, s2, s3, s4, s5],
    }


def prepend_chapter0(volumes, chapters):
    """Prepend Chapter 0 to Volume I cleanly."""
    if not any(c["num"] == 0 for c in chapters):
        chapters.insert(0, make_chapter0())
    for v in volumes:
        if v.get("id") == 1 and 0 not in v["chapters"]:
            v["chapters"].insert(0, 0)
            if "Arithmetic" not in v.get("blurb", ""):
                v["blurb"] = "Arithmetic, Logs & Proof Literacy · " + v.get("blurb", "")
