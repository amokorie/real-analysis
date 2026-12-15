# 5.1 · Continuous Functions

<!--PHOTO-->
```{figure} figures/photo_0501.jpg
:alt: A home weather station with wind cups and a rain collector
:width: 60%
:align: center

Photo: Candeadly, CC BY 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Continuity says that a function has no sudden jumps or wild oscillations at a point: if the input changes a little, the output changes a little. Using the limits of Chapter 4, the definition is short: the limit at $c$ equals the value at $c$. This section states the definition, gives an equivalent test with sequences, and works through examples that are continuous everywhere, nowhere, or only at some points.

## 5.1.0 Objectives

**You will understand**

- the $\varepsilon$–$\delta$ definition of continuity at a point, and why it needs $c$ to be in the domain;
- why every function is continuous at isolated points of its domain;
- how the sequential criterion characterises continuity and discontinuity.

**You will be able to**

- prove that a function is continuous at a point, by finding $\delta(\varepsilon, c)$;
- prove that a function is discontinuous at a point, using a sequence;
- analyse Dirichlet's function, Thomae's function and step functions;
- compute how $\delta(\varepsilon, c)$ varies along a piecewise-linear temperature curve in Python, and locate the discontinuities of a monthly step function.

## 5.1.1 Motivation: how much can the temperature change in a short time?

Join consecutive daily maximum temperatures at Atlanta's airport in 2015 by straight lines {cite}`ghcnd_v3`. The result is a continuous function $L(t)$ of time. If you want $L$ to stay within $\varepsilon = 1^\circ$C of its value at a given day $c$, how close to $c$ must you stay? On calm stretches, within a full day. Around March 3, 2015, when the maximum dropped by $13.4^\circ$C in a day, you must stay within about $0.075$ of a day. So $\delta$ depends on both $\varepsilon$ and the point $c$. This dependence is built into the definition of continuity, and Section 5.4 asks when a single $\delta$ works everywhere.

## 5.1.2 Continuity at a point

```{prf:definition} Continuity
:label: def-continuity
Let $A \subseteq \R$, $f : A \to \R$ and $c \in A$. $f$ is **continuous at $c$** if for every $\varepsilon > 0$ there is $\delta > 0$ such that

$$
x \in A \text{ and } |x - c| < \delta \implies |f(x) - f(c)| < \varepsilon.
$$

If $f$ is not continuous at $c$, it is **discontinuous at $c$**. If $f$ is continuous at every point of a set $B \subseteq A$, it is **continuous on $B$**.
```

There are two cases:

- If $c$ is a cluster point of $A$, comparing with {prf:ref}`def-function-limit` shows that $f$ is continuous at $c$ exactly when $\lim_{x \to c} f(x) = f(c)$. Three things are needed: $f(c)$ is defined, the limit exists, and they are equal.
- If $c$ is not a cluster point (an **isolated point** of $A$), some $\delta$-neighbourhood of $c$ contains no other point of $A$, and the condition holds automatically. Every function on $\N$ is continuous on $\N$.

The second case is why the daily data table, a function on whole day numbers, is trivially continuous and tells us nothing. Continuity becomes informative on intervals.

```{prf:theorem} Sequential Criterion for Continuity
:label: thm-seq-continuity
$f : A \to \R$ is continuous at $c \in A$ if and only if $f(x_n) \to f(c)$ for every sequence $(x_n)$ in $A$ with $x_n \to c$.
```

The proof is the same as for {prf:ref}`thm-sequential-criterion` (here $x_n = c$ is allowed). The negative form is the usual tool:

```{prf:theorem} Discontinuity Criterion
:label: thm-discontinuity-criterion
$f$ is discontinuous at $c \in A$ if and only if there is a sequence $(x_n)$ in $A$ with $x_n \to c$ but $(f(x_n))$ not converging to $f(c)$.
```

## 5.1.3 Examples

```{prf:example} Continuous functions
:label: ex-continuous
1. Constant functions, and $f(x) = x$, are continuous on $\R$ (take $\delta = \varepsilon$).
2. Polynomials are continuous on $\R$, and rational functions are continuous at every point where the denominator is nonzero (by {prf:ref}`ex-poly-limit`).
3. $\sin$ and $\cos$ are continuous on $\R$, using $|\sin x - \sin c| \le |x - c|$ (Section 4.2, Exercise 10) and the similar bound for $\cos$.
4. $f(x) = \sqrt x$ is continuous on $[0, \infty)$ (Section 4.1, Exercise 4).
```

```{prf:example} Removable and jump discontinuities
:label: ex-discontinuities
1. $\operatorname{sgn}$ is continuous at every $c \neq 0$ and discontinuous at $0$, where the one-sided limits are $-1$ and $1$ (a **jump**).
2. Let $g(x) := \frac{\sin x}{x}$ for $x \neq 0$ and $g(0) := 0$. Then $\lim_{x \to 0} g(x) = 1 \neq g(0)$, so $g$ is discontinuous at $0$. Redefining $g(0) := 1$ makes it continuous: the discontinuity is **removable**.
3. $h(x) := \sin\frac1x$ for $x \neq 0$ has no limit at $0$, so no choice of $h(0)$ makes it continuous there.
```

```{prf:example} Dirichlet's function
:label: ex-dirichlet
Let $D(x) := 1$ if $x \in \Q$ and $D(x) := 0$ if $x \notin \Q$. $D$ is discontinuous at every point. If $c \in \Q$, choose irrational $x_n \to c$ (by density of the irrationals); then $D(x_n) = 0 \not\to 1 = D(c)$. If $c \notin \Q$, choose rational $x_n \to c$.
```

```{prf:example} Thomae's function
:label: ex-thomae
Define $h$ on $(0, 1)$ by $h(x) := \frac1q$ if $x = \frac pq$ in lowest terms ($p, q \in \N$), and $h(x) := 0$ if $x$ is irrational. Then $h$ is **continuous at every irrational point and discontinuous at every rational point**.

