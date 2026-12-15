# 5.4 · Uniform Continuity

<!--PHOTO-->
```{figure} figures/photo_0504.jpg
:alt: An anemometer measuring wind speed
:width: 36%
:align: center

Photo: Stefan Kühn, CC BY 3.0, via Wikimedia Commons.
```
<!--/PHOTO-->





In Section 5.1, the $\delta$ that keeps a temperature curve within $1^\circ$C changed a lot from day to day. Sometimes that does not matter, and sometimes it does: a single tolerance for timing errors, a single grid spacing for a computation, or a single sampling rate for a sensor needs one $\delta$ that works *everywhere*. That is **uniform continuity**. This section defines it, shows that it can fail for continuous functions on open or unbounded intervals, and proves that it always holds on closed bounded intervals.

## 5.4.0 Objectives

**You will understand**

- the difference between continuity ($\delta$ may depend on the point) and uniform continuity (one $\delta$ for all points);
- why continuous functions on closed bounded intervals are uniformly continuous;
- Lipschitz functions, and why they are uniformly continuous;
- that uniformly continuous functions on $[a, b]$ can be approximated uniformly by step and piecewise-linear functions.

**You will be able to**

- prove uniform continuity with a single $\delta(\varepsilon)$, and disprove it with two sequences;
- show that $\frac1x$ on $(0, 1]$ and $x^2$ on $\R$ are continuous but not uniformly continuous;
- compute Lipschitz constants of piecewise-linear curves through data in Python, and explain how one shock changes the uniform $\delta$.

## 5.4.1 Motivation: one tolerance for the whole record

Suppose a sensor's clock may be off by up to $\delta$ days, and you want every interpolated reading to be off by less than $1^\circ$C as a result. For the piecewise-linear curve through Atlanta's 2015–2024 daily maxima, the steepest segment is a drop of $15.0^\circ$C in one day, from April 7 to April 8, 2023 {cite}`ghcnd_v3`. One $\delta$ that works everywhere is $\frac{1}{15} \approx 0.067$ day, about 1.6 hours. That single number is a **uniform** $\delta$. It exists because the curve's slope is bounded. For a function like $\frac1x$ near $0$, no single $\delta$ works.

## 5.4.2 Definition

```{prf:definition} Uniform continuity
:label: def-uniform-continuity
$f : A \to \R$ is **uniformly continuous on $A$** if for every $\varepsilon > 0$ there is $\delta(\varepsilon) > 0$ such that

$$
x, u \in A \text{ and } |x - u| < \delta(\varepsilon) \implies |f(x) - f(u)| < \varepsilon.
$$
```

Compare with continuity on $A$: for every $u \in A$ and $\varepsilon > 0$ there is $\delta(\varepsilon, u)$. In uniform continuity the order of the quantifiers changes: $\delta$ is chosen before $u$, so it cannot depend on $u$. Every uniformly continuous function is continuous.

```{prf:theorem} Nonuniform Continuity Criteria
:label: thm-nonuniform
$f : A \to \R$ is **not** uniformly continuous on $A$ if and only if there are $\varepsilon_0 > 0$ and sequences $(x_n)$, $(u_n)$ in $A$ with $x_n - u_n \to 0$ and $|f(x_n) - f(u_n)| \ge \varepsilon_0$ for all $n$.
```

*Proof.* Negating the definition: there is $\varepsilon_0$ such that for each $\delta = \frac1n$ some $x_n, u_n$ have $|x_n - u_n| < \frac1n$ but $|f(x_n) - f(u_n)| \ge \varepsilon_0$. The converse is direct. $\blacksquare$

```{prf:example} Continuous but not uniformly continuous
:label: ex-not-uniform
1. $f(x) = \frac1x$ on $(0, 1]$. At $c$, the largest workable $\delta$ for $\varepsilon$ is $\frac{\varepsilon c^2}{1 + \varepsilon c}$, which tends to $0$ as $c \to 0$. With sequences: $x_n = \frac1n$, $u_n = \frac{1}{n+1}$ have $x_n - u_n \to 0$ but $|f(x_n) - f(u_n)| = 1$.
2. $g(x) = x^2$ on $\R$. With $x_n = n + \frac1n$, $u_n = n$: $x_n - u_n \to 0$ but $g(x_n) - g(u_n) = 2 + \frac{1}{n^2} > 2$.
3. $x^2$ *is* uniformly continuous on $[0, b]$: $|x^2 - u^2| = |x + u|\,|x - u| \le 2b|x - u|$, so $\delta = \frac{\varepsilon}{2b}$ works.
```

