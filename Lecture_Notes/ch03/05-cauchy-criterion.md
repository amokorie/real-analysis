# 3.5 · The Cauchy Criterion

<!--PHOTO-->
```{figure} figures/photo_0305.jpg
:alt: A shopper pushing a cart full of fresh vegetables at a market
:width: 60%
:align: center

Photo: Wilfredo Rodríguez (Wilfredor), CC0, via Wikimedia Commons.
```
<!--/PHOTO-->





The Monotone Convergence Theorem proves convergence only for monotone sequences. The Cauchy Criterion works for every sequence, and, like the Monotone Convergence Theorem, it does not need the limit in advance. It replaces "the terms get close to $x$" with "the terms get close to *each other*." This is the test an algorithm can actually run, because the limit is usually unknown.

## 3.5.0 Objectives

**You will understand**

- the definition of a Cauchy sequence, and how it differs from "consecutive terms get close";
- why convergent sequences are Cauchy, and why, in $\R$, Cauchy sequences converge;
- contractive sequences, and how they give error bounds for iterative methods.

**You will be able to**

- prove that a sequence is Cauchy, or not Cauchy, from the definition;
- use the Cauchy Criterion to prove divergence of sequences such as the harmonic numbers $H_n$;
- prove that a contractive sequence converges and bound its distance from the limit;
- measure the "oscillation of the tail" $\max_{m, n \ge N} |x_m - x_n|$ of a data-based sequence in Python.

## 3.5.1 Motivation: average inflation since 1947

Let $g_n$ be the average yearly inflation rate over the first $n$ years since January 1947, computed from the Consumer Price Index {cite}`fred_cpiaucsl`. Early values swing a lot: $g_1 \approx 10.2\%$, $g_{10} \approx 2.6\%$, $g_{40} \approx 4.2\%$. Later values are steadier: for $n \ge 60$ every $g_n$ lies within $0.4$ percentage points of every other. We do not know any "true" long-run inflation rate, so we cannot measure $|g_n - g|$. But we can measure how far the later terms are from *each other*. The Cauchy Criterion says that, for an infinite sequence, that is enough to guarantee a limit.

## 3.5.2 Cauchy sequences

```{prf:definition} Cauchy sequence
:label: def-cauchy
A sequence $(x_n)$ is a **Cauchy sequence** if for every $\varepsilon > 0$ there is $H(\varepsilon) \in \N$ such that

$$
|x_n - x_m| < \varepsilon \quad \text{for all } n, m \ge H(\varepsilon).
$$
```

Both indices $n$ and $m$ range over the whole tail. It is not enough that consecutive terms get close: for $x_n = \sqrt n$, $x_{n+1} - x_n \to 0$, but $x_{4n} - x_n = \sqrt n$ is unbounded.

```{prf:theorem} Convergent sequences are Cauchy
:label: thm-conv-cauchy
If $(x_n)$ converges, then it is a Cauchy sequence.
```

*Proof.* Let $x = \lim x_n$ and $\varepsilon > 0$. Choose $K$ with $|x_n - x| < \frac{\varepsilon}{2}$ for $n \ge K$. For $n, m \ge K$, $|x_n - x_m| \le |x_n - x| + |x - x_m| < \varepsilon$. $\blacksquare$

```{prf:theorem} Cauchy Convergence Criterion
:label: thm-cauchy-criterion
A sequence of real numbers converges if and only if it is a Cauchy sequence.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | "Only if" is {prf:ref}`thm-conv-cauchy`. Now let $(x_n)$ be Cauchy. | |
| 2 | With $\varepsilon = 1$: $|x_n - x_H| < 1$ for $n \ge H := H(1)$, so $(x_n)$ is bounded by $\max\{|x_1|, \ldots, |x_{H-1}|, |x_H| + 1\}$. | Definition of Cauchy |
| 3 | Some subsequence $(x_{n_k})$ converges to some $x^*$. | Bolzano–Weierstrass |
| 4 | Let $\varepsilon > 0$. Choose $H$ with $|x_n - x_m| < \frac{\varepsilon}{2}$ for $n, m \ge H$. | Definition of Cauchy |
| 5 | Choose $K \ge H$ in $\{n_1, n_2, \ldots\}$ with $|x_K - x^*| < \frac{\varepsilon}{2}$. | Step 3 |
| 6 | For $n \ge H$: $|x_n - x^*| \le |x_n - x_K| + |x_K - x^*| < \varepsilon$. | Steps 4–5, Triangle Inequality |
| 7 | So $x_n \to x^*$. | Definition of limit |

$\blacksquare$

The criterion fails in $\Q$: the decimal truncations of $\sqrt 2$ are a Cauchy sequence of rationals with no rational limit. "Every Cauchy sequence converges" is another way of saying $\R$ is complete.

```{prf:example} The harmonic numbers diverge
:label: ex-harmonic-not-cauchy
Let $H_n := 1 + \frac12 + \cdots + \frac1n$. For every $n$,