*Discontinuous at rationals:* if $c = \frac pq$, take irrational $x_n \to c$; then $h(x_n) = 0 \not\to \frac1q$.

*Continuous at irrationals:* let $c$ be irrational and $\varepsilon > 0$. Choose $N$ with $\frac1N < \varepsilon$. Only finitely many rationals in $(0, 1)$ have denominator $q \le N$, and none of them equals $c$. Let $\delta$ be the distance from $c$ to the nearest of them. If $|x - c| < \delta$, then either $x$ is irrational and $h(x) = 0$, or $x = \frac pq$ with $q > N$ and $h(x) < \frac1N < \varepsilon$. In both cases $|h(x) - h(c)| < \varepsilon$.
```

```{prf:example} Step functions from reporting schedules
:label: ex-step-cpi
The monthly CPI, held constant within each month (Section 4.3), is continuous at every time inside a month and at every month boundary where the value does not change. It is discontinuous exactly at the month boundaries where the published value changes.
```

## 5.1.4 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Forgetting that $c$ must be in the domain.** "$\frac1x$ is discontinuous at $0$" is a common phrase, but $0$ is not in the domain of $\frac1x$, so the function is continuous on its whole domain. It has no continuous *extension* to $0$.

**Checking only the limit.** Continuity needs the limit to exist *and* equal $f(c)$. A removable discontinuity has the first without the second.

**Concluding continuity from one sequence.** As with limits, one sequence can disprove continuity but cannot prove it.

**Equating "continuous" with "drawn without lifting the pen."** That picture fails for functions like Thomae's, and it hides the role of the domain. Use the definition.
```

## 5.1.5 Quick Check

1. Where is $f(x) = \lfloor x \rfloor$ continuous?
2. Can $f(x) := \frac{x^2 - 1}{x - 1}$ ($x \neq 1$) be extended to a continuous function on $\R$? How?
3. Is $f : \N \to \R$, $f(n) = (-1)^n n$, continuous on $\N$?
4. Find $\delta$ such that $|x^2 - 4| < 0.01$ whenever $|x - 2| < \delta$.

````{admonition} Answers to Quick Checks
:class: dropdown
1. At every non-integer; it jumps at each integer.
2. Yes: $f(x) = x + 1$ for $x \neq 1$, so define $f(1) := 2$.
3. Yes: every point of $\N$ is isolated.
4. If $|x - 2| < 1$ then $|x + 2| < 5$, so $\delta = \min\{1, 0.002\} = 0.002$ works.
````

## 5.1.6 Now do it in Python

