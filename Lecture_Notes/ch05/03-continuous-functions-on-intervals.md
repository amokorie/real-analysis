# 5.3 · Continuous Functions on Intervals

<!--PHOTO-->
```{figure} figures/photo_0503.jpg
:alt: Fountains in Centennial Olympic Park with the Atlanta skyline behind
:width: 60%
:align: center

Photo: Scott Ehardt, public domain, via Wikimedia Commons.
```
<!--/PHOTO-->





This section proves the theorems that make continuity useful. On a closed bounded interval $[a, b]$, a continuous function is bounded, it attains a largest and a smallest value, and it takes every value between any two of its values. The last fact gives the bisection method, which finds roots with a guaranteed error bound. Every one of these proofs uses the completeness of $\R$, through Bolzano–Weierstrass or nested intervals.

## 5.3.0 Objectives

**You will understand**

- the Boundedness Theorem and the Maximum–Minimum Theorem, and why each hypothesis (closed, bounded, continuous) is needed;
- the Location of Roots Theorem and Bolzano's Intermediate Value Theorem;
- that a continuous function maps a closed bounded interval onto a closed bounded interval.

**You will be able to**

- prove the Boundedness and Maximum–Minimum Theorems with Bolzano–Weierstrass;
- apply the Intermediate Value Theorem to show that equations have solutions;
- run bisection with a guaranteed error $\frac{b - a}{2^n}$;
- find the extreme values and threshold crossings of a fitted seasonal model in Python, and of a piecewise-linear curve through data.

## 5.3.1 Motivation: when does it first reach 90°F?

The fitted seasonal model of Atlanta's daily maximum temperature (Section 4.2) is below $30^\circ$C on day 60 and above it on day 200 {cite}`ghcnd_v3`. Is there a day when the model equals exactly $30^\circ$C? Intuitively yes, because the curve cannot jump over $30$. The Intermediate Value Theorem makes this a theorem, and the bisection method finds the crossing: about day 150 (late May). The same reasoning applies to the piecewise-linear curve through each year's data: in 2015 it first reached $32.2^\circ$C ($90^\circ$F) during day 164. The Maximum–Minimum Theorem guarantees that the model has a hottest and a coldest point in the year.

## 5.3.2 Boundedness and extreme values

```{prf:definition} Bounded function; absolute maximum
:label: def-bounded-function
$f : A \to \R$ is **bounded on $A$** if there is $M > 0$ with $|f(x)| \le M$ for all $x \in A$. $f$ has an **absolute maximum** on $A$ at $x^* \in A$ if $f(x^*) \ge f(x)$ for all $x \in A$, and an **absolute minimum** at $x_* \in A$ if $f(x_*) \le f(x)$ for all $x \in A$.
```