## 5.4.3 The Uniform Continuity Theorem

```{prf:theorem} Uniform Continuity Theorem
:label: thm-uniform-continuity
If $f : [a, b] \to \R$ is continuous on $[a, b]$, then $f$ is uniformly continuous on $[a, b]$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose not. There are $\varepsilon_0 > 0$ and $x_n, u_n \in [a, b]$ with $|x_n - u_n| < \frac1n$ and $|f(x_n) - f(u_n)| \ge \varepsilon_0$. | {prf:ref}`thm-nonuniform` |
| 2 | A subsequence $x_{n_k}$ converges to some $z \in [a, b]$. | Bolzano–Weierstrass; $[a, b]$ closed |
| 3 | $u_{n_k} \to z$ as well. | $|u_{n_k} - z| \le |u_{n_k} - x_{n_k}| + |x_{n_k} - z|$ |
| 4 | $f(x_{n_k}) \to f(z)$ and $f(u_{n_k}) \to f(z)$, so $|f(x_{n_k}) - f(u_{n_k})| \to 0$. | Continuity at $z$ |
| 5 | This contradicts $|f(x_{n_k}) - f(u_{n_k})| \ge \varepsilon_0$. | Step 1 |

$\blacksquare$

The theorem explains why examples 1 and 2 needed an open or unbounded domain.

## 5.4.4 Lipschitz functions

```{prf:definition} Lipschitz function
:label: def-lipschitz
$f : A \to \R$ is a **Lipschitz function** on $A$ if there is a constant $K > 0$ with $|f(x) - f(u)| \le K|x - u|$ for all $x, u \in A$.
```

```{prf:theorem} Lipschitz implies uniformly continuous
:label: thm-lipschitz-uniform
A Lipschitz function with constant $K$ is uniformly continuous, with $\delta(\varepsilon) = \frac{\varepsilon}{K}$.
```

The converse is false: $\sqrt x$ on $[0, 1]$ is uniformly continuous (by {prf:ref}`thm-uniform-continuity`) but not Lipschitz, since $\frac{\sqrt x - 0}{x - 0} = \frac{1}{\sqrt x}$ is unbounded near $0$.

A piecewise-linear function through points $(t_0, y_0), \ldots, (t_n, y_n)$ is Lipschitz, with constant equal to its largest absolute slope $\max_k \frac{|y_{k+1} - y_k|}{t_{k+1} - t_k}$ (Exercise 7). This is the constant computed from the data below.

## 5.4.5 Approximation

```{prf:theorem} Approximation by step and piecewise-linear functions
:label: thm-approximation
Let $f$ be continuous on $[a, b]$ and $\varepsilon > 0$.

1. There is a step function $s$ on $[a, b]$ with $|f(x) - s(x)| < \varepsilon$ for all $x \in [a, b]$.
2. There is a continuous piecewise-linear function $g$ on $[a, b]$ with $|f(x) - g(x)| < \varepsilon$ for all $x \in [a, b]$.
```

*Proof idea.* Take $\delta(\varepsilon)$ from uniform continuity and divide $[a, b]$ into pieces of length less than $\delta$. On each piece, $f$ varies by less than $\varepsilon$, so replacing $f$ by its value at the left endpoint (step function) or by the chord between the endpoints (piecewise-linear) is within $\varepsilon$. $\blacksquare$

The **Weierstrass Approximation Theorem** goes further: a continuous function on $[a, b]$ can be approximated uniformly by polynomials. Its proof is beyond this section.

## 5.4.6 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Letting $\delta$ depend on the point.** If your $\delta$ formula contains $c$ (or $u$), you have proved continuity, not uniform continuity, unless you can bound it below by a positive constant.

**Thinking bounded implies uniformly continuous.** $\sin\frac1x$ on $(0, 1]$ is bounded and continuous but not uniformly continuous.

**Thinking unbounded rules it out.** $f(x) = x$ on $\R$ is unbounded and uniformly continuous.

**Forgetting the hypotheses of the theorem.** The Uniform Continuity Theorem needs a closed bounded interval. On $(0, 1]$ or $[0, \infty)$, check directly.
```