$$
H_{2n} - H_n = \frac{1}{n+1} + \cdots + \frac{1}{2n} \ge n \cdot \frac{1}{2n} = \frac12.
$$

So with $\varepsilon = \frac12$, no $H$ works: for any $H$, take $n = H$ and $m = 2H$. The sequence $(H_n)$ is not Cauchy, so it diverges.
```

```{prf:example} An alternating sum is Cauchy
:label: ex-alternating-cauchy
Let $x_n := 1 - \frac12 + \frac13 - \cdots + \frac{(-1)^{n+1}}{n}$. For $m > n$, the difference $x_m - x_n = \pm\left(\frac{1}{n+1} - \frac{1}{n+2} + \cdots\right)$ is an alternating sum of decreasing terms, so $|x_m - x_n| \le \frac{1}{n+1}$ (Exercise 8). Given $\varepsilon$, take $H > \frac1\varepsilon$. So $(x_n)$ converges, although we have not identified the limit. (It is $\ln 2$.)
```

## 3.5.3 Contractive sequences

```{prf:definition} Contractive sequence
:label: def-contractive
A sequence $(x_n)$ is **contractive** if there is a constant $C$ with $0 < C < 1$ such that

$$
|x_{n+2} - x_{n+1}| \le C\, |x_{n+1} - x_n| \quad \text{for all } n \in \N.
$$
```

```{prf:theorem} Contractive sequences converge
:label: thm-contractive
Every contractive sequence is a Cauchy sequence, and therefore converges. If $x^* = \lim x_n$, then

$$
|x^* - x_n| \le \frac{C^{n-1}}{1 - C}\, |x_2 - x_1| \qquad \text{and} \qquad |x^* - x_n| \le \frac{C}{1 - C}\, |x_n - x_{n-1}|.
$$
```

| Step | Statement | Reason |
|---|---|---|
| 1 | $|x_{k+1} - x_k| \le C^{k-1} |x_2 - x_1|$ for all $k$. | Induction on the contractive inequality |
| 2 | For $m > n$: $|x_m - x_n| \le \sum_{k=n}^{m-1} |x_{k+1} - x_k| \le |x_2 - x_1|\,(C^{n-1} + \cdots + C^{m-2})$. | Triangle Inequality, Step 1 |
| 3 | $C^{n-1} + \cdots + C^{m-2} < \dfrac{C^{n-1}}{1 - C}$. | Geometric sum, $0 < C < 1$ |
| 4 | $C^{n-1} \to 0$, so $(x_n)$ is Cauchy and converges to some $x^*$. | Steps 2–3, {prf:ref}`ex-geometric-seq`, {prf:ref}`thm-cauchy-criterion` |
| 5 | Let $m \to \infty$ in Steps 2–3: $|x^* - x_n| \le \frac{C^{n-1}}{1 - C}|x_2 - x_1|$. | {prf:ref}`thm-limit-order` |

The second bound follows the same way, starting the estimate at $x_{n-1}, x_n$ instead of $x_1, x_2$. $\blacksquare$

The first bound is an *a priori* estimate: it tells you before running the iteration how many steps you need. The second is an *a posteriori* estimate: it uses the last step's change to bound the remaining error.

```{prf:example} A contractive recursion
:label: ex-contractive
Let $x_1 := 1$ and $x_{n+1} := \frac{1}{2 + x_n}$. All $x_n$ are positive, so $2 + x_n \ge 2$ and

$$
|x_{n+2} - x_{n+1}| = \left|\frac{1}{2 + x_{n+1}} - \frac{1}{2 + x_n}\right| = \frac{|x_{n+1} - x_n|}{(2 + x_{n+1})(2 + x_n)} \le \frac14 |x_{n+1} - x_n|.
$$