```{prf:theorem} Boundedness Theorem
:label: thm-boundedness
If $f : [a, b] \to \R$ is continuous on $[a, b]$, then $f$ is bounded on $[a, b]$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $f$ is not bounded. For each $n$ there is $x_n \in [a, b]$ with $|f(x_n)| > n$. | Negation of bounded |
| 2 | $(x_n)$ is bounded, so a subsequence $x_{n_r}$ converges to some $x$. | Bolzano–Weierstrass |
| 3 | $a \le x_{n_r} \le b$ for all $r$, so $x \in [a, b]$. | Limits preserve weak inequalities |
| 4 | $f(x_{n_r}) \to f(x)$, so $(f(x_{n_r}))$ is bounded. | Continuity at $x$; convergent sequences are bounded |
| 5 | But $|f(x_{n_r})| > n_r \ge r$, so it is unbounded. Contradiction. | Step 1 |

$\blacksquare$

```{prf:theorem} Maximum–Minimum Theorem
:label: thm-max-min
If $f : [a, b] \to \R$ is continuous on $[a, b]$, then $f$ has an absolute maximum and an absolute minimum on $[a, b]$.
```

*Proof.* By the Boundedness Theorem, $s^* := \sup f([a, b])$ exists. For each $n$, $s^* - \frac1n$ is not an upper bound, so some $x_n \in [a, b]$ has $s^* - \frac1n < f(x_n) \le s^*$. By Bolzano–Weierstrass, a subsequence $x_{n_r} \to x^* \in [a, b]$. By continuity, $f(x_{n_r}) \to f(x^*)$, and by the Squeeze Theorem $f(x_{n_r}) \to s^*$. So $f(x^*) = s^*$. The minimum follows by applying this to $-f$. $\blacksquare$

All three hypotheses matter:

- **Closed:** $f(x) = x$ on $(0, 1)$ is bounded but has no maximum or minimum.
- **Bounded interval:** $f(x) = x$ on $[0, \infty)$ is unbounded.
- **Continuous:** $f(x) := \frac1x$ for $x \in (0, 1]$, $f(0) := 0$ is unbounded on $[0, 1]$.

## 5.3.3 Roots and intermediate values

```{prf:theorem} Location of Roots Theorem
:label: thm-location-roots
Let $f : [a, b] \to \R$ be continuous with $f(a) < 0 < f(b)$ (or $f(a) > 0 > f(b)$). Then there is $c \in (a, b)$ with $f(c) = 0$.
```

*Proof (bisection).* Let $I_1 := [a, b]$. Given $I_n = [a_n, b_n]$ with $f(a_n) < 0 \le f(b_n)$, let $m := \frac{a_n + b_n}{2}$. If $f(m) \ge 0$, let $I_{n+1} := [a_n, m]$; otherwise $I_{n+1} := [m, b_n]$. (If $f(m) = 0$ at some step we are done.) The intervals are nested with lengths $\frac{b - a}{2^{n-1}} \to 0$, so by the Nested Intervals Property they share exactly one point $c$, and $a_n \to c$, $b_n \to c$. By continuity and {prf:ref}`thm-limit-order`: $f(c) = \lim f(a_n) \le 0$ and $f(c) = \lim f(b_n) \ge 0$. So $f(c) = 0$. $\blacksquare$

The proof is an algorithm. After $n$ halvings, the root lies in an interval of length $\frac{b - a}{2^n}$, so its midpoint is within $\frac{b - a}{2^{n+1}}$ of a root.

```{prf:theorem} Bolzano's Intermediate Value Theorem
:label: thm-ivt
Let $I$ be an interval and $f : I \to \R$ continuous on $I$. If $a, b \in I$ and $k$ lies strictly between $f(a)$ and $f(b)$, then there is $c$ between $a$ and $b$ with $f(c) = k$.
```

*Proof.* Apply {prf:ref}`thm-location-roots` to $g(x) := f(x) - k$ on the interval with endpoints $a$ and $b$. $\blacksquare$

```{prf:corollary} Continuous images of closed bounded intervals
:label: cor-image-interval
If $f : [a, b] \to \R$ is continuous, then $f([a, b]) = [m, M]$, where $m$ and $M$ are the absolute minimum and maximum values of $f$ on $[a, b]$.
```

*Proof.* $f([a, b]) \subseteq [m, M]$ by definition, $m$ and $M$ are attained ({prf:ref}`thm-max-min`), and every value between them is attained ({prf:ref}`thm-ivt`). $\blacksquare$

More generally, a continuous function maps any interval onto an interval (B&S call this the Preservation of Intervals Theorem), but an open interval may map onto a closed one: $\sin$ maps $(0, 2\pi)$ onto $[-1, 1]$.

```{prf:example} Odd-degree polynomials have roots
:label: ex-odd-poly
$p(x) = x^3 - 5x + 1$ has $p(0) = 1 > 0$ and $p(1) = -3 < 0$, so it has a root in $(0, 1)$. It also has $p(-3) = -11 < 0 < p(-2) = 3$ and $p(2) = -1 < 0 < p(3) = 13$, so it has three real roots. Every polynomial of odd degree has at least one real root, because its values have opposite signs for large positive and large negative $x$.
```

## 5.3.4 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Using the theorems on open intervals or for discontinuous functions.** The Maximum–Minimum Theorem fails for $x$ on $(0, 1)$, and the Intermediate Value Theorem fails for $\operatorname{sgn}$ on $[-1, 1]$ (it never takes the value $\frac12$).

**Reading the IVT backwards.** The IVT says the value is attained, not where, and not that it is attained only once. The seasonal model crosses $30^\circ$C twice in a year.

**Applying the IVT to data.** A data table has no values between observations. The IVT applies to a continuous interpolation or model, and the crossing time it gives depends on that modeling choice.

**Confusing "existence" with "computation."** The Maximum–Minimum Theorem says a maximum exists. Finding it is a separate problem; a grid search can miss a narrow peak.
```