## 5.4.7 Quick Check

1. Is $f(x) = 3x + 2$ uniformly continuous on $\R$? Give $\delta(\varepsilon)$.
2. Is $f(x) = \frac{1}{x}$ uniformly continuous on $[1, \infty)$?
3. Is $f(x) = \sin x$ Lipschitz on $\R$?
4. Is $f(x) = x^3$ uniformly continuous on $[-2, 2]$? On $\R$?

````{admonition} Answers to Quick Checks
:class: dropdown
1. Yes, $\delta = \frac\varepsilon3$.
2. Yes: $\left|\frac1x - \frac1u\right| = \frac{|x - u|}{xu} \le |x - u|$, so it is Lipschitz with $K = 1$.
3. Yes, with $K = 1$, since $|\sin x - \sin u| \le |x - u|$.
4. Yes on $[-2, 2]$ (closed bounded interval; also Lipschitz with $K = 12$). No on $\R$: try $x_n = n + \frac1n$, $u_n = n$.
````

## 5.4.8 Now do it in Python

```python
import numpy as np
import pandas as pd

# 1. f(x) = 1/x on (0, 1]: the best delta at c for eps is eps c^2 / (1 + eps c)  -> 0 as c -> 0
eps = 0.1
for c in [1, 0.1, 0.01, 0.001]:
    print(f"1/x, eps = {eps}, c = {c}: largest delta = {eps * c * c / (1 + eps * c):.3e}")
# 2. g(x) = x^2: on [0, b], delta = eps / (2b) works for every c; on R no single delta works
for b in [1, 10, 100]:
    print(f"x^2 on [0, {b}]: Lipschitz constant 2b = {2 * b}, uniform delta for eps = 0.1: {0.1 / (2 * b):.1e}")
for c in [10, 1000, 1e5]:
    print(f"x^2 at c = {c:g}: |(c + 0.001)^2 - c^2| = {(c + 0.001) ** 2 - c ** 2:.4f}")

# 3. Piecewise-linear interpolations are Lipschitz: constant = largest |slope|
d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
s = np.abs(np.diff(d.TMAX_C.to_numpy()))
k = int(s.argmax())
print(f"TMAX interpolation 2015-2024: Lipschitz constant K = {s.max():.1f} C/day, from {d.Date[k].date()} ({d.TMAX_C[k]}) to {d.Date[k + 1].date()} ({d.TMAX_C[k + 1]})")
print(f"uniform delta for eps = 1 C: {1 / s.max():.4f} days; 99th percentile of |slope|: {np.quantile(s, 0.99):.1f} C/day")

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna().reset_index(drop=True)
r = c.CPI.diff().abs().to_numpy()[1:]
for start, end in [("1947-01", "2007-12"), ("1947-01", "2026-11")]:
    m = (c.Month[1:] >= start) & (c.Month[1:] <= end)
    rr = r[m.to_numpy()]
    i = int(np.argmax(np.where(m.to_numpy(), r, -1)))
    print(f"CPI interpolation {start} to {end}: Lipschitz constant {rr.max():.3f} index points/month (at {c.Month[i + 1]}); uniform delta for eps = 0.5: {0.5 / rr.max():.3f} months")
```

Output:

```text
1/x, eps = 0.1, c = 1: largest delta = 9.091e-02
1/x, eps = 0.1, c = 0.1: largest delta = 9.901e-04
1/x, eps = 0.1, c = 0.01: largest delta = 9.990e-06
1/x, eps = 0.1, c = 0.001: largest delta = 9.999e-08
x^2 on [0, 1]: Lipschitz constant 2b = 2, uniform delta for eps = 0.1: 5.0e-02
x^2 on [0, 10]: Lipschitz constant 2b = 20, uniform delta for eps = 0.1: 5.0e-03
x^2 on [0, 100]: Lipschitz constant 2b = 200, uniform delta for eps = 0.1: 5.0e-04
x^2 at c = 10: |(c + 0.001)^2 - c^2| = 0.0200
x^2 at c = 1000: |(c + 0.001)^2 - c^2| = 2.0000
x^2 at c = 100000: |(c + 0.001)^2 - c^2| = 200.0000
TMAX interpolation 2015-2024: Lipschitz constant K = 15.0 C/day, from 2023-04-07 (26.1) to 2023-04-08 (11.1)
uniform delta for eps = 1 C: 0.0667 days; 99th percentile of |slope|: 10.6 C/day
CPI interpolation 1947-01 to 2007-12: Lipschitz constant 2.700 index points/month (at 2005-09); uniform delta for eps = 0.5: 0.185 months
CPI interpolation 1947-01 to 2026-11: Lipschitz constant 3.842 index points/month (at 2008-11); uniform delta for eps = 0.5: 0.130 months
```