So $(x_n)$ is contractive with $C = \frac14$ and converges to some $x^* \ge 0$. Letting $n \to \infty$: $x^* = \frac{1}{2 + x^*}$, so $x^{*2} + 2x^* - 1 = 0$ and $x^* = \sqrt 2 - 1$.
```

## 3.5.4 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Checking only consecutive terms.** $|x_{n+1} - x_n| \to 0$ does not make $(x_n)$ Cauchy. Both $(\sqrt n)$ and $(H_n)$ are counterexamples.

**Assuming $C < 1$ is automatic.** A recursion with $|x_{n+2} - x_{n+1}| \le |x_{n+1} - x_n|$ (that is, $C = 1$) need not converge.

**Proving Cauchy with a limit you assumed.** The point of the criterion is that the limit is not used. If you already know the limit, prove convergence directly.

**Forgetting that $\Q$ is not complete.** A Cauchy sequence of rationals always has a *real* limit, which may be irrational.
```

## 3.5.5 Quick Check

1. Show that $x_n = \frac1n$ is Cauchy directly from the definition.
2. Is $x_n = (-1)^n$ Cauchy? Use $\varepsilon = 1$.
3. A contractive sequence has $C = \frac12$ and $|x_2 - x_1| = 1$. How many terms guarantee $|x^* - x_n| < 10^{-6}$?
4. Why does {prf:ref}`thm-contractive` need $C < 1$ in Step 3?

````{admonition} Answers to Quick Checks
:class: dropdown
1. For $m, n \ge H$: $\left|\frac1n - \frac1m\right| \le \frac1n + \frac1m \le \frac2H < \varepsilon$ if $H > \frac2\varepsilon$.
2. No. $|x_{n+1} - x_n| = 2 \ge 1$ for every $n$.
3. We need $\frac{(1/2)^{n-1}}{1/2} = 2^{2-n} < 10^{-6}$, so $n - 2 > 6 \log_2 10 \approx 19.93$, and $n = 22$ suffices.
4. The geometric sum $\sum C^k$ is finite only when $|C| < 1$.
````

## 3.5.6 Now do it in Python

```python
from fractions import Fraction as F
import math
import pandas as pd

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly")
jan = c[c.Month.str.endswith("-01")].reset_index(drop=True)          # January values, 1947-2026
y0, p0 = int(jan.Month[0][:4]), float(jan.CPI[0])
# g_n = average annual inflation (geometric) over the n years since January 1947
g = {int(m[:4]) - y0: (float(p) / p0) ** (1 / (int(m[:4]) - y0)) - 1 for m, p in zip(jan.Month[1:], jan.CPI[1:])}
N_max = max(g)
print(f"January CPI 1947 = {p0}, January {y0 + N_max} = {float(jan.CPI.iloc[-1])}, years n = 1..{N_max}")
for n in [1, 5, 10, 20, 40, N_max]:
    print(f"g_{n} = {100 * g[n]:.3f}% per year")
for N in [5, 10, 20, 40, 60]:
    osc = max(g[m] for m in g if m >= N) - min(g[m] for m in g if m >= N)
    print(f"N = {N}: max |g_m - g_n| over N <= m, n <= {N_max} is {100 * osc:.3f} percentage points")

# Harmonic numbers: H_2n - H_n >= 1/2 for every n, so (H_n) is not Cauchy
H = lambda n: sum(F(1, k) for k in range(1, n + 1))
for n in [1, 10, 100]:
    print(f"H_{2 * n} - H_{n} = {float(H(2 * n) - H(n)):.6f}")

# Contractive sequence: x_1 = 1, x_(n+1) = 1/(2 + x_n), constant C = 1/4, limit sqrt(2) - 1
x, L = [F(1)], math.sqrt(2) - 1
for _ in range(9):
    x.append(1 / (2 + x[-1]))
ratios = [float(abs(x[k + 1] - x[k]) / abs(x[k] - x[k - 1])) for k in range(1, 9)]
print("ratios |x_(n+2)-x_(n+1)| / |x_(n+1)-x_n|:", [round(r, 4) for r in ratios], "| all <= 1/4:", all(r <= 0.25 for r in ratios))
for n in [1, 5, 10]:
    bound = (F(1, 4) ** (n - 1) / (1 - F(1, 4))) * abs(x[1] - x[0])
    print(f"n = {n}: x_n = {float(x[n - 1]):.12f}, |x_n - L| = {abs(float(x[n - 1]) - L):.3e}, a priori bound = {float(bound):.3e}")
```

Output:

```text
January CPI 1947 = 21.48, January 2026 = 326.588, years n = 1..79
g_1 = 10.242% per year
g_5 = 4.251% per year
g_10 = 2.565% per year
g_20 = 2.155% per year
g_40 = 4.201% per year
g_79 = 3.505% per year
N = 5: max |g_m - g_n| over N <= m, n <= 79 is 2.221 percentage points
N = 10: max |g_m - g_n| over N <= m, n <= 79 is 2.221 percentage points
N = 20: max |g_m - g_n| over N <= m, n <= 79 is 2.166 percentage points
N = 40: max |g_m - g_n| over N <= m, n <= 79 is 0.819 percentage points
N = 60: max |g_m - g_n| over N <= m, n <= 79 is 0.384 percentage points
H_2 - H_1 = 0.500000
H_20 - H_10 = 0.668771
H_200 - H_100 = 0.690653
ratios |x_(n+2)-x_(n+1)| / |x_(n+1)-x_n|: [0.1429, 0.1765, 0.1707, 0.1717, 0.1715, 0.1716, 0.1716, 0.1716] | all <= 1/4: True
n = 1: x_n = 1.000000000000, |x_n - L| = 5.858e-01, a priori bound = 8.889e-01
n = 5: x_n = 0.414634146341, |x_n - L| = 4.206e-04, a priori bound = 3.472e-03
n = 10: x_n = 0.414213499851, |x_n - L| = 6.252e-08, a priori bound = 3.391e-06
```

**Reading the output.**

- The average annual inflation since January 1947, $g_n$, is $10.2\%$ after one year, falls to $2.2\%$ after 20 years, rises to $4.2\%$ after 40 years (the 1970s inflation entered the average), and is $3.5\%$ after 79 years.
- The spread of the later terms, $\max_{m, n \ge N} |g_m - g_n|$, is $2.2$ percentage points for $N = 5$, $10$ or $20$, then $0.82$ for $N = 40$ and $0.38$ for $N = 60$. This is the finite-data version of the Cauchy condition. It does not prove a limit exists: a new period of high inflation could widen the spread again.
- $H_{2n} - H_n$ is at least $\frac12$ for every $n$ tested, and approaches $\ln 2 \approx 0.693$. The harmonic numbers are not Cauchy ({prf:ref}`ex-harmonic-not-cauchy`).
- For the recursion $x_{n+1} = \frac{1}{2 + x_n}$, the ratios of successive differences are all at most $\frac14$ and settle near $0.1716 = (\sqrt 2 - 1)^2$. The actual error is always below the a priori bound of {prf:ref}`thm-contractive`, and much smaller, because the true contraction factor is about $0.17$, not $0.25$.

```{admonition} Data Science Connection
:class: tip
**Stopping rules.** Iterative solvers cannot measure the distance to the unknown answer, so they stop when successive iterates are close. The Cauchy Criterion explains why this is reasonable, and contractive bounds make it rigorous: if each step shrinks the change by a factor $C$, the remaining error is at most $\frac{C}{1 - C}$ times the last change.

**Fixed-point methods.** Many algorithms are iterations $x_{n+1} = f(x_n)$: value iteration in reinforcement learning, PageRank, and iteratively reweighted least squares are examples. Proofs that they converge often show that $f$ is a contraction.

**Long-run averages.** The spread of $g_n$ over later $n$ shows how much a long-run average still moves. It is a more honest summary of stability than a single "converged" value.
```

```{admonition} Looking Ahead
:class: seealso
Section 3.6 covers sequences that diverge in an orderly way, to $+\infty$ or $-\infty$, such as $H_n$ and the CPI in a growth model. Section 3.7 applies the Cauchy Criterion to running totals, which gives the Cauchy Criterion for series.
```

## 3.5.7 Exercises

### Quick Check

1. Show directly that $x_n = \frac{n+1}{n}$ is a Cauchy sequence.
2. Show that $x_n = n + \frac{(-1)^n}{n}$ is not Cauchy.

````{admonition} Answers
:class: dropdown
1. $|x_n - x_m| = \left|\frac1n - \frac1m\right| \le \frac2H$ for $n, m \ge H$. 2. $|x_{n+1} - x_n| \ge 1 - \frac{1}{n} - \frac{1}{n+1}$, which is at least $\frac16$ for $n \ge 2$, so $\varepsilon = \frac16$ fails for every $H$.
````

### Basic Practice

3. Prove directly that if $(x_n)$ and $(y_n)$ are Cauchy, then $(x_n + y_n)$ and $(x_n y_n)$ are Cauchy.
4. Let $x_n := \sum_{k=1}^n \frac{1}{k!}$. Prove that $(x_n)$ is Cauchy.
5. Prove that every Cauchy sequence is bounded (without using convergence).
6. Let $x_1 := 1$, $x_2 := 2$ and $x_{n+2} := \frac12(x_{n+1} + x_n)$. Show $(x_n)$ is contractive and find its limit. *(Hint: $x_{n+2} + \frac12 x_{n+1}$ is constant.)*