## 5.3.5 Quick Check

1. Does $f(x) = \frac{1}{1 + x^2}$ have a maximum on $\R$? A minimum?
2. Show that $x^5 + x - 1 = 0$ has a root in $(0, 1)$.
3. How many bisection steps on $[0, 1]$ guarantee an interval of length less than $10^{-6}$?
4. Give a continuous function on $[0, 1]$ whose maximum is attained at infinitely many points.

````{admonition} Answers to Quick Checks
:class: dropdown
1. Maximum $1$ at $x = 0$. No minimum: the values approach $0$ but never reach it.
2. $f(0) = -1 < 0 < 1 = f(1)$.
3. $2^{-n} < 10^{-6}$ needs $n \ge 20$ ($2^{20} = 1{,}048{,}576$).
4. A constant function, or $\min\{1, 2x\}$, whose maximum $1$ is attained at every point of $[\frac12, 1]$.
````

## 5.3.6 Now do it in Python

```python
import math
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
t = np.arange(1, len(d) + 1, dtype=float)
w = 2 * math.pi / 365.25
X = np.column_stack([np.ones_like(t), np.cos(w * t), np.sin(w * t)])
coef, *_ = np.linalg.lstsq(X, d.TMAX_C.to_numpy(), rcond=None)
a, b, c = (float(v) for v in coef)
M = lambda s: a + b * math.cos(w * s) + c * math.sin(w * s)
A, phi = math.hypot(b, c), math.atan2(c, b)
print(f"M(x) = {a:.3f} + {A:.3f} cos(w x {-phi:+.4f}); on [0, 365.25]: max {a + A:.3f} at x = {(phi / w) % 365.25:.2f}, min {a - A:.3f} at x = {((phi + math.pi) / w) % 365.25:.2f}")
grid = np.linspace(0, 365.25, 100001)
vals = np.array([M(s) for s in grid])
print(f"grid check: max {vals.max():.3f} at x = {grid[vals.argmax()]:.2f}, min {vals.min():.3f} at x = {grid[vals.argmin()]:.2f}")

# Bisection: f(x) = M(x) - 30 changes sign on [60, 200]
def bisect(f, lo, hi, n):
    assert f(lo) * f(hi) < 0
    for _ in range(n):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return lo, hi
f = lambda s: M(s) - 30
print(f"f(60) = {f(60):.3f}, f(200) = {f(200):.3f}")
for n in [5, 10, 20, 30]:
    lo, hi = bisect(f, 60, 200, n)
    print(f"after {n} halvings: root in [{lo:.8f}, {hi:.8f}], width {hi - lo:.2e}")
lo, _ = bisect(f, 200, 340, 40)
print(f"the model falls back through 30 C at x = {lo:.3f} (by bisection on [200, 340])")

# Piecewise-linear interpolation of the data is continuous on [1, 365]: first crossing of 32.2 C (90 F) each year
d["year"] = d.Date.dt.year
for yr in [2015, 2019, 2024]:
    yy = d[d.year == yr].TMAX_C.to_numpy()
    k = int(np.argmax(yy >= 32.2))
    frac = (32.2 - yy[k - 1]) / (yy[k] - yy[k - 1])
    print(f"{yr}: day {k} has {yy[k - 1]}, day {k + 1} has {yy[k]}; the interpolated curve first reaches 32.2 at day {k + frac:.2f}")
```

Output:

```text
M(x) = 23.621 + 9.600 cos(w x +2.8576); on [0, 365.25]: max 33.221 at x = 199.13, min 14.021 at x = 16.51
grid check: max 33.221 at x = 199.13, min 14.021 at x = 16.51
f(60) = -13.415, f(200) = 3.220
after 5 halvings: root in [147.50000000, 151.87500000], width 4.38e+00
after 10 halvings: root in [149.96093750, 150.09765625], width 1.37e-01
after 20 halvings: root in [150.06841660, 150.06855011], width 1.34e-04
after 30 halvings: root in [150.06854972, 150.06854985], width 1.30e-07
the model falls back through 30 C at x = 248.198 (by bisection on [200, 340])
2015: day 164 has 31.7, day 165 has 33.3; the interpolated curve first reaches 32.2 at day 164.31
2019: day 141 has 31.7, day 142 has 32.8; the interpolated curve first reaches 32.2 at day 141.45
2024: day 144 has 31.1, day 145 has 32.2; the interpolated curve first reaches 32.2 at day 145.00
```

**Reading the output.**

- Written as $M(x) = 23.621 + 9.600 \cos(\omega x + 2.8576)$, the seasonal model has its maximum $33.22^\circ$C at about day $199$ of the cycle (mid-July) and its minimum $14.02^\circ$C at about day $16.5$ (mid-January). A grid of 100,001 points agrees. The Maximum–Minimum Theorem guaranteed both exist; the formula found them.
- $M(60) - 30 < 0 < M(200) - 30$, so by the Location of Roots Theorem the model crosses $30^\circ$C in $(60, 200)$. Bisection pins the crossing to about day $150.0685$ (around May 30), halving the bracket each step: width $1.3 \times 10^{-7}$ after 30 steps, exactly $\frac{140}{2^{30}}$. The model falls back through $30^\circ$C at about day $248.2$ (early September).
- In the data, the piecewise-linear curve first reaches $32.2^\circ$C ($90^\circ$F) at day $164.31$ in 2015, $141.45$ in 2019 and exactly day $145$ in 2024 (when an observation equals $32.2$). The fractional part is a product of the interpolation, not of the measurements.

```{admonition} Data Science Connection
:class: tip
**Thresholds and crossing times.** "When does the temperature first exceed 90°F?" and "when did prices first double?" are root-finding questions for a continuous model. The IVT guarantees that a crossing exists, and bisection finds it with a known error bound. Report which continuous model was used, because the answer depends on it.

**Bisection versus faster methods.** Bisection is slow (one binary digit per step) but it cannot fail on a continuous function with a sign change. Faster methods such as Newton's method can diverge. Many libraries combine them, falling back to bisection when needed.

**Optimization needs compactness.** In model fitting, the guarantee that a best parameter exists often comes from the Maximum–Minimum Theorem on a closed bounded parameter set. On an open or unbounded set, the "best" value may be approached and never attained.
```

```{admonition} Looking Ahead
:class: seealso
Section 5.4 shows that continuous functions on $[a, b]$ are also *uniformly* continuous, a fourth consequence of compactness. Section 5.5 reproves this section's theorems with gauges, and Section 5.6 combines the IVT with monotonicity to construct continuous inverse functions.
```

## 5.3.7 Exercises

### Quick Check

1. Show that $\cos x = x$ has a solution in $\left(0, \frac\pi2\right)$.
2. Find the maximum and minimum of $f(x) = x^2 - 2x$ on $[0, 3]$.

````{admonition} Answers
:class: dropdown
1. $g(x) = \cos x - x$: $g(0) = 1 > 0$, $g\left(\frac\pi2\right) = -\frac\pi2 < 0$. 2. $f(x) = (x - 1)^2 - 1$: minimum $-1$ at $x = 1$, maximum $3$ at $x = 3$.
````

### Basic Practice

3. Show that every polynomial of odd degree has at least one real root.
4. Let $f : [0, 1] \to [0, 1]$ be continuous. Prove that $f$ has a **fixed point**: $f(c) = c$ for some $c$. *(Apply the IVT to $f(x) - x$.)*
5. Give examples showing that the Boundedness Theorem fails if $[a, b]$ is replaced by $(a, b]$, by $[a, \infty)$, or if continuity fails at one point.
6. Use bisection by hand for four steps to approximate $\sqrt 3$ as a root of $x^2 - 3$ on $[1, 2]$. Give the error bound.