```python
from fractions import Fraction as F
import math
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
y = d.TMAX_C.to_numpy()[:365]                     # 2015, days 1..365
x = np.arange(1, 366)
# Piecewise-linear interpolation L(t) is continuous. Near a node c, |L(t) - L(c)| <= s |t - c| with s the
# larger adjacent slope, so delta = eps / s works (for delta <= 1).
slopes = np.abs(np.diff(y))                       # slope on [k, k+1] in C per day
eps = 1.0
local = np.maximum(np.r_[slopes[0], slopes], np.r_[slopes, slopes[-1]])
delta = np.minimum(1.0, eps / np.maximum(local, 1e-12))
print(f"2015, eps = {eps} C: delta at nodes ranges from {delta.min():.4f} to {delta.max():.4f} days")
k = int(delta.argmin())
print(f"smallest delta at day {x[k]} ({d.Date[k].date()}): neighbouring slopes {slopes[max(k-1,0)]:.1f} and {slopes[min(k, len(slopes)-1)]:.1f} C/day")
print("days with delta = 1 (no change of more than eps on either side):", int((delta == 1).sum()))

# The CPI step function is discontinuous exactly at month starts where the value changes
c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna().reset_index(drop=True)
jumps = (c.CPI.diff().fillna(0) != 0).sum()
print(f"CPI step function: {len(c) - 1} month boundaries after the first, {jumps} with a jump (discontinuity), {len(c) - 1 - jumps} without")

# Thomae's function: h(p/q) = 1/q, h(irrational) = 0. Near c = sqrt(2)/2, rationals with small q are far away
c0 = math.sqrt(2) / 2
for q_max in [10, 100, 1000]:
    best = min(abs(F(p, q) - F(c0)) for q in range(1, q_max + 1) for p in [math.floor(c0 * q), math.ceil(c0 * q)])
    print(f"closest rational to sqrt(2)/2 with denominator <= {q_max}: distance {float(best):.2e} (so h < 1/{q_max} within this distance)")
```

Output:

```text
2015, eps = 1.0 C: delta at nodes ranges from 0.0746 to 1.0000 days
smallest delta at day 62 (2015-03-03): neighbouring slopes 5.0 and 13.4 C/day
days with delta = 1 (no change of more than eps on either side): 45
CPI step function: 957 month boundaries after the first, 916 with a jump (discontinuity), 41 without
closest rational to sqrt(2)/2 with denominator <= 10: distance 7.11e-03 (so h < 1/10 within this distance)
closest rational to sqrt(2)/2 with denominator <= 100: distance 3.61e-05 (so h < 1/100 within this distance)
closest rational to sqrt(2)/2 with denominator <= 1000: distance 1.06e-06 (so h < 1/1000 within this distance)
```

**Reading the output.**

- For the piecewise-linear curve through the 2015 daily maxima and $\varepsilon = 1^\circ$C, the workable $\delta$ at a node ranges from $0.075$ day to the cap of $1$ day. The smallest is at March 3, 2015, between slopes of $5.0$ and $13.4^\circ$C per day. Only 45 days have $\delta = 1$. The curve is continuous everywhere, but $\delta$ depends heavily on $c$.
- For the CPI step function, 916 of the 957 month boundaries carry a jump, so the function has 916 discontinuities in the record, and is continuous at the other 41 boundaries and at all interior times. (The boundary from September to November 2025 skips the blank October value.)
- For Thomae's function at the irrational point $\frac{\sqrt 2}{2}$, the nearest rational with denominator at most $10$, $100$ or $1000$ is about $7 \times 10^{-3}$, $4 \times 10^{-5}$ and $1 \times 10^{-6}$ away. Inside those distances $h < \frac{1}{10}$, $\frac{1}{100}$, $\frac{1}{1000}$, as the proof of continuity in {prf:ref}`ex-thomae` requires. (The computation uses the floating-point value of $\frac{\sqrt 2}{2}$, which is itself rational; at this scale that does not matter.)

```{admonition} Data Science Connection
:class: tip
**Sensitivity varies across the input.** The local $\delta(\varepsilon, c)$ is a measure of how sensitive a function is near $c$: a small $\delta$ means small input errors can cause large output errors. Timing errors of a few hours matter little on calm days and a lot on days when a front passes.

**Interpolation is a modeling choice.** Joining data points by straight lines makes a continuous function, but the values between the observations are invented. Other choices (step functions, splines, fitted models) give different continuous or discontinuous functions from the same table.

**Reporting creates discontinuities.** Monthly and annual statistics jump at reporting dates. When combining series, be careful not to read a reporting jump as a real event.
```

```{admonition} Looking Ahead
:class: seealso
Section 5.2 shows that continuity is preserved by sums, products, quotients and compositions, which proves continuity for most models at once. The point-dependence of $\delta$ seen above is the topic of Section 5.4 on uniform continuity.
```

## 5.1.7 Exercises

### Quick Check

1. Prove from the definition that $f(x) = 3x - 7$ is continuous at every $c$.
2. Show that $f(x) := x$ for $x \in \Q$ and $f(x) := 0$ for $x \notin \Q$ is continuous only at $0$.

````{admonition} Answers
:class: dropdown
1. $|f(x) - f(c)| = 3|x - c|$; take $\delta = \frac\varepsilon3$. 2. At $0$: $|f(x)| \le |x|$, take $\delta = \varepsilon$. At $c \neq 0$: rational $x_n \to c$ give $f(x_n) \to c$, irrational $y_n \to c$ give $f(y_n) = 0$; these limits differ, so at least one differs from $f(c)$.
````

