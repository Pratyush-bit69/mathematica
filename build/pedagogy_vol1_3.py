"""Deep, beginner-friendly pedagogical teaching blocks (Plain-English Intuition,
Concrete Numerical Walkthroughs, and Common Pitfalls) for all 32 theory sections
of Volumes I–III (Chapters 1–10) of MATHEMATICA.
"""

PEDAGOGY_VOL1_3 = {
    "1.1": {
        "intuition": (
            r"Think of a set as an unordered drawstring bag where duplicates are forbidden: "
            r"$\{1, 2, 2, 3\}$ is the exact same bag as $\{3, 1, 2\}$. A subset is simply any "
            r"smaller bag you can build using only items already inside the original bag, and "
            r"the power set is the complete catalog of every possible sub-bag you could pack. "
            r"To build a subset of an $n$-element bag, each element gets an independent ON/OFF "
            r"switch (pack it or leave it out), which is why $n$ items produce $2^{n}$ subsets."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Set Operations, De Morgan & Power Sets",
        "walkthrough": [
            (
                r"Fix the universe $U = \{1,2,3,4,5,6,7,8\}$, $A = \{1,2,3,4\}$, and $B = \{3,4,5,6\}$. "
                r"Combining both bags gives $A \cup B = \{1,2,3,4,5,6\}$; keeping only shared items "
                r"gives $A \cap B = \{3,4\}$; subtracting $B$ from $A$ leaves $A \setminus B = \{1,2\}$; "
                r"subtracting $A$ from $B$ leaves $B \setminus A = \{5,6\}$; and the symmetric "
                r"difference (items in exactly one bag) is $A \triangle B = \{1,2,5,6\}$."
            ),
            (
                r"Verify De Morgan's Law $(A \cup B)^{c} = A^{c} \cap B^{c}$: taking complements inside "
                r"$U$ gives $(A \cup B)^{c} = U \setminus \{1,2,3,4,5,6\} = \{7,8\}$. Separately, "
                r"$A^{c} = \{5,6,7,8\}$ and $B^{c} = \{1,2,7,8\}$, whose overlap is "
                r"$A^{c} \cap B^{c} = \{7,8\}$ — an exact match."
            ),
            (
                r"Verify Inclusion-Exclusion $|A \cup B| = |A| + |B| - |A \cap B|$: here $|A| = 4$, "
                r"$|B| = 4$, and $|A \cap B| = 2$. Adding $4 + 4 = 8$ counts $3$ and $4$ twice, so "
                r"subtracting the overlap $2$ gives $|A \cup B| = 4 + 4 - 2 = 6$, matching the $6$ "
                r"elements in $\{1,2,3,4,5,6\}$."
            ),
            (
                r"List the power set $\mathcal{P}(\{a,b,c\})$ using $3$ ON/OFF switches ($2^{3} = 8$ "
                r"subsets): $\emptyset$ (0 items), $\{a\}, \{b\}, \{c\}$ (1 item), "
                r"$\{a,b\}, \{a,c\}, \{b,c\}$ (2 items), and $\{a,b,c\}$ (all 3 items)."
            ),
        ],
        "pitfall": (
            r"Never confuse $\emptyset$ with $\{\emptyset\}$: $\emptyset$ is an empty bag with $0$ "
            r"items ($|\emptyset| = 0$), whereas $\{\emptyset\}$ is a bag containing one empty bag "
            r"($|\{\emptyset\}| = 1$), so $\emptyset \neq \{\emptyset\}$. Likewise, distinguish "
            r"membership ($\in$) from inclusion ($\subseteq$): for $S = \{1, 2\}$, $2 \in S$ is "
            r"true while $2 \subseteq S$ is false, and $\{2\} \subseteq S$ is true while "
            r"$\{2\} \in S$ is false."
        ),
    },
    "1.2": {
        "intuition": (
            r"A Cartesian product $A \times B$ is simply a multiplication-table grid pairing every "
            r"element of $A$ with every element of $B$, and any subset of that grid is a binary "
            r"relation — a rule saying which pairs are 'connected'. An equivalence relation is the "
            r"cleanest kind of connection: it acts like 'same birthday month' or 'same remainder', "
            r"reflexive (everyone matches themselves), symmetric (mutual), and transitive (chained). "
            r"Because of those three rules, an equivalence relation slices the set into completely "
            r"non-overlapping teams called a partition."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Equivalence Classes & Partitions",
        "walkthrough": [
            (
                r"Take $A = \{1,2,3,4\}$ so $A \times A$ has $4 \times 4 = 16$ ordered pairs. Define "
                r"the relation $R$ by '$a$ and $b$ have the same parity' (i.e., $a - b$ is even), "
                r"which selects the $8$ pairs $(1,1), (1,3), (3,1), (3,3), (2,2), (2,4), (4,2), (4,4)$."
            ),
            (
                r"Check all three axioms on concrete elements: reflexive holds since $(1,1), (2,2), "
                r"(3,3), (4,4) \in R$; symmetric holds since $(1,3) \in R$ and $(3,1) \in R$; and "
                r"transitive holds since $(1,3) \in R$ and $(3,1) \in R$ give $(1,1) \in R$."
            ),
            (
                r"Group elements by their equivalence classes $[a] = \{x \in A : (a,x) \in R\}$: "
                r"$[1] = [3] = \{1,3\}$ and $[2] = [4] = \{2,4\}$. These two blocks are disjoint "
                r"($\{1,3\} \cap \{2,4\} = \emptyset$) and their union is $\{1,2,3,4\} = A$, forming "
                r"a partition of $A$."
            ),
        ],
        "pitfall": (
            r"Do not assume that symmetry plus transitivity automatically forces reflexivity! For "
            r"$A = \{1,2\}$, the relation $R = \{(1,1)\}$ is symmetric and vacuously transitive, "
            r"yet it is NOT reflexive because $(2,2) \notin R$ (the flaw in the classic proof uses "
            r"some $b$ connected to $a$, which fails when $a$ is isolated)."
        ),
    },
    "1.3": {
        "intuition": (
            r"A real-valued function is a deterministic vending machine: you drop in a legal real "
            r"input $x$ (from the domain) and the machine always returns exactly one real output "
            r"$f(x)$ (inside the range). Finding the domain simply means listing every safety guard "
            r"that keeps the machine from crashing — never divide by zero, never take an even root "
            r"of a negative number, and never feed zero or a negative into a logarithm. Once you "
            r"know the basic toolbox shapes (lines, parabolas, square roots, floors, exponentials, "
            r"and logs), any compound formula can be analyzed piece by piece."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Domain, Range & Floor Function",
        "walkthrough": [
            (
                r"Find the domain of $f(x) = \frac{\sqrt{4 - x^{2}}}{x - 1}$: the square root demands "
                r"$4 - x^{2} \ge 0 \implies x^{2} \le 4 \implies -2 \le x \le 2$, while the "
                r"denominator forbids $x - 1 = 0 \implies x \neq 1$. Combining both guards gives "
                r"$[-2, 1) \cup (1, 2]$."
            ),
            (
                r"Find the range of $g(x) = \frac{x^{2}}{x^{2} + 1}$ for $x \in \mathbb{R}$: rewrite "
                r"$g(x) = 1 - \frac{1}{x^{2} + 1}$. Because $x^{2} \ge 0$, we have $x^{2} + 1 \ge 1$, "
                r"so $0 < \frac{1}{x^{2} + 1} \le 1$. Subtracting from $1$ reverses the inequalities "
                r"to $0 \le g(x) < 1$, giving range $[0, 1)$ (check $x=0 \implies 0$, $x=3 \implies 0.9$)."
            ),
            (
                r"Evaluate floor and fractional part at $x = -2.3$: $\lfloor -2.3 \rfloor$ is the "
                r"greatest integer $\le -2.3$, which is $-3$ (NOT $-2$!). Therefore the fractional "
                r"part is $\{-2.3\} = -2.3 - (-3) = 0.7 \in [0, 1)$."
            ),
        ],
        "pitfall": (
            r"Never cancel a shared algebraic factor before recording the domain! The function "
            r"$h(x) = \frac{x^{2} - 1}{x - 1}$ simplifies to $x + 1$ for $x \neq 1$, yet $h(1)$ "
            r"is undefined ($\frac{0}{0}$), whereas $(x+1)$ at $x=1$ equals $2$; ignoring that "
            r"missing hole produces the wrong domain and graph."
        ),
    },
    "1.4": {
        "intuition": (
            r"Think of a function $f: A \to B$ as drawing one arrow from every guest in $A$ to a "
            r"chair in $B$. Injective (one-one) means no two guests share the same chair; surjective "
            r"(onto) means every chair in $B$ has at least one guest sitting in it. When both happen "
            r"at once (bijective), every guest has a unique personal chair, so you can reverse every "
            r"arrow to build the inverse function $f^{-1}: B \to A$ that undoes $f$ completely."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Proving Bijection, Inverting & Composing",
        "walkthrough": [
            (
                r"Consider $f: \mathbb{R}\setminus\{2\} \to \mathbb{R}\setminus\{3\}$ given by "
                r"$f(x) = \frac{3x+1}{x-2}$. Test injectivity: $f(x_{1}) = f(x_{2}) \implies "
                r"(3x_{1}+1)(x_{2}-2) = (3x_{2}+1)(x_{1}-2)$, so $3x_{1}x_{2} - 6x_{1} + x_{2} - 2 "
                r"= 3x_{1}x_{2} - 6x_{2} + x_{1} - 2 \implies -7x_{1} = -7x_{2} \implies x_{1} = x_{2}$."
            ),
            (
                r"Solve $y = \frac{3x+1}{x-2}$ for $x$: multiply by $x-2$ to get $yx - 2y = 3x + 1$, "
                r"collect $x$ terms as $x(y-3) = 2y+1$, and divide to get $x = f^{-1}(y) = "
                r"\frac{2y+1}{y-3}$. Because every $y \neq 3$ yields a valid $x \neq 2$, $f$ is "
                r"surjective too, hence bijective."
            ),
            (
                r"Verify the round-trip numerically at $x = 5$: $f(5) = \frac{3(5)+1}{5-2} = "
                r"\frac{16}{3}$, and $f^{-1}\!\left(\frac{16}{3}\right) = \frac{2(16/3)+1}{16/3 - 3} "
                r"= \frac{35/3}{7/3} = 5$."
            ),
            (
                r"Check non-commutativity of composition with $g(x) = x + 1$ at $x = 4$: "
                r"$(f \circ g)(4) = f(g(4)) = f(5) = \frac{16}{3} \approx 5.33$, whereas "
                r"$(g \circ f)(4) = g(f(4)) = g\!\left(\frac{13}{2}\right) = \frac{15}{2} = 7.5$."
            ),
        ],
        "pitfall": (
            r"Never confuse the inverse function $f^{-1}(x)$ with the reciprocal $\frac{1}{f(x)}$: "
            r"for $f(x) = 2x + 4$, $f^{-1}(x) = \frac{x-4}{2}$, NOT $\frac{1}{2x+4}$. Also "
            r"remember surjectivity depends on the declared codomain: $h(x) = x^{2}$ is NOT "
            r"onto $\mathbb{R}$ (nothing maps to $-1$), yet it IS onto $[0, \infty)$."
        ),
    },
    "1.5": {
        "intuition": (
            r"Set identities can feel tedious when you chase elements case by case, so indicator "
            r"algebra replaces every set $A$ with an electric toggle switch $\mathbf{1}_{A}(x)$ "
            r"that outputs $1$ if $x \in A$ and $0$ if $x \notin A$ — turning messy unions and "
            r"complements into plain arithmetic with $0$s and $1$s. Meanwhile, quotient factorization "
            r"reveals that any function $f: X \to Y$ is really a two-step assembly line: first "
            r"glue together inputs that produce the same output, then map each glued group uniquely "
            r"to its target."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Indicator Switches & Quotient Factorization",
        "walkthrough": [
            (
                r"On $U = \{1,2,3,4,5\}$, let $A = \{1,2,3\}$ and $B = \{2,3,4\}$. Write their "
                r"$0/1$ indicator vectors at $x=1,2,3,4,5$: $\mathbf{1}_{A} = (1,1,1,0,0)$ and "
                r"$\mathbf{1}_{B} = (0,1,1,1,0)$, so the intersection product is "
                r"$\mathbf{1}_{A}\mathbf{1}_{B} = (0,1,1,0,0)$."
            ),
            (
                r"Compute $\mathbf{1}_{A \cup B} = \mathbf{1}_{A} + \mathbf{1}_{B} - "
                r"\mathbf{1}_{A}\mathbf{1}_{B}$ entrywise: $(1+0-0,\; 1+1-1,\; 1+1-1,\; 0+1-0,\; "
                r"0+0-0) = (1,1,1,1,0)$, which marks $\{1,2,3,4\}$. Summing entries gives "
                r"$3 + 3 - 2 = 4 = |A \cup B|$."
            ),
            (
                r"Compute symmetric difference via $(\mathbf{1}_{A} - \mathbf{1}_{B})^{2}$: "
                r"$((1-0)^{2},\; (1-1)^{2},\; (1-1)^{2},\; (0-1)^{2},\; (0-0)^{2}) = (1,0,0,1,0)$, "
                r"which picks out $A \triangle B = \{1,4\}$."
            ),
            (
                r"Factor $f: \{0,1,2,3,4,5\} \to \{0,1,2\}$ given by $f(n) = n^{2} \bmod 3$: since "
                r"$0^{2}, 3^{2} \equiv 0$ and $1^{2}, 2^{2}, 4^{2}, 5^{2} \equiv 1 \pmod 3$, the "
                r"kernel partition is $Q = \{\{0,3\},\; \{1,2,4,5\}\}$. The projection $\pi$ sends "
                r"$n$ to its block, and the induced map $\tilde{f}(\{0,3\}) = 0$, "
                r"$\tilde{f}(\{1,2,4,5\}) = 1$ is injective onto the image $\{0,1\}$."
            ),
        ],
        "pitfall": (
            r"Never drop the cross term $\mathbf{1}_{A}\mathbf{1}_{B}$ when converting unions into "
            r"addition: $\mathbf{1}_{A}(x) + \mathbf{1}_{B}(x)$ evaluates to $2$ whenever "
            r"$x \in A \cap B$, which is not even a valid $0/1$ indicator value (e.g. $1 + 1 = 2$ "
            r"at $x=2$ above)."
        ),
    },
    "2.1": {
        "intuition": (
            r"Real numbers live on a 1D line, so $x^{2} = -1$ has no room to exist there; complex "
            r"numbers expand that line into a 2D map (the Argand plane) where multiplying by $i$ "
            r"simply means rotating $90^{\circ}$ counterclockwise. Doing that rotation twice turns "
            r"you $180^{\circ}$ around to $-1$, which is why $i^{2} = -1$. Every complex number "
            r"can be described either by walking East-North ($x + iy$) or by pointing a radar "
            r"distance $r$ at an angle $\theta$ ($r e^{i\theta}$), turning multiplication into "
            r"stretching distances and adding angles."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Arithmetic, Polar Form & Triangle Inequality",
        "walkthrough": [
            (
                r"Let $z = 1 + \sqrt{3}i$ and $w = 1 - i$. Compute modulus via conjugate: "
                r"$z\overline{z} = (1 + \sqrt{3}i)(1 - \sqrt{3}i) = 1 - 3i^{2} = 1 + 3 = 4$, so "
                r"$|z| = \sqrt{4} = 2$. Similarly $|w| = \sqrt{1^{2} + (-1)^{2}} = \sqrt{2}$."
            ),
            (
                r"Divide $\frac{z}{w}$ by multiplying top and bottom by $\overline{w} = 1 + i$: "
                r"$\frac{(1+\sqrt{3}i)(1+i)}{(1-i)(1+i)} = \frac{1 + i + \sqrt{3}i + \sqrt{3}i^{2}}{2} "
                r"= \frac{(1 - \sqrt{3}) + (1 + \sqrt{3})i}{2}$."
            ),
            (
                r"Convert $z = 1 + \sqrt{3}i$ to Euler form: $r = 2$, $\cos\theta = \frac{1}{2}$, "
                r"and $\sin\theta = \frac{\sqrt{3}}{2}$ (Quadrant I), so $\theta = \frac{\pi}{3}$ "
                r"and $z = 2e^{i\pi/3}$. Raising to power $3$ gives $z^{3} = 2^{3}e^{i\pi} = 8(-1) = -8$."
            ),
            (
                r"Check the Triangle Inequality $|z + w| \le |z| + |w|$: here $z + w = 2 + "
                r"(\sqrt{3}-1)i$, so $|z + w| = \sqrt{2^{2} + (\sqrt{3}-1)^{2}} = "
                r"\sqrt{8 - 2\sqrt{3}} \approx 2.13$, which is strictly less than $|z| + |w| = "
                r"2 + \sqrt{2} \approx 3.41$."
            ),
        ],
        "pitfall": (
            r"Never compute $\arg(x + iy)$ blindly as $\arctan(y/x)$ without checking the "
            r"quadrant! For $-1 - i$, $\arctan(-1 / -1) = \arctan(1) = \frac{\pi}{4}$ points into "
            r"Quadrant I, whereas $-1 - i$ sits in Quadrant III with principal argument "
            r"$-\frac{3\pi}{4}$. Also never write $z_{1} < z_{2}$ for non-real numbers — $\mathbb{C}$ "
            r"has no compatible order."
        ),
    },
    "2.2": {
        "intuition": (
            r"A quadratic $ax^{2} + bx + c$ draws a symmetric U-shaped parabola whose roots are "
            r"the two spots where it crosses the ground ($y = 0$). Vieta's formulas let you read "
            r"the sum and product of those crossings straight off the coefficients without even "
            r"solving for the roots. And to pin down where the roots sit relative to a target "
            r"number $k$, you simply check three physical clues of the parabola: does it actually "
            r"dip low enough ($D \ge 0$), is it above or below ground at $k$ ($a\cdot f(k)$), and "
            r"which side of $k$ does its bottom vertex sit on?"
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Vieta Sums & Root Location Without Solving",
        "walkthrough": [
            (
                r"For $2x^{2} - 7x + 3 = 0$, Vieta gives root sum $\alpha + \beta = \frac{7}{2}$ "
                r"and root product $\alpha\beta = \frac{3}{2}$ (we can verify the true roots are "
                r"$3$ and $\frac{1}{2}$)."
            ),
            (
                r"Compute $\alpha^{2} + \beta^{2}$ purely from Vieta: $\alpha^{2} + \beta^{2} = "
                r"(\alpha + \beta)^{2} - 2\alpha\beta = \left(\frac{7}{2}\right)^{2} - "
                r"2\left(\frac{3}{2}\right) = \frac{49}{4} - 3 = \frac{37}{4}$ (direct check: "
                r"$3^{2} + (1/2)^{2} = 9 + \frac{1}{4} = \frac{37}{4}$)."
            ),
            (
                r"Test whether $k = 2$ lies between the roots of $f(x) = x^{2} - 6x + 5$: here "
                r"$a = 1 > 0$ and $f(2) = 2^{2} - 6(2) + 5 = -3 < 0$. Because $a\cdot f(2) = -3 < 0$, "
                r"the upward parabola is underground at $x = 2$, guaranteeing $2$ sits strictly "
                r"between the roots (indeed $1 < 2 < 5$)."
            ),
        ],
        "pitfall": (
            r"Never test 'both roots $> k$' using only $D \ge 0$ and $a\cdot f(k) > 0$ without "
            r"checking the vertex $-\frac{b}{2a} > k$! For $x^{2} + 5x + 6 = 0$ with $k = 0$, "
            r"$D = 25 - 24 = 1 > 0$ and $a\cdot f(0) = 1\cdot 6 > 0$, yet BOTH roots $-2$ and $-3$ "
            r"are negative because the vertex is at $-\frac{5}{2} < 0$."
        ),
    },
    "2.3": {
        "intuition": (
            r"A product or fraction of linear factors can only flip sign from positive to negative "
            r"when one of its factors passes through zero (or blows up at a denominator root). "
            r"The wavy-curve method plots all those critical points on the number line, starts on "
            r"the far right where every factor $(x - r)$ is positive, and walks leftward: crossing "
            r"an odd-power factor flips the sign, while bouncing off an even-power factor keeps "
            r"the sign unchanged — just like a curve touching the $x$-axis without crossing it."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Wavy-Curve Sign Chart on a Rational Inequality",
        "walkthrough": [
            (
                r"Solve $\frac{(x-1)^{2}(x-4)}{x+2} \le 0$. Extract all critical points in increasing "
                r"order: $x = -2$ (denominator, exponent $1$, ALWAYS excluded), $x = 1$ (numerator, "
                r"even exponent $2$), and $x = 4$ (numerator, odd exponent $1$)."
            ),
            (
                r"Test the rightmost region $x > 4$ at $x = 5$: $\frac{(4)^{2}(1)}{7} = \frac{16}{7} "
                r"> 0$, so the expression is $(+)$ on $(4, \infty)$."
            ),
            (
                r"Walk left across each critical point: crossing $x = 4$ (odd power $1$) flips to "
                r"$(-)$ on $(1, 4)$; crossing $x = 1$ (even power $2$) bounces and STAYS $(-)$ on "
                r"$(-2, 1)$; crossing $x = -2$ (odd power $1$) flips to $(+)$ on $(-\infty, -2)$."
            ),
            (
                r"Assemble the $\le 0$ solution: take the $(-)$ intervals $(-2, 1) \cup (1, 4)$, "
                r"include numerator zeros $x = 1$ and $x = 4$ (both give $0 \le 0$), and keep $x = -2$ "
                r"open, yielding $(-2, 4]$."
            ),
        ],
        "pitfall": (
            r"Never multiply both sides of an inequality by a denominator containing $x$: in "
            r"$\frac{x-4}{x+2} \le 0$, multiplying by $(x+2)$ ignores that $x+2$ is negative for "
            r"$x < -2$ (which flips $\le$ to $\ge$). Also never drop even-power factors like "
            r"$(x-1)^{2}$ blindly: for strict $< 0$, $x = 1$ must be punched out of $(-2, 4)$!"
        ),
    },
    "2.4": {
        "intuition": (
            r"Root transformations let you build a brand-new equation whose roots are $2\alpha + 1$ "
            r"or $\alpha^{2}$ without ever computing $\alpha$ itself: you simply invert the map "
            r"and plug the old variable back into the original equation. Canonical square completion "
            r"eliminates the linear term by sliding the parabola's center to zero, while the "
            r"resultant tests whether two polynomials share a root by playing a tug-of-war that "
            r"cancels powers of $x$ until only coefficients remain."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Transforming Roots & Testing Common Roots",
        "walkthrough": [
            (
                r"Take $x^{2} - 5x + 6 = 0$ (whose true roots are $\alpha = 2, \beta = 3$) and find "
                r"the quadratic with roots $2\alpha + 1 = 5$ and $2\beta + 1 = 7$ without solving for "
                r"$2$ and $3$."
            ),
            (
                r"Set the new root variable $y = 2x + 1$ and invert it to express the old root in "
                r"terms of $y$: $x = \frac{y - 1}{2}$."
            ),
            (
                r"Substitute $x = \frac{y-1}{2}$ into $x^{2} - 5x + 6 = 0$: "
                r"$\left(\frac{y-1}{2}\right)^{2} - 5\left(\frac{y-1}{2}\right) + 6 = 0$. Multiply "
                r"by $4$: $(y^{2} - 2y + 1) - 10(y - 1) + 24 = 0 \implies y^{2} - 12y + 35 = 0$. "
                r"Check: $(y-5)(y-7) = y^{2} - 12y + 35$."
            ),
            (
                r"Test for a common root between $x^{2} - 5x + 6 = 0$ and $x^{2} - 4x + 3 = 0$: "
                r"subtract the two equations to eliminate $x^{2}$, leaving $-x + 3 = 0 \implies x = 3$. "
                r"Plugging $x = 3$ back gives $9 - 15 + 6 = 0$, confirming the common root $3$."
            ),
        ],
        "pitfall": (
            r"Never substitute the forward formula $2x+1$ directly in place of $x$! Replacing $x$ "
            r"by $2x + 1$ in $x^{2} - 5x + 6 = 0$ solves $2x+1 \in \{2,3\}$, giving roots "
            r"$\frac{1}{2}$ and $1$ — the inverse transformation $\frac{\alpha-1}{2}$ instead of "
            r"$2\alpha + 1$."
        ),
    },
    "3.1": {
        "intuition": (
            r"Mathematical induction works exactly like an infinite row of dominoes: push down the "
            r"first domino (the base case), and prove that any falling domino is guaranteed to knock "
            r"over the very next domino (the inductive step), so every domino forever must fall. "
            r"Meanwhile, combinatorial counting rests on two questions: 'do choices happen in stages "
            r"(multiply) or separate cases (add)?' and 'does order matter (permutations) or not "
            r"(combinations)?'"
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Induction Proof & Counting Toolkit",
        "walkthrough": [
            (
                r"Prove $1 + 3 + 5 + \dots + (2n-1) = n^{2}$ for all $n \ge 1$: Base case $n = 1$ "
                r"gives $1 = 1^{2}$ (true). Assume the sum up to $k$ equals $k^{2}$; adding the "
                r"$(k+1)$-th odd term $(2k+1)$ yields $k^{2} + 2k + 1 = (k+1)^{2}$, completing the step "
                r"(check at $k=3$: $1+3+5 = 9 = 3^{2}$, add $7 \implies 16 = 4^{2}$)."
            ),
            (
                r"Permutations vs. Combinations from $\{A,B,C,D,E\}$ ($5$ letters): ordered 3-letter "
                r"codes without repetition give $P(5,3) = 5 \times 4 \times 3 = 60$, whereas "
                r"unordered 3-letter committees divide out the $3! = 6$ orderings: "
                r"$\binom{5}{3} = \frac{60}{6} = 10$."
            ),
            (
                r"Stars and Bars: distribute $5$ identical coins into $3$ distinct jars (jars may be "
                r"empty). Place $5$ stars and $3 - 1 = 2$ dividers in $5 + 2 = 7$ slots: "
                r"$\binom{7}{2} = \frac{7 \times 6}{2} = 21$ ways."
            ),
        ],
        "pitfall": (
            r"Never skip the base case in induction! The false claim '$n = n + 1$' passes the "
            r"inductive step ($k = k+1 \implies k+1 = k+2$) effortlessly, yet collapses because "
            r"$1 \neq 2$ at the base case. In counting, never confuse ordered selections ($60$) "
            r"with unordered groups ($10$)."
        ),
    },
    "3.2": {
        "intuition": (
            r"An arithmetic progression climbs by steady steps (adding $d$), a geometric "
            r"progression scales by steady multipliers (multiplying by $r$), and a harmonic "
            r"progression is just an AP flipped upside down. Telescoping series are chains where "
            r"every middle term cancels its neighbor like a folding spyglass, leaving only the "
            r"first and last pieces. Finally, AM-GM-HM captures a universal hierarchy of averages: "
            r"for positive numbers, the arithmetic average is always at least the geometric average, "
            r"which is at least the harmonic average, with equality only when all numbers match."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Series Sums, Telescoping & AM-GM-HM",
        "walkthrough": [
            (
                r"AP and GP sums: for the AP $2, 5, 8, 11, 14$ ($n=5, a=2, d=3$), $S_{5} = "
                r"\frac{5}{2}(2 + 14) = 40$. For the GP $3, 6, 12, 24$ ($n=4, a=3, r=2$), "
                r"$S_{4} = 3\cdot\frac{2^{4}-1}{2-1} = 3 \times 15 = 45$."
            ),
            (
                r"Telescoping sum $\sum_{k=1}^{4} \frac{1}{k(k+1)}$: split $\frac{1}{k(k+1)} = "
                r"\frac{1}{k} - \frac{1}{k+1}$ to get $\left(1 - \frac{1}{2}\right) + "
                r"\left(\frac{1}{2} - \frac{1}{3}\right) + \left(\frac{1}{3} - \frac{1}{4}\right) + "
                r"\left(\frac{1}{4} - \frac{1}{5}\right) = 1 - \frac{1}{5} = \frac{4}{5}$."
            ),
            (
                r"Check $\text{AM} \ge \text{GM} \ge \text{HM}$ on $4$ and $9$: $\text{AM} = "
                r"\frac{4+9}{2} = 6.5$, $\text{GM} = \sqrt{4 \times 9} = 6$, and $\text{HM} = "
                r"\frac{2 \times 4 \times 9}{4 + 9} = \frac{72}{13} \approx 5.54$, confirming "
                r"$6.5 \ge 6 \ge 5.54$."
            ),
        ],
        "pitfall": (
            r"Never apply AM-GM to numbers that can be negative! For $x = -1$, $x + \frac{1}{x} "
            r"= -2$, violating $\ge 2$. Even for positive $x$, equality $x + \frac{4}{x} = 4$ "
            r"requires $x = \frac{4}{x} \implies x = 2$: if a problem restricts $x \ge 5$, the "
            r"minimum is $5 + \frac{4}{5} = 5.8$, NOT $4$!"
        ),
    },
    "3.3": {
        "intuition": (
            r"Finite difference calculus is the discrete cousin of derivatives and integrals: "
            r"instead of taking infinitesimal $dx$ steps, you subtract consecutive sequence terms "
            r"$a_{n+1} - a_{n}$ until a polynomial sequence collapses to a constant, letting you "
            r"sum powers effortlessly. Generating functions take the opposite route: they pack an "
            r"entire infinite sequence $(a_{0}, a_{1}, a_{2}, \dots)$ as coefficients inside one "
            r"power series $a_{0} + a_{1}x + a_{2}x^{2} + \dots$, turning counting puzzles into "
            r"multiplying polynomials."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Finite Differences & Generating Functions",
        "walkthrough": [
            (
                r"Compute difference tables for $a_{n} = n^{2}$ at $n=0,1,2,3,4$: values are "
                r"$(0, 1, 4, 9, 16)$; first differences $\Delta a_{n} = a_{n+1} - a_{n}$ are "
                r"$(1, 3, 5, 7)$; second differences $\Delta^{2} a_{n}$ are $(2, 2, 2)$ — constant "
                r"$2! = 2$, confirming degree $2$."
            ),
            (
                r"Sum $\sum_{k=0}^{3} k^{2}$ using falling factorials $k^{\underline{2}} = k(k-1)$ "
                r"and $k^{2} = k^{\underline{2}} + k^{\underline{1}}$: the discrete antiderivative "
                r"is $\left[\frac{k^{\underline{3}}}{3} + \frac{k^{\underline{2}}}{2}\right]_{0}^{4} "
                r"= \frac{4\cdot 3\cdot 2}{3} + \frac{4\cdot 3}{2} = 8 + 6 = 14$ (check: "
                r"$0+1+4+9 = 14$)."
            ),
            (
                r"Count ways to pay $4$ cents using $1$-cent and $2$-cent coins via generating "
                r"functions: find the coefficient of $x^{4}$ in $(1+x+x^{2}+x^{3}+x^{4})(1+x^{2}+x^{4})$. "
                r"Only $1\cdot x^{4} + x^{2}\cdot x^{2} + x^{4}\cdot 1$ contribute, giving $3$ ways "
                r"($2+2$, $2+1+1$, and $1+1+1+1$)."
            ),
        ],
        "pitfall": (
            r"Never apply ordinary power-rule antiderivatives directly to $k^{m}$ in discrete "
            r"sums! The forward difference of $k^{2}$ is $(k+1)^{2} - k^{2} = 2k + 1 \neq 2k$, "
            r"whereas falling factorials $k^{\underline{m}} = k(k-1)\cdots(k-m+1)$ satisfy "
            r"$\Delta(k^{\underline{m}}) = m k^{\underline{m-1}}$ cleanly."
        ),
    },
    "4.1": {
        "intuition": (
            r"A matrix is a rectangular ledger of numbers that acts as a linear machine: it takes "
            r"a vector in and rotates, stretches, or shears it into a new vector. Multiplying two "
            r"matrices $AB$ means running machine $B$ first and feeding its output into machine $A$ "
            r"— which is why order matters ($AB \neq BA$ in general), just as putting on socks "
            r"then shoes differs from shoes then socks. Moreover, every square matrix splits "
            r"cleanly into a symmetric part (mirror-balanced across the main diagonal) plus a "
            r"skew-symmetric part (opposite across the diagonal)."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Matrix Multiplication & Symmetric Split",
        "walkthrough": [
            (
                r"Take $2 \times 2$ matrix $A$ with Row 1 $(1, 4)$, Row 2 $(2, 3)$, and $B$ with "
                r"Row 1 $(2, 0)$, Row 2 $(1, -1)$. Compute $AB$ row-by-column: Row 1 is "
                r"$(1\cdot 2 + 4\cdot 1,\; 1\cdot 0 + 4(-1)) = (6, -4)$, and Row 2 is "
                r"$(2\cdot 2 + 3\cdot 1,\; 2\cdot 0 + 3(-1)) = (7, -3)$."
            ),
            (
                r"Compute $BA$ to test commutativity: Row 1 is $(2\cdot 1 + 0\cdot 2,\; 2\cdot 4 + "
                r"0\cdot 3) = (2, 8)$, and Row 2 is $(1\cdot 1 - 1\cdot 2,\; 1\cdot 4 - 1\cdot 3) "
                r"= (-1, 1)$. Clearly $AB \neq BA$."
            ),
            (
                r"Decompose $A = P + Q$ using $A^{T}$ (Row 1 $(1,2)$, Row 2 $(4,3)$): the symmetric "
                r"part $P = \frac{1}{2}(A + A^{T})$ has Row 1 $(1, 3)$, Row 2 $(3, 3)$ ($P^{T} = P$); "
                r"the skew-symmetric part $Q = \frac{1}{2}(A - A^{T})$ has Row 1 $(0, 1)$, Row 2 "
                r"$(-1, 0)$ ($Q^{T} = -Q$, zero diagonal). Adding $P + Q$ recovers Row 1 $(1,4)$ "
                r"and Row 2 $(2,3) = A$."
            ),
        ],
        "pitfall": (
            r"Never assume matrix multiplication commutes or obeys cancellation! For $A$ and $B$ "
            r"above, $AB \neq BA$. Likewise, $(AB)^{T} = B^{T}A^{T}$ and $(AB)^{-1} = "
            r"B^{-1}A^{-1}$ reverse the order, and $XY = 0$ does NOT imply $X = 0$ or $Y = 0$."
        ),
    },
    "4.2": {
        "intuition": (
            r"Just as ordinary Gaussian elimination clears out one number below a pivot, the Schur "
            r"complement clears out an entire sub-block of a block matrix, reducing a huge system "
            r"or determinant to a smaller effective block $D - CA^{-1}B$. Meanwhile, the "
            r"Cayley-Hamilton theorem states a miraculous fact: every square matrix obeys its own "
            r"characteristic polynomial equation, letting you trade high powers like $A^{5}$ or "
            r"$A^{-1}$ for simple linear combinations of $I$ and $A$."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Cayley-Hamilton Reduction & Schur Complement",
        "walkthrough": [
            (
                r"Take $A$ with Row 1 $(2, 1)$ and Row 2 $(1, 3)$. Its trace is $2 + 3 = 5$ and its "
                r"determinant is $2\cdot 3 - 1\cdot 1 = 5$, so its characteristic polynomial is "
                r"$p(\lambda) = \lambda^{2} - 5\lambda + 5$."
            ),
            (
                r"Apply Cayley-Hamilton ($A^{2} - 5A + 5I = 0 \implies A^{2} = 5A - 5I$): directly "
                r"multiplying gives $A^{2}$ with Row 1 $(5, 5)$ and Row 2 $(5, 10)$, while "
                r"$5A - 5I$ has Row 1 $(10-5, 5-0) = (5,5)$ and Row 2 $(5-0, 15-5) = (5,10)$ — an "
                r"exact match."
            ),
            (
                r"Reduce $A^{3}$ and $A^{-1}$ without computing products or cofactors: $A^{3} = "
                r"A(5A - 5I) = 5(5A - 5I) - 5A = 20A - 25I$ (giving Row 1 $(15, 20)$, Row 2 "
                r"$(20, 35)$), and dividing $A^{2} - 5A + 5I = 0$ by $5A$ yields $A^{-1} = I - "
                r"\frac{1}{5}A$."
            ),
            (
                r"Verify the Schur complement on $A$ partitioned into $1 \times 1$ blocks $a=2, b=1, "
                r"c=1, d=3$: $S = d - c a^{-1} b = 3 - 1\cdot\frac{1}{2}\cdot 1 = \frac{5}{2}$, so "
                r"$\det(A) = \det(2)\det(S) = 2 \cdot \frac{5}{2} = 5$."
            ),
        ],
        "pitfall": (
            r"Never drop the identity matrix $I$ when substituting a matrix into its scalar "
            r"characteristic polynomial: writing $A^{2} - 5A + 5 = 0$ adds a scalar $5$ to a "
            r"matrix, which is illegal — the constant term MUST be $5I$. Also, on block matrices, "
            r"$\det \neq AD - BC$ when blocks fail to commute; use $\det(A)\det(D - CA^{-1}B)$."
        ),
    },
    "5.1": {
        "intuition": (
            r"Cartesian coordinates turn geometry drawings into algebra so distances, angles, and "
            r"intersections can be calculated without a ruler or protractor. Inside any triangle, "
            r"four classic centers capture distinct jobs: the centroid $G$ is the balance point, "
            r"the incenter $I$ centers the largest circle inside the triangle, the circumcenter "
            r"$O$ centers the circle passing through all three corners, and the orthocenter $H$ is "
            r"where the three altitudes cross — with $O, G, H$ always lined up on one Euler line."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Triangle Centers (G, I, O, H) & Line Distance",
        "walkthrough": [
            (
                r"Consider the right triangle $A(0,0), B(6,0), C(0,8)$, whose side lengths opposite "
                r"$A, B, C$ are $a = BC = \sqrt{6^{2}+8^{2}} = 10$, $b = CA = 8$, and $c = AB = 6$."
            ),
            (
                r"Find $G$ and $I$: the centroid is $G = \left(\frac{0+6+0}{3}, \frac{0+0+8}{3}\right) "
                r"= \left(2, \frac{8}{3}\right)$, and the incenter weights each vertex by its "
                r"opposite side: $I = \left(\frac{10(0)+8(6)+6(0)}{10+8+6},\; \frac{10(0)+8(0)+6(8)}{24}\right) "
                r"= (2, 2)$."
            ),
            (
                r"Find $H$ and $O$, and check the Euler line: at right-angled $A(0,0)$, the "
                r"orthocenter is $H = (0,0)$, while the circumcenter is the hypotenuse midpoint "
                r"$O = (3,4)$. Testing $G = \frac{2O + H}{3}$ gives $\left(\frac{6+0}{3}, "
                r"\frac{8+0}{3}\right) = \left(2, \frac{8}{3}\right)$."
            ),
            (
                r"Verify the point-to-line distance from $I(2,2)$ to hypotenuse $BC$ ($\frac{x}{6} + "
                r"\frac{y}{8} = 1 \iff 4x + 3y - 24 = 0$): $r = \frac{|4(2)+3(2)-24|}{\sqrt{4^{2}+3^{2}}} "
                r"= \frac{|-10|}{5} = 2$, matching the inradius $\frac{\Delta}{s} = \frac{24}{12} = 2$."
            ),
        ],
        "pitfall": (
            r"In the incenter formula, never weight vertex $A$ by adjacent side $b$ or $c$: vertex "
            r"$A$ MUST be multiplied by its OPPOSITE side $a = BC$! Using adjacent weights gives "
            r"the wrong center for any non-equilateral triangle (check $(0,0), (6,0), (0,8)$ above: "
            r"swapping $a=10$ and $c=6$ shifts $I_{y}$ away from $2$)."
        ),
    },
    "5.2": {
        "intuition": (
            r"A circle is simply the set of all points sitting at one fixed distance $r$ from a "
            r"center $C$, which translates Pythagoras' theorem directly into $(x-h)^{2} + (y-k)^{2} "
            r"= r^{2}$. Every tangent, chord of contact, and radical axis drops out of that single "
            r"quadratic equation by one uniform trick called $T = 0$ (replacing $x^{2}$ by $xx_{1}$, "
            r"$y^{2}$ by $yy_{1}$, and $2x$ by $x+x_{1}$). Meanwhile, two circles cut at $90^{\circ}$ "
            r"(orthogonal) precisely when their radii and the line joining their centers form a "
            r"right triangle."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Circle Center, Tangent, Director & Orthogonality",
        "walkthrough": [
            (
                r"Rewrite $S_{1}: x^{2} + y^{2} - 6x - 8y + 9 = 0$ by completing squares: "
                r"$(x - 3)^{2} + (y - 4)^{2} = 9 + 16 - 9 = 16$, revealing center $C_{1}(3, 4)$ and "
                r"radius $r_{1} = 4$."
            ),
            (
                r"Write the director circle (locus of perpendicular tangents to $S_{1}$): same center "
                r"$(3, 4)$ and radius $r_{1}\sqrt{2} = 4\sqrt{2}$, so $(x - 3)^{2} + (y - 4)^{2} = 32$."
            ),
            (
                r"Find the tangent at $P(3, 8)$ on $S_{1}$ via $T = 0$: $3x + 8y - 3(x + 3) - "
                r"4(y + 8) + 9 = 0 \implies 4y - 32 = 0 \implies y = 8$ (the horizontal top tangent)."
            ),
            (
                r"Find $R > 0$ so $S_{2}: x^{2} + y^{2} - R^{2} = 0$ (center $C_{2}(0,0)$) cuts "
                r"$S_{1}$ orthogonally: $2g_{1}g_{2} + 2f_{1}f_{2} = c_{1} + c_{2} \implies 0 = "
                r"9 - R^{2} \implies R = 3$. Check right triangle: $C_{1}C_{2}^{2} = 3^{2} + 4^{2} "
                r"= 25 = 4^{2} + 3^{2} = r_{1}^{2} + R^{2}$."
            ),
        ],
        "pitfall": (
            r"Never assume $T = 0$ is ALWAYS a tangent line! When point $P(x_{1}, y_{1})$ lies "
            r"OUTSIDE the circle ($S(x_{1}, y_{1}) > 0$), $T = 0$ gives the chord of contact "
            r"joining the two tangent points, not a tangent. Also remember the center of "
            r"$x^{2} + y^{2} + 2gx + 2fy + c = 0$ is $(-g, -f)$, NOT $(g, f)$."
        ),
    },
    "5.3": {
        "intuition": (
            r"All three conic sections — parabola, ellipse, and hyperbola — obey one single rule: "
            r"a moving point keeps the ratio of its distance from a focus to its distance from a "
            r"directrix fixed at eccentricity $e$. When $e = 1$ (parabola), distances match and the "
            r"curve opens to infinity; when $e < 1$ (ellipse), the focus wins and traps the point "
            r"in a closed oval; when $e > 1$ (hyperbola), the directrix wins and splits the curve "
            r"into two open branches hugging straight asymptotes."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Eccentricity, Foci & Focal Properties of Conics",
        "walkthrough": [
            (
                r"For the ellipse $\frac{x^{2}}{25} + \frac{y^{2}}{9} = 1$, $a = 5$ and $b = 3$. "
                r"Compute eccentricity $e = \sqrt{1 - \frac{9}{25}} = \frac{4}{5} < 1$, foci at "
                r"$(\pm ae, 0) = (\pm 4, 0)$, and latus rectum $\frac{2b^{2}}{a} = \frac{18}{5} = 3.6$. "
                r"At $P(0,3)$, focal distances sum to $\sqrt{4^{2}+3^{2}} + \sqrt{4^{2}+3^{2}} = "
                r"5 + 5 = 10 = 2a$."
            ),
            (
                r"For the hyperbola $\frac{x^{2}}{9} - \frac{y^{2}}{16} = 1$, $a = 3$ and $b = 4$. "
                r"Compute $e = \sqrt{1 + \frac{16}{9}} = \frac{5}{3} > 1$, foci at $(\pm 5, 0)$, "
                r"and asymptotes $y = \pm \frac{4}{3}x$."
            ),
            (
                r"For the parabola $y^{2} = 12x$, matching $y^{2} = 4ax$ gives $a = 3$, focus $(3,0)$, "
                r"and directrix $x = -3$. At $(3,6)$ on the parabola, $T = 0$ gives tangent "
                r"$6y = 6(x + 3) \implies y = x + 3$."
            ),
        ],
        "pitfall": (
            r"Never apply $e = \sqrt{1 - b^{2}/a^{2}}$ to a vertical ellipse like "
            r"$\frac{x^{2}}{9} + \frac{y^{2}}{25} = 1$ without noticing which denominator is larger! "
            r"Here the major axis lies along the $y$-axis, so $a = 5, b = 3$ and the foci are "
            r"$(0, \pm 4)$, NOT $(\pm 4, 0)$. Likewise, in a hyperbola $b$ can be larger than $a$."
        ),
    },
    "5.4": {
        "intuition": (
            r"Joachimsthal's ratio equation finds where a line segment between two points cuts a "
            r"conic simply by substituting the section formula $(tx_{2} + x_{1})/(t + 1)$ into the "
            r"conic, producing one quadratic in $t$ whose coefficients instantly yield chord "
            r"midpoints and tangent pairs. Meanwhile, homogenization answers 'what angle do the "
            r"two chords from the origin to a line-conic intersection make?' by scaling every term "
            r"up to degree $2$ using a normalized line equation equal to $1$."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Homogenizing a Circle & Line Intersection",
        "walkthrough": [
            (
                r"Find the angle between the lines joining the origin $(0,0)$ to the points where "
                r"$x + y = 2$ cuts the circle $x^{2} + y^{2} - 4x = 0$."
            ),
            (
                r"Rewrite the line as $1 = \frac{x + y}{2}$ so multiplying by $\frac{x+y}{2}$ keeps "
                r"the value unchanged while raising algebraic degree by $1$."
            ),
            (
                r"Homogenize the degree-1 term $-4x$ in the circle by multiplying it by "
                r"$\frac{x+y}{2}$: $x^{2} + y^{2} - 4x\left(\frac{x+y}{2}\right) = 0 \implies "
                r"x^{2} + y^{2} - 2x^{2} - 2xy = 0 \implies x^{2} + 2xy - y^{2} = 0$."
            ),
            (
                r"Check the coefficient sum $a + b$ in $ax^{2} + 2hxy + by^{2} = 0$: here "
                r"$1 + (-1) = 0$, proving the two lines from $(0,0)$ are perpendicular ($90^{\circ}$). "
                r"Direct check: the intersections are $(2,0)$ and $(0,2)$, whose lines from the "
                r"origin are the $x$- and $y$-axes!"
            ),
        ],
        "pitfall": (
            r"When homogenizing a conic with a constant term $c$, never multiply $c$ by $(lx + my)$ "
            r"alone — you must normalize the line to $1 = \frac{lx+my}{-n}$ AND square it for "
            r"$c$ so EVERY term reaches degree $2$! Multiplying $c$ by the first power produces a "
            r"mixed degree-1/degree-2 equation that is not a pair of lines through the origin."
        ),
    },
    "6.1": {
        "intuition": (
            r"A limit asks 'what height does the graph aim toward as $x$ gets arbitrarily close to "
            r"$a$?' — completely ignoring what happens right at $x = a$ itself. The Sandwich "
            r"(Squeeze) theorem pins down a wiggly function by trapping it between a floor and a "
            r"ceiling that meet at the same height. When direct substitution hits $\frac{0}{0}$, "
            r"Taylor series act like an X-ray machine: they replace curved functions near $0$ with "
            r"their exact polynomial approximations so hidden cancellations jump right out."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Sandwich Theorem & Taylor Limit Evaluation",
        "walkthrough": [
            (
                r"Sandwich example: evaluate $\lim_{x \to 0} x^{2}\sin(1/x)$. Because "
                r"$-1 \le \sin(1/x) \le 1$ for all $x \neq 0$, multiplying by $x^{2} \ge 0$ traps the "
                r"function inside $-x^{2} \le x^{2}\sin(1/x) \le x^{2}$. Both outer bounds approach "
                r"$0$ as $x \to 0$, squeezing the limit to $0$."
            ),
            (
                r"Evaluate $\lim_{x \to 0} \frac{e^{x} - 1 - x}{x^{2}}$: direct substitution gives "
                r"$\frac{1 - 1 - 0}{0} = \frac{0}{0}$ (indeterminate)."
            ),
            (
                r"Substitute $e^{x} = 1 + x + \frac{x^{2}}{2} + \frac{x^{3}}{6} + \dots$: the "
                r"numerator simplifies to $\frac{x^{2}}{2} + \frac{x^{3}}{6} + \dots$, and dividing "
                r"by $x^{2}$ gives $\frac{1}{2} + \frac{x}{6} + \dots \to \frac{1}{2}$ (numerical "
                r"check at $x = 0.01$: $\frac{e^{0.01} - 1.01}{0.0001} \approx 0.5017$)."
            ),
        ],
        "pitfall": (
            r"Never apply L'Hôpital's rule or Taylor cancellation to a limit that is NOT "
            r"indeterminate! Differentiating $\lim_{x \to 0} \frac{\cos x}{x}$ yields $\frac{0}{1} "
            r"= 0$, which is completely false because $\frac{\cos 0}{0} = \frac{1}{0}$ is NOT "
            r"$\frac{0}{0}$ (the true two-sided limit does not exist)."
        ),
    },
    "6.2": {
        "intuition": (
            r"Continuity means you can draw a graph near $x = a$ without lifting your pen, whereas "
            r"differentiability means the graph has no sharp corner there — zoom in close enough "
            r"and it looks like one straight tangent line with a well-defined slope. The Mean Value "
            r"Theorem connects the big picture to the instant: if your average road speed from "
            r"mile $1$ to mile $3$ was $60\text{ mph}$, your speedometer must have read $60\text{ mph}$ "
            r"at least once along the smooth trip."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Log, Parametric Differentiation & MVT",
        "walkthrough": [
            (
                r"Logarithmic differentiation on $y = x^{x}$ ($x > 0$): take natural logs to get "
                r"$\ln y = x \ln x$. Differentiate both sides with respect to $x$: $\frac{y'}{y} = "
                r"1\cdot \ln x + x\cdot \frac{1}{x} = \ln x + 1$, so $y' = x^{x}(\ln x + 1)$ (at "
                r"$x = 2$, slope is $4(\ln 2 + 1) \approx 6.77$)."
            ),
            (
                r"Parametric slope for $x = t^{2}$, $y = t^{3}$ at $t = 2$: compute $\frac{dx}{dt} "
                r"= 2t = 4$ and $\frac{dy}{dt} = 3t^{2} = 12$, then divide by the chain rule: "
                r"$\frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{12}{4} = 3$."
            ),
            (
                r"Verify Lagrange's MVT for $f(x) = x^{2}$ on $[1, 3]$: average slope is "
                r"$\frac{f(3) - f(1)}{3 - 1} = \frac{9 - 1}{2} = 4$. Solving $f'(c) = 2c = 4$ gives "
                r"$c = 2 \in (1, 3)$."
            ),
        ],
        "pitfall": (
            r"Never differentiate $x^{x}$ as $x \cdot x^{x-1} = x^{x}$ (treating the exponent as "
            r"constant) or as $x^{x}\ln x$ (treating the base as constant) — when BOTH base and "
            r"exponent depend on $x$, you must take logarithms first! Also remember continuity does "
            r"not guarantee differentiability: $|x|$ is continuous at $0$ yet has left slope $-1$ "
            r"and right slope $+1$."
        ),
    },
    "6.3": {
        "intuition": (
            r"Because the derivative $f'(x)$ measures instantaneous slope, its sign acts like a "
            r"hiking compass: positive means climbing uphill, negative means descending downhill, "
            r"and zero marks a flat ridge, valley, or brief pause. The second derivative $f''(x)$ "
            r"measures curvature — concave-up like a bowl ($f'' > 0$) means a flat spot is a "
            r"valley (minimum), while concave-down like an arch ($f'' < 0$) means a peak (maximum)."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Related Rates & Closed-Interval Optimization",
        "walkthrough": [
            (
                r"Optimize $f(x) = x^{3} - 6x^{2} + 9x + 1$ on $[0, 4]$: set $f'(x) = 3x^{2} - 12x + 9 "
                r"= 3(x - 1)(x - 3) = 0$, giving critical points $x = 1$ and $x = 3$."
            ),
            (
                r"Classify with $f''(x) = 6x - 12$: at $x = 1$, $f''(1) = -6 < 0$ (local max, "
                r"$f(1) = 1 - 6 + 9 + 1 = 5$); at $x = 3$, $f''(3) = +6 > 0$ (local min, "
                r"$f(3) = 27 - 54 + 27 + 1 = 1$)."
            ),
            (
                r"Check endpoints $x = 0$ and $x = 4$: $f(0) = 1$ and $f(4) = 64 - 96 + 36 + 1 = 5$. "
                r"Thus on $[0, 4]$, the global maximum is $5$ (at $x=1, 4$) and global minimum is $1$ "
                r"(at $x=0, 3$)."
            ),
            (
                r"Related rates: if a spherical balloon's radius grows at $\frac{dr}{dt} = 2\text{ cm/s}$ "
                r"when $r = 3\text{ cm}$, differentiating $V = \frac{4}{3}\pi r^{3}$ yields "
                r"$\frac{dV}{dt} = 4\pi r^{2}\frac{dr}{dt} = 4\pi(9)(2) = 72\pi\text{ cm}^{3}/\text{s}$."
            ),
        ],
        "pitfall": (
            r"Never assume $f'(c) = 0$ automatically gives a max or min, and never forget closed "
            r"endpoints! For $g(x) = x^{3}$, $g'(0) = 0$ yet $x = 0$ is an inflection point, not an "
            r"extremum; and on $[0, 5]$, $f(x) = x^{3} - 6x^{2} + 9x + 1$ reaches $f(5) = 21$, "
            r"beating the local max $f(1) = 5$."
        ),
    },
    "6.4": {
        "intuition": (
            r"Little-$o$ Peano notation $o(x^{n})$ is a rigorous trash bin for 'terms that shrink "
            r"strictly faster than $x^{n}$ near $0$', letting you compute hard limits cleanly by "
            r"tracking only the exact polynomial power that matters. Meanwhile, auxiliary MVT "
            r"functions work like clever disguises: by multiplying or combining $f(x)$ with $e^{x}$ "
            r"or $x^{k}$, you sculpt an expression whose derivative matches the target equation you "
            r"want Rolle's theorem to prove."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Peano $o(x^n)$ Limits & Auxiliary Rolle Trick",
        "walkthrough": [
            (
                r"Evaluate $\lim_{x \to 0} \frac{\sin x - x\cos x}{x^{3}}$ via Peano expansions up to "
                r"order $x^{3}$: $\sin x = x - \frac{x^{3}}{6} + o(x^{3})$, and $x\cos x = "
                r"x\!\left(1 - \frac{x^{2}}{2} + o(x^{2})\right) = x - \frac{x^{3}}{2} + o(x^{3})$."
            ),
            (
                r"Subtract inside the numerator: $\left(x - \frac{x^{3}}{6}\right) - "
                r"\left(x - \frac{x^{3}}{2}\right) + o(x^{3}) = \frac{x^{3}}{3} + o(x^{3})$."
            ),
            (
                r"Divide by $x^{3}$: $\frac{1}{3} + \frac{o(x^{3})}{x^{3}} = \frac{1}{3} + o(1) "
                r"\to \frac{1}{3}$ as $x \to 0$."
            ),
            (
                r"Auxiliary function for $f'(c) + f(c) = 0$ when $f(0) = f(1) = 0$: define "
                r"$g(x) = e^{x}f(x)$. Then $g(0) = g(1) = 0$, so Rolle guarantees $g'(c) = "
                r"e^{c}(f'(c) + f(c)) = 0 \implies f'(c) + f(c) = 0$ (for $f(x) = x(1-x)$, "
                r"$c^{2} + c - 1 = 0$ gives $c = \frac{\sqrt{5}-1}{2} \approx 0.618 \in (0, 1)$)."
            ),
        ],
        "pitfall": (
            r"Never truncate a Peano expansion at too low a degree before cancelling! Replacing "
            r"$\sin x$ by $x + o(x)$ in $\frac{\sin x - x}{x^{3}}$ leaves $\frac{o(x)}{x^{3}} = "
            r"o(x^{-2})$, which gives zero information — always expand up to the denominator's "
            r"degree ($x^{3}$)."
        ),
    },
    "7.1": {
        "intuition": (
            r"Indefinite integration runs differentiation in reverse: given a rate of change, you "
            r"hunt for the original function whose derivative gives it back (plus an arbitrary "
            r"constant $C$). Because there is no single universal 'reverse product rule', we rely "
            r"on a compact toolkit of four strategies: memorize the 9 master templates, use ILATE "
            r"integration by parts to reverse the product rule, split rational fractions into "
            r"simple pieces, and use Weierstrass $t = \tan(x/2)$ to turn trig fractions into "
            r"ordinary algebra."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Partial Fractions, ILATE & Weierstrass",
        "walkthrough": [
            (
                r"Partial fractions on $\int \frac{5x+1}{x^{2}-x-2}\,dx$: factor denominator as "
                r"$(x-2)(x+1)$ and write $\frac{A}{x-2} + \frac{B}{x+1}$. Cover-up gives $A = "
                r"\frac{5(2)+1}{2+1} = \frac{11}{3}$ and $B = \frac{5(-1)+1}{-1-2} = \frac{4}{3}$, "
                r"integrating to $\frac{11}{3}\ln|x-2| + \frac{4}{3}\ln|x+1| + C$."
            ),
            (
                r"ILATE by parts on $\int x e^{2x}\,dx$: pick $u = x$ (Algebraic) and $dv = e^{2x}dx$ "
                r"(Exponential), so $du = dx$ and $v = \frac{1}{2}e^{2x}$. Then $\int u\,dv = uv - "
                r"\int v\,du = \frac{x}{2}e^{2x} - \frac{1}{4}e^{2x} + C$ (differentiate back: "
                r"$\frac{1}{2}e^{2x} + xe^{2x} - \frac{1}{2}e^{2x} = xe^{2x}$)."
            ),
            (
                r"Weierstrass substitution on $\int \frac{dx}{1 + \sin x}$: set $t = \tan(x/2)$, so "
                r"$\sin x = \frac{2t}{1+t^{2}}$ and $dx = \frac{2\,dt}{1+t^{2}}$. The integral "
                r"simplifies to $\int \frac{2\,dt}{1 + 2t + t^{2}} = \int \frac{2\,dt}{(1+t)^{2}} "
                r"= -\frac{2}{1 + \tan(x/2)} + C$."
            ),
        ],
        "pitfall": (
            r"Never drop absolute values in $\int \frac{dx}{x} = \ln|x| + C$ (leaving out $|\cdot|$ "
            r"breaks negative $x$), and never forget to divide by the inner derivative in master "
            r"templates: $\int \frac{dx}{x^{2} + 9} = \frac{1}{3}\arctan\!\left(\frac{x}{3}\right) "
            r"+ C$, NOT $\arctan\!\left(\frac{x}{3}\right) + C$!"
        ),
    },
    "7.2": {
        "intuition": (
            r"The Gamma function $\Gamma(n)$ extends factorials smoothly to fractions, while the "
            r"Beta function $B(p,q)$ turns nasty trigonometric power integrals $\int_{0}^{\pi/2} "
            r"\sin^{a}\theta \cos^{b}\theta\,d\theta$ into simple ratio-of-factorials arithmetic. "
            r"Meanwhile, Ostrogradsky's reduction splits any rational integral with repeated "
            r"denominator roots straight into 'algebraic rational part + simple-pole log/arctan "
            r"part' without doing ugly repeated partial fractions first."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Beta-Gamma Evaluation & Ostrogradsky",
        "walkthrough": [
            (
                r"Evaluate $I = \int_{0}^{\pi/2} \sin^{4}\theta \cos^{2}\theta\,d\theta$ via "
                r"$\frac{1}{2}B(p,q)$: match $2p - 1 = 4 \implies p = \frac{5}{2}$ and $2q - 1 = 2 "
                r"\implies q = \frac{3}{2}$."
            ),
            (
                r"Evaluate Gamma values using $\Gamma(n+1) = n\Gamma(n)$ and $\Gamma(\frac{1}{2}) = "
                r"\sqrt{\pi}$: $\Gamma\!\left(\frac{3}{2}\right) = \frac{1}{2}\sqrt{\pi}$, "
                r"$\Gamma\!\left(\frac{5}{2}\right) = \frac{3}{2}\cdot\frac{1}{2}\sqrt{\pi} = "
                r"\frac{3}{4}\sqrt{\pi}$, and $\Gamma(4) = 3! = 6$."
            ),
            (
                r"Combine: $I = \frac{1}{2}\cdot \frac{(3\sqrt{\pi}/4)(\sqrt{\pi}/2)}{6} = "
                r"\frac{1}{2}\cdot \frac{3\pi/8}{6} = \frac{\pi}{32}$."
            ),
            (
                r"Ostrogradsky on $\int \frac{dx}{(x^{2}+1)^{2}}$: set ansatz $\frac{Ax+B}{x^{2}+1} + "
                r"\int \frac{Cx+D}{x^{2}+1}\,dx$. Differentiating and matching numerators gives "
                r"$B = 0, A = \frac{1}{2}, C = 0, D = \frac{1}{2}$, yielding "
                r"$\frac{x}{2(x^{2}+1)} + \frac{1}{2}\arctan x + C$."
            ),
        ],
        "pitfall": (
            r"Never confuse $\Gamma(n)$ with $n!$: for positive integers, $\Gamma(n) = (n-1)!$, so "
            r"$\Gamma(4) = 3! = 6$, NOT $24$! Also never forget the front factor $\frac{1}{2}$ in "
            r"$\int_{0}^{\pi/2} \sin^{2p-1}\theta \cos^{2q-1}\theta\,d\theta = \frac{1}{2}B(p,q)$."
        ),
    },
    "8.1": {
        "intuition": (
            r"Forget memorizing triangles for every angle: draw a circle of radius $1$ centered at "
            r"$(0,0)$, walk $\theta$ radians around its rim, and your $(x, y)$ coordinates ARE "
            r"$(\cos\theta, \sin\theta)$. Radians measure actual arc length ($2\pi$ for a full lap), "
            r"which makes calculus clean, and the ASTC rule ('All Students Take Calculus') simply "
            r"tracks which coordinates $(x, y)$ are positive in each quadrant. Compound and "
            r"half-angle formulas all follow from rotating one step further around that unit circle."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Unit Circle Signs, Compound & Half Angles",
        "walkthrough": [
            (
                r"Compute $\cos(210^{\circ})$ via ASTC: $210^{\circ} = 180^{\circ} + 30^{\circ}$ "
                r"lands in Quadrant III where only Tangent/Cotangent are positive, so "
                r"$\cos(210^{\circ}) = -\cos(30^{\circ}) = -\frac{\sqrt{3}}{2}$."
            ),
            (
                r"Compute $\sin(75^{\circ})$ ($\frac{5\pi}{12}$ rad) using $75^{\circ} = "
                r"45^{\circ} + 30^{\circ}$: $\sin 45^{\circ}\cos 30^{\circ} + "
                r"\cos 45^{\circ}\sin 30^{\circ} = \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} + "
                r"\frac{\sqrt{2}}{2}\cdot\frac{1}{2} = \frac{\sqrt{6} + \sqrt{2}}{4} \approx 0.9659$."
            ),
            (
                r"Compute $\sin^{2}(15^{\circ})$ using the half-angle identity $\sin^{2}\theta = "
                r"\frac{1 - \cos(2\theta)}{2}$: $\sin^{2}(15^{\circ}) = \frac{1 - \cos 30^{\circ}}{2} "
                r"= \frac{1 - \sqrt{3}/2}{2} = \frac{2 - \sqrt{3}}{4} \approx 0.0670$."
            ),
        ],
        "pitfall": (
            r"Trig functions are NOT linear — never distribute $\sin(A + B)$ as $\sin A + \sin B$! "
            r"Take $A = B = 30^{\circ}$: $\sin(60^{\circ}) = \frac{\sqrt{3}}{2} \approx 0.866$, "
            r"whereas $\sin 30^{\circ} + \sin 30^{\circ} = \frac{1}{2} + \frac{1}{2} = 1$. Also "
            r"never plug degrees into $s = r\theta$ or $\frac{\sin\theta}{\theta} \to 1$."
        ),
    },
    "8.2": {
        "intuition": (
            r"Because sine and cosine repeat every $2\pi$ laps around the unit circle, a trig "
            r"equation like $\sin x = \frac{1}{2}$ has infinitely many solutions — first find all "
            r"angles in one lap $[0, 2\pi)$, then tack on multiples of $2\pi$. To define an inverse "
            r"function like $\arcsin(y)$ that gives back ONE unique angle, we restrict the circle to "
            r"a single half-lap where each output occurs once: $[-\frac{\pi}{2}, \frac{\pi}{2}]$ "
            r"for $\arcsin$ and $\arctan$, and $[0, \pi]$ for $\arccos$."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Trig Equations & Principal Inverse Values",
        "walkthrough": [
            (
                r"Solve $2\sin^{2}x - \sin x - 1 = 0$ on $[0, 2\pi)$: factor as "
                r"$(2\sin x + 1)(\sin x - 1) = 0$, giving $\sin x = 1$ or $\sin x = -\frac{1}{2}$."
            ),
            (
                r"Read all angles in $[0, 2\pi)$: $\sin x = 1$ gives $x = \frac{\pi}{2}$, while "
                r"$\sin x = -\frac{1}{2}$ (Quadrants III and IV) gives $x = \frac{7\pi}{6}$ and "
                r"$x = \frac{11\pi}{6}$. Adding $2n\pi$ yields the full infinite solution family."
            ),
            (
                r"Evaluate $\arcsin\!\left(\sin\frac{5\pi}{6}\right)$ and "
                r"$\arccos\!\left(\cos\!\left(-\frac{\pi}{3}\right)\right)$: $\sin\frac{5\pi}{6} = "
                r"\frac{1}{2}$, whose unique angle in $[-\frac{\pi}{2}, \frac{\pi}{2}]$ is "
                r"$\frac{\pi}{6}$; similarly $\cos\!\left(-\frac{\pi}{3}\right) = \frac{1}{2}$, "
                r"whose unique angle in $[0, \pi]$ is $+\frac{\pi}{3}$."
            ),
        ],
        "pitfall": (
            r"Never divide both sides of a trig equation by $\sin x$ or $\cos x$: in "
            r"$\sin 2x = \sin x$, cancelling $\sin x$ silently deletes every root where "
            r"$\sin x = 0$ ($x = n\pi$). Also never write $\arcsin(\sin\theta) = \theta$ blindly — "
            r"for $\theta = \frac{5\pi}{6}$, the answer is $\frac{\pi}{6}$, NOT $\frac{5\pi}{6}$!"
        ),
    },
    "8.3": {
        "intuition": (
            r"Euler's formula $e^{i\theta} = \cos\theta + i\sin\theta$ turns every oscillating wave "
            r"into the shadow of a point spinning smoothly around the unit circle in the Argand "
            r"plane. That single shift turns messy trig identities into easy power laws ($e^{ia}e^{ib} "
            r"= e^{i(a+b)}$) and turns adding two out-of-phase waves like $3\cos t + 4\sin t$ into "
            r"adding two perpendicular arrows head-to-tail by Pythagoras."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Triple-Angle & Argand Phasor Addition",
        "walkthrough": [
            (
                r"Derive $\cos 3\theta$ from $\operatorname{Re}(e^{i3\theta})$: expand "
                r"$(\cos\theta + i\sin\theta)^{3} = \cos^{3}\theta + 3i\cos^{2}\theta\sin\theta - "
                r"3\cos\theta\sin^{2}\theta - i\sin^{3}\theta$. Taking the real part and replacing "
                r"$\sin^{2}\theta = 1 - \cos^{2}\theta$ yields $4\cos^{3}\theta - 3\cos\theta$ "
                r"(check $\theta = 60^{\circ}$: $4(\frac{1}{8}) - 3(\frac{1}{2}) = -1 = \cos 180^{\circ}$)."
            ),
            (
                r"Collapse $3\cos t + 4\sin t$ via Argand phasors: note $\operatorname{Re}(e^{it}) "
                r"= \cos t$ and $\operatorname{Re}(-i e^{it}) = \sin t$, so $3\cos t + 4\sin t = "
                r"\operatorname{Re}((3 - 4i)e^{it})$."
            ),
            (
                r"Convert the phasor $Z = 3 - 4i$ to polar form: amplitude $|Z| = \sqrt{3^{2}+(-4)^{2}} "
                r"= 5$, phase $\phi = \arctan(4/3) \approx 0.927\text{ rad}$ with $Z = 5e^{-i\phi}$. "
                r"Thus $3\cos t + 4\sin t = 5\cos(t - \phi)$ (check $t = 0$: $5\cdot\frac{3}{5} = 3$)."
            ),
        ],
        "pitfall": (
            r"Never add amplitudes of sine and cosine waves directly: $3\cos t + 4\sin t$ reaches "
            r"a peak of $\sqrt{3^{2}+4^{2}} = 5$, NOT $3 + 4 = 7$, because $\cos t$ and $\sin t$ "
            r"are $90^{\circ}$ out of phase on the Argand plane!"
        ),
    },
    "9.1": {
        "intuition": (
            r"A vector is an arrow carrying both length and direction, independent of where you "
            r"draw it. Two products capture all 3D geometry: the dot product $\mathbf{a}\cdot\mathbf{b}$ "
            r"measures how much two arrows align (zero when perpendicular), while the cross product "
            r"$\mathbf{a}\times\mathbf{b}$ constructs a new arrow perpendicular to both whose "
            r"length equals the parallelogram's area. Combining both gives the scalar triple "
            r"product, measuring the signed volume of a 3D box."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Direction Cosines, Dot, Cross & Box Volume",
        "walkthrough": [
            (
                r"Take $\mathbf{a} = (1, 2, 2)$ and $\mathbf{b} = (2, -1, 2)$. Their lengths are "
                r"$|\mathbf{a}| = \sqrt{1+4+4} = 3$ and $|\mathbf{b}| = \sqrt{4+1+4} = 3$, giving "
                r"direction cosines for $\mathbf{a}$ of $(\frac{1}{3}, \frac{2}{3}, \frac{2}{3})$ "
                r"(check $\frac{1}{9} + \frac{4}{9} + \frac{4}{9} = 1$)."
            ),
            (
                r"Compute the dot product and angle: $\mathbf{a}\cdot\mathbf{b} = 1(2) + 2(-1) + "
                r"2(2) = 4$, so $\cos\theta = \frac{4}{3 \times 3} = \frac{4}{9}$."
            ),
            (
                r"Compute the cross product $\mathbf{a}\times\mathbf{b} = (2\cdot 2 - 2(-1),\; "
                r"2\cdot 2 - 1\cdot 2,\; 1(-1) - 2\cdot 2) = (6, 2, -5)$. Check orthogonality: "
                r"$\mathbf{a}\cdot(\mathbf{a}\times\mathbf{b}) = 6 + 4 - 10 = 0$."
            ),
            (
                r"Compute box volume with $\mathbf{c} = (1, 0, 1)$: $[\mathbf{a}\;\mathbf{b}\;\mathbf{c}] "
                r"= (\mathbf{a}\times\mathbf{b})\cdot\mathbf{c} = 6(1) + 2(0) - 5(1) = 1 \neq 0$, "
                r"giving volume $1$ and proving the three vectors are non-coplanar."
            ),
        ],
        "pitfall": (
            r"Never assume $\mathbf{b}\times\mathbf{a} = \mathbf{a}\times\mathbf{b}$ — cross "
            r"product is anti-commutative ($\mathbf{b}\times\mathbf{a} = -\mathbf{a}\times\mathbf{b}$). "
            r"Also never confuse scalar projection $\frac{\mathbf{a}\cdot\mathbf{b}}{|\mathbf{b}|}$ "
            r"with vector projection $\frac{\mathbf{a}\cdot\mathbf{b}}{|\mathbf{b}|^{2}}\mathbf{b}$."
        ),
    },
    "9.2": {
        "intuition": (
            r"A linear programming problem asks you to maximize profit or minimize cost inside a "
            r"fenced yard built from straight-line inequalities. Because the objective function is "
            r"a flat tilted plane, sliding it upward until it last touches the fenced polygon "
            r"always catches a sharp corner (or an edge joining two corners). That is the "
            r"Corner-Point Theorem: you never need to check infinitely many interior points — just "
            r"evaluate the objective at the polygon's vertices."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Solving an LPP via the Corner-Point Theorem",
        "walkthrough": [
            (
                r"Maximize $Z = 3x + 2y$ subject to $x + y \le 4$, $2x + y \le 6$, and "
                r"$x \ge 0, y \ge 0$."
            ),
            (
                r"Find all feasible corner points: the origin $(0,0)$; the $x$-intercept of "
                r"$2x + y = 6$ at $(3,0)$ (note $(4,0)$ fails $2(4)+0 = 8 > 6$); the $y$-intercept "
                r"of $x + y = 4$ at $(0,4)$; and the intersection of $x+y=4$ with $2x+y=6$, which "
                r"subtracts to $x = 2, y = 2$."
            ),
            (
                r"Evaluate $Z = 3x + 2y$ at every corner: $Z(0,0) = 0$, $Z(3,0) = 9$, "
                r"$Z(0,4) = 8$, and $Z(2,2) = 3(2) + 2(2) = 10$."
            ),
            (
                r"Conclude: the maximum feasible value is $Z_{\max} = 10$, achieved at $(2, 2)$."
            ),
        ],
        "pitfall": (
            r"Never test line intersections without verifying EVERY constraint! Here $(4,0)$ "
            r"gives $Z = 12$, yet it violates $2x + y \le 6$ ($8 > 6$) and is infeasible. Also, "
            r"if the feasible region is unbounded, check whether $Z$ can grow to $+\infty$ before "
            r"declaring a corner point optimal."
        ),
    },
    "9.3": {
        "intuition": (
            r"An orthogonal projection operator drops a perpendicular shadow of vector $\mathbf{v}$ "
            r"onto a subspace, leaving a residual error $\mathbf{v} - \mathbf{p}$ at $90^{\circ}$ "
            r"to the subspace — the geometric engine behind least-squares regression. Meanwhile, "
            r"LP Strong Duality pairs every maximization problem (the primal) with a mirror-image "
            r"minimization problem (the dual) pricing the resource constraints; at the optimum, "
            r"maximum primal profit equals minimum dual resource cost with zero gap."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Orthogonal Projection & LP Strong Duality",
        "walkthrough": [
            (
                r"Project $\mathbf{v} = (3, 4)$ onto the line spanned by $\mathbf{u} = (1, 2)$: "
                r"compute $\mathbf{u}\cdot\mathbf{u} = 1^{2} + 2^{2} = 5$ and "
                r"$\mathbf{u}\cdot\mathbf{v} = 1(3) + 2(4) = 11$."
            ),
            (
                r"Form the shadow $\mathbf{p} = \frac{11}{5}(1, 2) = (2.2, 4.4)$ and residual "
                r"$\mathbf{e} = \mathbf{v} - \mathbf{p} = (0.8, -0.4)$. Check perpendicularity: "
                r"$\mathbf{e}\cdot\mathbf{u} = 0.8(1) - 0.4(2) = 0$, and Pythagoras: "
                r"$|\mathbf{p}|^{2} + |\mathbf{e}|^{2} = \frac{121}{5} + \frac{4}{5} = 25 = "
                r"|\mathbf{v}|^{2}$."
            ),
            (
                r"Verify Strong Duality on the LPP from 9.2 ($\max Z = 3x + 2y$ s.t. $x+y \le 4$, "
                r"$2x+y \le 6$): the dual minimizes $W = 4y_{1} + 6y_{2}$ s.t. $y_{1} + 2y_{2} \ge 3$, "
                r"$y_{1} + y_{2} \ge 2$, $y_{1}, y_{2} \ge 0$. At $(y_{1}, y_{2}) = (1, 1)$, both "
                r"constraints hold ($3 \ge 3, 2 \ge 2$) and $W = 4(1) + 6(1) = 10 = Z_{\max}$."
            ),
        ],
        "pitfall": (
            r"Never forget to divide by $\mathbf{u}\cdot\mathbf{u}$ when projecting onto a "
            r"non-unit vector $\mathbf{u}$: writing $(\mathbf{u}\cdot\mathbf{v})\mathbf{u}$ "
            r"stretches the projection by $|\mathbf{u}|^{2}$ ($5\times$ too big above!). In "
            r"duality, remember $\le$ primal max constraints flip to $\ge$ dual min constraints."
        ),
    },
    "10.1": {
        "intuition": (
            r"Summary statistics compress a noisy cloud of numbers into two headline facts: where "
            r"the center sits (the mean) and how widely the points spread out around it (mean "
            r"deviation or variance). Shifting every measurement by $+c$ moves the center by $+c$ "
            r"without stretching the spread at all, whereas multiplying every measurement by $a$ "
            r"stretches standard deviation by $|a|$ and variance by $a^{2}$. When merging two "
            r"datasets, you cannot just average their variances — you must also account for how "
            r"far apart their group means sit."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: Variance, Linear Scaling & Pooled Variance",
        "walkthrough": [
            (
                r"For $X = \{2, 4, 6, 8\}$ ($n = 4$), the mean is $\bar{x} = \frac{2+4+6+8}{4} = 5$. "
                r"Deviations from $5$ are $(-3, -1, +1, +3)$, so mean deviation is "
                r"$\frac{3+1+1+3}{4} = 2$ and variance is $\sigma_{X}^{2} = "
                r"\frac{9+1+1+9}{4} = 5$ ($\sigma_{X} = \sqrt{5} \approx 2.236$)."
            ),
            (
                r"Scale $Y = 3X + 10 = \{16, 22, 28, 34\}$: the new mean is $\bar{y} = 3(5) + 10 "
                r"= 25$, while the variance scales by $3^{2}$ and ignores $+10$: $\sigma_{Y}^{2} = "
                r"9 \times 5 = 45$ (check: $\frac{9^{2}+3^{2}+3^{2}+9^{2}}{4} = \frac{180}{4} = 45$)."
            ),
            (
                r"Pool $A = \{2,4\}$ ($n_{1}=2, \bar{x}_{1}=3, \sigma_{1}^{2}=1$) and $B = \{6,8\}$ "
                r"($n_{2}=2, \bar{x}_{2}=7, \sigma_{2}^{2}=1$): overall mean is $\bar{x} = 5$, and "
                r"pooled variance is $\frac{2(1 + (3-5)^{2}) + 2(1 + (7-5)^{2})}{4} = "
                r"\frac{2(5) + 2(5)}{4} = 5$, matching $\{2,4,6,8\}$."
            ),
        ],
        "pitfall": (
            r"Never average two group variances directly when pooling groups with different means "
            r"($\frac{1+1}{2} = 1 \neq 5$ above because the between-group gap $n_{i}(\bar{x}_{i} "
            r"- \bar{x})^{2}$ was dropped)! Also never write $\operatorname{Var}(aX + b) = "
            r"a\operatorname{Var}(X) + b$ — the constant $b$ vanishes and $a$ becomes $a^{2}$."
        ),
    },
    "10.2": {
        "intuition": (
            r"A Moment Generating Function (MGF) $M_{X}(t) = E[e^{tX}]$ packs every moment "
            r"($E[X], E[X^{2}], E[X^{3}], \dots$) into one Taylor-series suitcase: each "
            r"derivative at $t = 0$ unpacks the next moment automatically. Meanwhile, the Law of "
            r"Total Variance (Eve's Law) splits total uncertainty across subgroups into two clean "
            r"pieces: the average noise INSIDE each subgroup plus the jumpiness BETWEEN subgroup "
            r"averages."
        ),
        "walkthrough_title": "Step-by-Step Walkthrough: MGF Moments & Law of Total Variance",
        "walkthrough": [
            (
                r"For a fair coin $X \in \{0, 1\}$ ($P(X=0)=P(X=1)=\frac{1}{2}$), the MGF is "
                r"$M_{X}(t) = \frac{1}{2}e^{0} + \frac{1}{2}e^{t} = \frac{1 + e^{t}}{2}$."
            ),
            (
                r"Differentiate and evaluate at $t = 0$: $M_{X}'(t) = \frac{e^{t}}{2} \implies "
                r"E[X] = M_{X}'(0) = \frac{1}{2}$, and $M_{X}''(t) = \frac{e^{t}}{2} \implies "
                r"E[X^{2}] = M_{X}''(0) = \frac{1}{2}$, giving $\operatorname{Var}(X) = "
                r"\frac{1}{2} - \left(\frac{1}{2}\right)^{2} = \frac{1}{4}$."
            ),
            (
                r"Verify $\operatorname{Var}(X) = E[\operatorname{Var}(X \mid J)] + "
                r"\operatorname{Var}(E[X \mid J])$ by picking Jar 1 ($\{0,2\}$) or Jar 2 ($\{10,12\}$) "
                r"with equal probability $\frac{1}{2}$: inside each jar, variance is $1$, so "
                r"$E[\operatorname{Var}(X \mid J)] = 1$."
            ),
            (
                r"Conditional means are $1$ (Jar 1) and $11$ (Jar 2), averaging to $6$, so "
                r"$\operatorname{Var}(E[X \mid J]) = \frac{(1-6)^{2} + (11-6)^{2}}{2} = 25$. Total "
                r"variance is $1 + 25 = 26$ (check directly on $\{0,2,10,12\}$: "
                r"$\frac{36+16+16+36}{4} = 26$)."
            ),
        ],
        "pitfall": (
            r"Never forget to plug in $t = 0$ after differentiating an MGF: $M_{X}'(t)$ is a "
            r"function of $t$, whereas $E[X] = M_{X}'(0)$ is a number! And never approximate "
            r"total variance by $E[\operatorname{Var}(X \mid J)]$ alone — ignoring "
            r"$\operatorname{Var}(E[X \mid J])$ drops $25$ out of $26$ in the two-jar example."
        ),
    },
}