````{admonition} Solution to Exercise 4
:class: dropdown
Let $g(x) := f(x) - x$, continuous on $[0, 1]$. $g(0) = f(0) \ge 0$ and $g(1) = f(1) - 1 \le 0$. If either is $0$ we are done; otherwise $g(0) > 0 > g(1)$, and the Location of Roots Theorem gives $c$ with $g(c) = 0$.
````

### Intermediate Practice

7. Let $f$ be continuous on $[a, b]$ with $f(x) > 0$ for all $x$. Prove there is $\alpha > 0$ with $f(x) \ge \alpha$ for all $x \in [a, b]$. Is this true on $(a, b)$?
8. (Universal chord) Let $f$ be continuous on $[0, 1]$ with $f(0) = f(1)$. Prove there is $c \in [0, \frac12]$ with $f(c) = f(c + \frac12)$.
9. Prove that a continuous function $f : \R \to \R$ taking only rational values is constant.
10. Let $f$ be continuous on $[a, b]$ and $x_1, \ldots, x_n \in [a, b]$. Show there is $c$ with $f(c) = \frac{1}{n}\sum_{k=1}^n f(x_k)$.

### Valid or invalid argument?

11. *"Claim: $f(x) = \frac{1}{x}$ takes the value $0$ on $[-1, 1]$. Proof: $f(-1) = -1 < 0 < 1 = f(1)$, so by the IVT $f(c) = 0$ for some $c$."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** $f$ is not defined at $0$, so it is not continuous on the interval $[-1, 1]$, and the IVT does not apply. In fact $\frac1x \neq 0$ for all $x$.
````

### Counterexample hunt

12. Find a function on $[0, 1]$ that has the intermediate value property (takes every value between any two of its values) but is not continuous.

### Is it true?

13. Decide, and prove or disprove: (a) a continuous function on $(0, 1)$ that is bounded attains its supremum; (b) if $f$ is continuous on $[a, b]$ and $f(a) f(b) < 0$, then $f$ has exactly one root; (c) if $f$ is continuous on $\R$ and $\lim_{x \to \pm\infty} f(x) = 0$, then $f$ attains a maximum or a minimum.

### Python Practice

14. For each year 2015–2024, find when the piecewise-linear curve through the daily maxima first reaches $32.2^\circ$C. Is there a trend? Explain why ten years of data cannot settle the question.
15. Write a bisection function that stops when the bracket is shorter than a tolerance, and count the steps needed for $10^{-12}$ on $[60, 200]$. Compare with the formula $\lceil \log_2(140 / 10^{-12}) \rceil$.

### Challenge

16. Prove the Maximum–Minimum Theorem without Bolzano–Weierstrass, using the supremum of $\{x \in [a, b] : f \text{ is bounded on } [a, x]\}$.
17. Let $f : [0, 1] \to \R$ be continuous and one-to-one. Prove that $f$ is strictly monotone. *(Use the IVT.)*

## 5.3.8 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why a continuous temperature model must hit exactly $30^\circ$C somewhere between a day when it is $16.6^\circ$C and a day when it is $33.2^\circ$C, and why this argument does not work for the raw daily table. Then explain, using $f(x) = x$ on $(0, 1)$, why "closed" matters in the Maximum–Minimum Theorem.
```

## 5.3.9 Summary

A continuous function on a closed bounded interval $[a, b]$ is bounded and attains an absolute maximum and minimum; the proofs use Bolzano–Weierstrass, and each hypothesis is necessary. If a continuous function changes sign on $[a, b]$, it has a root there, and bisection locates it within $\frac{b - a}{2^n}$ after $n$ steps. More generally, a continuous function on an interval takes every value between any two of its values (Bolzano's IVT), and it maps $[a, b]$ onto $[m, M]$. Applied to fitted models and interpolated data, these theorems justify threshold-crossing times and extreme values, which depend on the continuous model chosen.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §5.3, "Continuous Functions on Intervals," pp. 134–141 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §5.4, "Compactness and Extreme Values," pp. 124–127 (Extreme Value Theorem 5.4.4), and §5.6, "The Intermediate Value Theorem," pp. 133–135 {cite}`davidson_donsig_2002`.