### Basic Practice

3. Prove that $f(x) = \frac{1}{x}$ is continuous at every $c > 0$ by finding $\delta(\varepsilon, c)$. How does $\delta$ behave as $c \to 0^+$?
4. Let $f$ be continuous at $c$ with $f(c) > 0$. Prove that $f(x) > \frac{f(c)}{2}$ on a neighbourhood of $c$.
5. Determine where $f(x) := x \lfloor x \rfloor$ is continuous.
6. Let $f(x) := x \sin\frac1x$ for $x \neq 0$. Define $f(0)$ so that $f$ is continuous on $\R$, and prove it.

````{admonition} Solution to Exercise 4
:class: dropdown
Apply {prf:ref}`def-continuity` with $\varepsilon := \frac{f(c)}{2} > 0$: there is $\delta$ with $|f(x) - f(c)| < \frac{f(c)}{2}$ for $|x - c| < \delta$, $x \in A$, so $f(x) > f(c) - \frac{f(c)}{2} = \frac{f(c)}{2}$.
````

### Intermediate Practice

7. Let $f : \R \to \R$ be continuous with $f(r) = 0$ for every $r \in \Q$. Prove $f(x) = 0$ for all $x$.
8. Let $f, g : \R \to \R$ be continuous and $f(r) = g(r)$ for all rationals $r$. Prove $f = g$.
9. Let $f$ be continuous on $\R$ and $Z := \{x : f(x) = 0\}$. Show that if $x_n \in Z$ and $x_n \to x$, then $x \in Z$.
10. Show that $|f|$ is continuous wherever $f$ is. Find a function $f$ discontinuous everywhere with $|f|$ continuous everywhere.

### Valid or invalid argument?

11. *"Claim: $f(x) = \frac1x$ is not continuous on $(0, 1)$. Proof: as $x \to 0^+$, $f(x) \to +\infty$, so $f$ has an infinite discontinuity at $0$."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** $0$ is not in $(0, 1)$, so continuity on $(0, 1)$ says nothing about $0$. In fact $\frac1x$ is continuous at every $c \in (0, 1)$ (Exercise 3). What the argument shows is that $f$ cannot be extended continuously to $[0, 1)$.
````

### Counterexample hunt

12. Find a function $f : [0, 1] \to \R$ that is discontinuous at every point of $[0, 1]$ but such that $f^2$ is continuous on $[0, 1]$.

### Is it true?

13. Decide, and prove or disprove: (a) if $f$ is continuous at $c$ and $g$ is discontinuous at $c$, then $f + g$ is discontinuous at $c$; (b) if $f$ and $g$ are discontinuous at $c$, then $fg$ is discontinuous at $c$; (c) a function continuous at every irrational number is continuous at every point.

### Python Practice

14. Repeat the $\delta(\varepsilon, c)$ calculation for 2015 with $\varepsilon = 0.5$ and $\varepsilon = 2$. How does the minimum $\delta$ scale with $\varepsilon$? Explain using the slopes.
15. For the national infant mortality rate held constant over each year (Chapter 3 data), list the year boundaries where the step function is discontinuous and those where it is continuous.

### Challenge

16. Prove that Thomae's function is not continuous at any rational point using the $\varepsilon$–$\delta$ definition directly.
17. Let $f : \R \to \R$ satisfy $f(x + y) = f(x) + f(y)$ and be continuous at $0$. Prove $f(x) = cx$ for some constant $c$.

## 5.1.8 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why a function defined only on whole days is automatically "continuous" and why that tells you nothing about the weather. Then explain Thomae's function: how can a function be continuous at every irrational number and discontinuous at every rational number, when both kinds of numbers are everywhere?
```

## 5.1.9 Summary

$f$ is continuous at $c$ in its domain if for every $\varepsilon > 0$ there is $\delta > 0$ such that $|f(x) - f(c)| < \varepsilon$ whenever $x$ is in the domain and $|x - c| < \delta$. At a cluster point this means $\lim_{x \to c} f(x) = f(c)$; at an isolated point it is automatic. Equivalently, $f(x_n) \to f(c)$ for every sequence $x_n \to c$, and one bad sequence proves discontinuity. Polynomials, $\sin$, $\cos$ and $\sqrt x$ are continuous; $\operatorname{sgn}$ jumps at $0$; Dirichlet's function is nowhere continuous; Thomae's function is continuous exactly at the irrationals. The $\delta$ needed at a point measures local sensitivity, and step functions from reporting schedules are discontinuous where their values change.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §5.1, "Continuous Functions," pp. 125–130 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §5.1, "Limits and Continuity," pp. 108–114, and §5.2, "Discontinuous Functions," pp. 114–120 {cite}`davidson_donsig_2002`.