**Reading the output.**

- For $\frac1x$ with $\varepsilon = 0.1$, the largest workable $\delta$ shrinks from about $0.09$ at $c = 1$ to $10^{-7}$ at $c = 0.001$, roughly like $\varepsilon c^2$. No positive $\delta$ works for all $c \in (0, 1]$.
- For $x^2$, a uniform $\delta = \frac{\varepsilon}{2b}$ exists on each $[0, b]$, but it shrinks as $b$ grows. On $\R$, moving by $0.001$ near $c = 10^5$ changes $x^2$ by $200$.
- The piecewise-linear curve through 2015–2024 daily maxima has Lipschitz constant $15.0^\circ$C per day, set by the drop from $26.1$ to $11.1^\circ$C between April 7 and 8, 2023. The uniform $\delta$ for $\varepsilon = 1^\circ$C is $\frac{1}{15}$ day. A single extreme day controls it: $99\%$ of daily changes are at most $10.6^\circ$C.
- For the monthly CPI interpolated linearly, the Lipschitz constant through 2007 is $2.70$ index points per month (September 2005). Including the November 2008 drop raises it to $3.84$ and shrinks the uniform $\delta$ for $\varepsilon = 0.5$ from $0.185$ to $0.130$ months. One shock changes the uniform bound for the entire record.

```{admonition} Data Science Connection
:class: tip
**Worst-case versus typical sensitivity.** A Lipschitz constant or uniform $\delta$ is a worst-case guarantee, set by the single most extreme change. Robust systems are designed around worst cases; reports of typical behaviour should use quantiles instead. Both are useful, and they answer different questions.

**Grid resolution.** Uniform continuity is why a fine enough grid can approximate a continuous function everywhere on $[a, b]$ at once ({prf:ref}`thm-approximation`): plots, lookup tables and numerical integration rely on it. Near a shock, or near the edge of an open domain, a uniform grid can be wasteful or inadequate; adaptive grids (Section 5.5) refine where needed.

**Lipschitz models in machine learning.** Bounding the Lipschitz constant of a model limits how much its output can change when its input is perturbed, which is one approach to robustness against small input errors.
```

```{admonition} Looking Ahead
:class: seealso
Section 5.5 replaces the single $\delta$ of uniform continuity by a *gauge*, a $\delta(x)$ that may vary from point to point, and shows that bisection still produces partitions adapted to it. Uniform continuity on $[a, b]$ is a key step in proving that continuous functions are integrable, in the next course.
```

## 5.4.9 Exercises

### Quick Check

1. Show that $f(x) = \sqrt x$ is uniformly continuous on $[1, \infty)$.
2. Show that $f(x) = \cos\frac1x$ is not uniformly continuous on $(0, 1]$.

````{admonition} Answers
:class: dropdown
1. $|\sqrt x - \sqrt u| = \frac{|x - u|}{\sqrt x + \sqrt u} \le \frac12 |x - u|$; Lipschitz with $K = \frac12$. 2. $x_n = \frac{1}{2n\pi}$, $u_n = \frac{1}{(2n+1)\pi}$: $x_n - u_n \to 0$ but $|f(x_n) - f(u_n)| = 2$.
````

### Basic Practice

3. Prove that $f(x) = \frac{1}{1 + x^2}$ is uniformly continuous on $\R$.
4. Prove that if $f$ and $g$ are uniformly continuous on $A$, so is $f + g$. Give an example where $fg$ is not.
5. Show that $f(x) = \frac1x$ is uniformly continuous on $[a, \infty)$ for every $a > 0$.
6. Is $f(x) = x \sin x$ uniformly continuous on $\R$? *(Try $x_n = 2n\pi + \frac1n$, $u_n = 2n\pi$.)*