````{admonition} Solution to Exercise 6
:class: dropdown
$x_{n+2} - x_{n+1} = -\frac12(x_{n+1} - x_n)$, so $C = \frac12$. Also $x_{n+2} + \frac12 x_{n+1} = x_{n+1} + \frac12 x_n = \cdots = x_2 + \frac12 x_1 = \frac52$. Letting $n \to \infty$: $\frac32 x^* = \frac52$, so $x^* = \frac53$.
````

### Intermediate Practice

7. Prove the a posteriori bound $|x^* - x_n| \le \frac{C}{1 - C}|x_n - x_{n-1}|$ in {prf:ref}`thm-contractive`.
8. Let $a_1 \ge a_2 \ge \cdots \ge 0$. Prove that $0 \le a_1 - a_2 + a_3 - \cdots \pm a_k \le a_1$ for every $k$, and use it to finish {prf:ref}`ex-alternating-cauchy`.
9. Let $f(x) := \frac{x^3 + 1}{5}$. Show that $x_{n+1} := f(x_n)$ with $x_1 \in [0, 1]$ is contractive, and that the limit is a root of $x^3 - 5x + 1 = 0$ in $[0, 1]$.
10. If $0 < r < 1$ and $|x_{n+1} - x_n| < r^n$ for all $n$, prove $(x_n)$ is Cauchy.

### Valid or invalid argument?

11. *"Claim: $\ln n$ converges. Proof: $|\ln(n+1) - \ln n| = \ln\left(1 + \frac1n\right) \to 0$, so the terms get closer and closer together, so the sequence is Cauchy."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** Consecutive differences tending to $0$ does not make a sequence Cauchy. In fact $\ln(2n) - \ln n = \ln 2$ for every $n$, so with $\varepsilon = \ln 2$ no $H$ works, and $(\ln n)$ diverges.
````

### Counterexample hunt

12. Find a sequence with $|x_{n+2} - x_{n+1}| < |x_{n+1} - x_n|$ for all $n$ that does not converge.

### Is it true?

13. Decide, and prove or disprove: (a) a subsequence of a Cauchy sequence is Cauchy; (b) if $(|x_n|)$ is Cauchy, then $(x_n)$ is Cauchy; (c) if $(x_n)$ is Cauchy and $x_n \in \Z$ for all $n$, then $(x_n)$ is eventually constant.

### Python Practice

14. Repeat the CPI calculation using a different start year (for example January 1983) and compare the spreads for $N = 5, 10, 20, 40$. What does this suggest about the sensitivity of "long-run average inflation" to the starting date?
15. Iterate $f(x) = \cos x$ from $x_1 = 0$. Estimate a contraction constant from the ratios of successive differences, and use the a posteriori bound to decide when to stop for $10^{-10}$ accuracy.

### Challenge

16. Prove the Monotone Convergence Theorem from the Cauchy Criterion (so the two are equivalent, given the Archimedean Property).
17. Show that the iteration $x_{n+1} = 1 + \frac{1}{x_n}$, $x_1 = 1$, is contractive (use $x_n x_{n+1} = x_n + 1 \ge 2$), and find its limit.

## 3.5.8 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why you can decide that a sequence converges without knowing its limit, using the idea "the terms get close to each other." Then explain, with $\sqrt n$ or $\ln n$ as an example, why "each step changes very little" is not enough.
```

## 3.5.9 Summary

A sequence is Cauchy when all terms beyond some index are within $\varepsilon$ of each other, for every $\varepsilon > 0$. In $\R$, Cauchy sequences are exactly the convergent sequences; the proof uses Bolzano–Weierstrass, and the result fails in $\Q$. The criterion proves convergence without knowing the limit, and proves divergence when the tail keeps spreading, as for $H_n$, where $H_{2n} - H_n \ge \frac12$. A contractive sequence, whose successive differences shrink by a factor $C < 1$, is Cauchy, and its error is bounded by $\frac{C^{n-1}}{1-C}|x_2 - x_1|$. These ideas underlie stopping rules for iterative algorithms.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §3.5, "The Cauchy Criterion," pp. 85–91 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.7, "Cauchy Sequences," pp. 55–60 {cite}`davidson_donsig_2002`.