````{admonition} Solution to Exercise 3
:class: dropdown
$|f(x) - f(u)| = \dfrac{|u^2 - x^2|}{(1 + x^2)(1 + u^2)} = |x - u| \cdot \dfrac{|x + u|}{(1 + x^2)(1 + u^2)}$. Since $\frac{|x|}{1 + x^2} \le \frac12$, the last fraction is at most $\frac{|x|}{(1+x^2)(1+u^2)} + \frac{|u|}{(1+x^2)(1+u^2)} \le 1$. So $f$ is Lipschitz with $K = 1$.
````

### Intermediate Practice

7. Prove that a piecewise-linear function through $(t_0, y_0), \ldots, (t_n, y_n)$ is Lipschitz with constant equal to its largest absolute slope.
8. Let $f$ be uniformly continuous on $A$ and $(x_n)$ a Cauchy sequence in $A$. Prove that $(f(x_n))$ is Cauchy. Use this to show $\frac1x$ is not uniformly continuous on $(0, 1)$.
9. Prove that $f$ is uniformly continuous on $(a, b)$ if and only if it extends to a continuous function on $[a, b]$.
10. Prove that if $f$ is uniformly continuous on $[0, \infty)$, there are constants $A, B$ with $|f(x)| \le A + Bx$.

### Valid or invalid argument?

11. *"Claim: $f(x) = x^2$ is uniformly continuous on $\R$. Proof: let $\varepsilon > 0$ and $c \in \R$. Take $\delta = \min\{1, \frac{\varepsilon}{2|c| + 1}\}$. Then $|x - c| < \delta$ implies $|x^2 - c^2| < \varepsilon$."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The computation proves continuity at each $c$, but $\delta$ depends on $c$ and tends to $0$ as $|c| \to \infty$. Uniform continuity needs one $\delta$ for all $c$, and none exists ({prf:ref}`ex-not-uniform`).
````

### Counterexample hunt

12. Find a bounded continuous function on $\R$ that is not uniformly continuous.

### Is it true?

13. Decide, and prove or disprove: (a) the composition of uniformly continuous functions is uniformly continuous; (b) a uniformly continuous function on a bounded set is bounded; (c) a differentiable function with bounded derivative on $\R$ is uniformly continuous (you may use the Mean Value Theorem from calculus).

### Python Practice

14. For each year 2015–2024, compute the Lipschitz constant of the piecewise-linear TMAX curve and the date of the steepest segment. Do the steepest changes happen in a particular season?
15. Approximate the seasonal model $M(x)$ on $[0, 365.25]$ by a step function on $n$ equal pieces, for $n = 12, 52, 365$. Report $\max|M - s|$ and compare with the bound "Lipschitz constant $\times$ piece length."

### Challenge

16. Prove {prf:ref}`thm-approximation`, part 2, in full.
17. Let $f$ be continuous on $\R$ and periodic. Prove that $f$ is uniformly continuous on $\R$.

## 5.4.10 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate the difference between "for every point there is a $\delta$" and "there is a $\delta$ for every point," using a sensor-timing example. Then explain why one extreme day in 2023 sets the uniform $\delta$ for ten years of temperature data, and whether that makes it a useful number.
```

## 5.4.11 Summary

A function is uniformly continuous on $A$ if one $\delta(\varepsilon)$ works at every point. It fails when two sequences come together while their images stay at least $\varepsilon_0$ apart, as for $\frac1x$ on $(0, 1]$ and $x^2$ on $\R$. Every continuous function on a closed bounded interval is uniformly continuous; the proof uses Bolzano–Weierstrass. Lipschitz functions, including piecewise-linear interpolants, are uniformly continuous with $\delta = \frac{\varepsilon}{K}$. Continuous functions on $[a, b]$ can be approximated uniformly by step and piecewise-linear functions. In data, the Lipschitz constant is a worst-case sensitivity set by the largest shock.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §5.4, "Uniform Continuity," pp. 141–149 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §5.5, "Uniform Continuity," pp. 127–133, including Lipschitz functions (Proposition 5.5.4) {cite}`davidson_donsig_2002`.
