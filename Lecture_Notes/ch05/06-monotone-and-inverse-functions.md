# 5.6 · Monotone and Inverse Functions

<!--PHOTO-->
```{figure} figures/photo_0506.jpg
:alt: Raindrops falling into a puddle
:width: 60%
:align: center

Photo: KNOW MALTA by Peter Grima, CC BY-SA 2.0, via Wikimedia Commons.
```
<!--/PHOTO-->



Running totals, running records and cumulative distributions never go down: they are **monotone** functions. This section shows that monotone functions are well behaved in a precise sense. They have one-sided limits everywhere, their only possible discontinuities are jumps, and they have at most countably many jumps. When a continuous function is strictly monotone on an interval, it has an inverse function, and the inverse is also continuous. This gives roots $x^{1/n}$, and in data it answers questions such as "by which day had half of the year's rain fallen?"

## 5.6.0 Objectives

**You will understand**

- increasing, decreasing and strictly monotone functions on an interval;
- why a monotone function has one-sided limits at every point, equal to a supremum or infimum;
- why a monotone function can only have jump discontinuities, and at most countably many;
- the Continuous Inverse Theorem, and why strict monotonicity and continuity are both needed.

**You will be able to**

- compute one-sided limits and jumps of monotone functions;
- prove that a monotone function on an interval is continuous if and only if its range is an interval, in simple cases;
- show that a continuous strictly increasing function has a continuous strictly increasing inverse, and use it to define $x^{1/n}$;
- compute cumulative rainfall and its (generalized) inverse in Python, and evaluate an inverse numerically by bisection.

## 5.6.1 Motivation: when had half the rain fallen?

Let $R(t)$ be the rain at Atlanta's airport from January 1 to the end of day $t$ of a year {cite}`ghcnd_v3`. $R$ is increasing: it stays flat on dry days and jumps on wet ones. In 2015, a wet year with $1{,}737.6$ mm, $R$ has 148 jumps and is flat on the other 217 days. A natural question runs backwards: on which day had $R$ reached half the annual total? That asks for an **inverse** of $R$. Because $R$ is flat on dry days, it is not strictly increasing, so an exact inverse does not exist; a *generalized* inverse (the first time $R$ reaches a level) does. Joining the daily totals by straight lines gives a continuous increasing curve, and in 2015 it reaches half the annual total at about day $194.85$, in mid-July.

## 5.6.2 Monotone functions and their limits

```{prf:definition} Monotone functions
:label: def-monotone-function
Let $A \subseteq \R$. $f : A \to \R$ is **increasing** on $A$ if $x_1 < x_2$ in $A$ implies $f(x_1) \le f(x_2)$, and **strictly increasing** if it implies $f(x_1) < f(x_2)$. **Decreasing** and **strictly decreasing** are defined similarly. $f$ is **monotone** if it is increasing or decreasing.
```

```{prf:theorem} One-sided limits of monotone functions
:label: thm-monotone-one-sided
Let $f$ be increasing on an interval $I$, and let $c \in I$ not be an endpoint of $I$. Then

$$
\lim_{x \to c^-} f(x) = \sup\{f(x) : x \in I,\ x < c\}, \qquad \lim_{x \to c^+} f(x) = \inf\{f(x) : x \in I,\ x > c\},
$$

and $\lim_{x \to c^-} f(x) \le f(c) \le \lim_{x \to c^+} f(x)$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | $\{f(x) : x < c\}$ is nonempty and bounded above by $f(c)$, so $L := \sup\{f(x) : x < c\}$ exists and $L \le f(c)$. | $f$ increasing; Completeness Property |
| 2 | Given $\varepsilon > 0$, there is $x_\varepsilon < c$ in $I$ with $L - \varepsilon < f(x_\varepsilon) \le L$. | $L - \varepsilon$ is not an upper bound |
| 3 | Let $\delta := c - x_\varepsilon$. For $c - \delta < x < c$: $L - \varepsilon < f(x_\varepsilon) \le f(x) \le L$. | $f$ increasing |
| 4 | So $\lim_{x \to c^-} f(x) = L$. The right-hand limit is similar, using the infimum. | {prf:ref}`def-one-sided` |

$\blacksquare$

```{prf:definition} Jump
:label: def-jump
For $f$ increasing on $I$ and $c$ an interior point, the **jump** of $f$ at $c$ is $j_f(c) := \lim_{x \to c^+} f(x) - \lim_{x \to c^-} f(x) \ge 0$.
```

```{prf:corollary} Continuity of monotone functions
:label: cor-monotone-continuity
An increasing function $f$ is continuous at an interior point $c$ if and only if $j_f(c) = 0$. So every discontinuity of a monotone function is a jump.
```

```{prf:theorem} Countably many jumps
:label: thm-countable-jumps
A monotone function on an interval $I$ has at most countably many points of discontinuity.
```

*Proof sketch.* Suppose $f$ is increasing on $[a, b]$. The jumps are non-overlapping intervals inside $[f(a), f(b)]$, so for each $k \in \N$ at most $k(f(b) - f(a))$ jumps can have size at least $\frac1k$. The set of all discontinuities is the union over $k$ of these finite sets, so it is countable (Section 1.3). For a general interval, write it as a countable union of closed bounded intervals. $\blacksquare$

Compare Thomae's function (Section 5.1), which has a discontinuity at every rational point. It is not monotone, but its discontinuities are also countable.

## 5.6.3 Inverse functions

A strictly monotone function is injective, so it has an inverse defined on its range. The question is whether the inverse is continuous.

```{prf:theorem} Continuous Inverse Theorem
:label: thm-continuous-inverse
Let $I$ be an interval and $f : I \to \R$ strictly increasing and continuous on $I$. Then $J := f(I)$ is an interval, and the inverse $g := f^{-1} : J \to \R$ is strictly increasing and continuous on $J$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | $J = f(I)$ is an interval. | Preservation of Intervals (Section 5.3) |
| 2 | $g$ is strictly increasing: if $y_1 < y_2$ in $J$ and $g(y_1) \ge g(y_2)$, then $y_1 = f(g(y_1)) \ge f(g(y_2)) = y_2$. Contradiction. | $f$ increasing |
| 3 | Suppose $g$ is discontinuous at some interior $c \in J$. Then $g$ has a jump: $g(c^-) < g(c^+)$. | {prf:ref}`cor-monotone-continuity` |
| 4 | Any $x$ with $g(c^-) < x < g(c^+)$ and $x \neq g(c)$ is in $I$ (an interval) but not in the range of $g$, which is $I$. Contradiction. (Endpoints of $J$ are handled the same way with one-sided limits.) | Range of $g$ is $I$ |

$\blacksquare$

```{prf:example} $n$-th roots
:label: ex-nth-root
For $n \in \N$, $f(x) := x^n$ is continuous and strictly increasing on $[0, \infty)$, and $f([0, \infty)) = [0, \infty)$ (by the IVT and since $x^n \ge x$ for $x \ge 1$). So it has a continuous strictly increasing inverse $x \mapsto x^{1/n}$ on $[0, \infty)$. This gives a second proof that $\sqrt 2$ exists. For odd $n$, the same argument on $\R$ gives $x^{1/n}$ for negative $x$.
```

```{prf:example} An inverse with no formula
:label: ex-inverse-no-formula
$f(x) := x^3 + x$ is continuous and strictly increasing on $\R$ (a sum of strictly increasing functions), with range $\R$. Its inverse is continuous, but has no simple formula. It can be evaluated by bisection: $f^{-1}(y)$ is the root of $f(x) - y$.
```

Both hypotheses are needed. The function $f(x) := x$ for $x \in [0, 1]$, $f(x) := x + 1$ for $x \in (1, 2]$ is strictly increasing but not continuous, its range $[0, 1] \cup (2, 3]$ is not an interval, and its inverse has a jump in its domain. And a continuous function that is not strictly monotone, such as $x^2$ on $[-1, 1]$, is not injective.

## 5.6.4 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Assuming increasing means strictly increasing.** Cumulative totals are increasing but flat when nothing is added, so they have no exact inverse there. Use a generalized inverse, $\min\{t : R(t) \ge q\}$, and say so.

**Forgetting that $f^{-1}$ is defined on the range.** The inverse of $f(x) = e^x$ is defined on $(0, \infty)$, not on $\R$.

**Thinking monotone functions are continuous.** Monotone functions can jump (the floor function, cumulative totals as step functions). They just cannot do anything worse than jump.

**Writing $f^{-1}$ for $\frac1f$.** The inverse function and the reciprocal are different.
```

## 5.6.5 Quick Check

1. Find the one-sided limits and jump of $\lfloor x \rfloor$ at $x = 3$.
2. Is $f(x) = x^3$ strictly increasing on $\R$? What is its inverse?
3. Is $f(x) = x + \operatorname{sgn}(x)$ strictly increasing? Is it continuous? What is its range?
4. Why does a continuous increasing function on $[a, b]$ that is constant on $[c, d] \subset [a, b]$ fail to have an inverse?

````{admonition} Answers to Quick Checks
:class: dropdown
1. Left limit $2$, right limit $3$, jump $1$.
2. Yes. $f^{-1}(y) = y^{1/3}$ (the real cube root).
3. Strictly increasing, yes. Not continuous at $0$ (jump $2$). Range $(-\infty, -1) \cup \{0\} \cup (1, \infty)$, not an interval.
4. It is not injective: all points of $[c, d]$ have the same value.
````

## 5.6.6 Now do it in Python

```python
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
d["year"] = d.Date.dt.year
rows = []
for yr, g in d.groupby("year"):
    p = g.PRCP_mm.to_numpy()
    cum = np.cumsum(p)                       # step function R(t): rain up to the end of day t; increasing
    total = float(cum[-1])
    wet = int((p > 0).sum())                 # jumps of the step function = days with rain
    # Piecewise-linear version through (0, 0), (1, cum_1), ... is continuous and increasing; it is strictly
    # increasing except on dry days. Its generalized inverse at q: least t with R(t) >= q
    q = total / 2
    k = int(np.argmax(cum >= q))             # 0-based day index where half is first reached
    prev = cum[k - 1] if k > 0 else 0.0
    t_half = k + (q - prev) / (cum[k] - prev)
    rows.append((yr, round(total, 1), wet, len(p) - wet, round(float(t_half), 2), str(g.Date.iloc[k].date())))
print("year, total mm, days with a jump (rain), flat days, interpolated day half the total was reached, date")
for r in rows:
    print(r)
largest = d.loc[d.PRCP_mm.idxmax()]
print(f"largest single jump: {largest.PRCP_mm} mm on {largest.Date.date()}")

# Strictly increasing continuous functions have continuous inverses: x -> x^3 + x on [0, 2]
f = lambda x: x**3 + x
def finv(y, lo=0.0, hi=2.0):
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < y else (lo, m)
    return (lo + hi) / 2
for yv in [1, 2, 5, 10]:
    x = finv(yv)
    print(f"f^-1({yv}) = {x:.10f}, check f(x) = {f(x):.10f}")
```

Output:

```text
year, total mm, days with a jump (rain), flat days, interpolated day half the total was reached, date
(2015, 1737.6, 148, 217, 194.85, '2015-07-14')
(2016, 983.1, 88, 278, 157.04, '2016-06-06')
(2017, 1333.4, 121, 244, 167.95, '2017-06-17')
(2018, 1779.6, 140, 225, 201.96, '2018-07-21')
(2019, 1111.4, 119, 246, 158.01, '2019-06-08')
(2020, 1701.6, 138, 228, 145.19, '2020-05-25')
(2021, 1367.3, 122, 243, 182.73, '2021-07-02')
(2022, 1223.5, 116, 249, 165.94, '2022-06-15')
(2023, 1043.0, 105, 260, 141.05, '2023-05-22')
(2024, 1604.9, 106, 260, 188.8, '2024-07-07')
largest single jump: 115.6 mm on 2020-10-10
f^-1(1) = 0.6823278038, check f(x) = 1.0000000000
f^-1(2) = 1.0000000000, check f(x) = 2.0000000000
f^-1(5) = 1.5159802277, check f(x) = 5.0000000000
f^-1(10) = 2.0000000000, check f(x) = 10.0000000000
```

**Reading the output.**

- Annual rainfall ranged from $983.1$ mm (2016) to $1{,}779.6$ mm (2018). As a step function, cumulative rainfall $R$ is increasing, with one jump per wet day: from 88 jumps (2016) to 148 (2015). Its discontinuities are finite in number, as {prf:ref}`thm-countable-jumps` allows, and all are jumps.
- The generalized inverse at half the annual total varies from day $141.05$ (May 22, 2023) to day $201.96$ (July 21, 2018). The fractional day comes from joining daily totals by straight lines, which makes $R$ continuous; on dry days that curve is flat, so the "first time" convention matters.
- The largest single jump was $115.6$ mm on October 10, 2020.
- For $f(x) = x^3 + x$, bisection evaluates the inverse: $f^{-1}(2) = 1$ and $f^{-1}(10) = 2$ exactly, and $f^{-1}(1) \approx 0.6823$ and $f^{-1}(5) \approx 1.5160$, with $f$ of the computed value matching the target to 10 decimal places.

```{admonition} Data Science Connection
:class: tip
**Quantiles are generalized inverses.** A cumulative distribution function $F$ is increasing, and the $q$-quantile is $\min\{x : F(x) \ge q\}$. The median day of the rain season is the same construction. Software packages differ in how they interpolate between data points, which is why different tools can report slightly different quantiles.

**Monotone transformations.** Strictly increasing transformations (logs, square roots, unit conversions) preserve order, so they preserve rankings, medians and quantiles: the median of $\log X$ is the log of the median of $X$. Means are not preserved.

**Cumulative series.** Running totals of non-negative quantities (rainfall, cases, sales) are monotone, so they can only jump, never oscillate. A decrease in a reported cumulative series is a sign of a data correction.
```

```{admonition} Looking Ahead
:class: seealso
This completes the syllabus. Monotone functions return in integration (every monotone function on $[a, b]$ is Riemann integrable) and in probability (distribution functions). The Continuous Inverse Theorem is the first step towards the derivative of an inverse function.
```

## 5.6.7 Exercises

### Quick Check

1. Let $f(x) := 2x + 1$ on $[0, 3]$. Find $f([0, 3])$ and $f^{-1}$.
2. Find all discontinuities and jumps of $f(x) := \lfloor 2x \rfloor$ on $[0, 2]$.

````{admonition} Answers
:class: dropdown
1. $[1, 7]$, and $f^{-1}(y) = \frac{y - 1}{2}$. 2. Jumps of size $1$ at $x = \frac12, 1, \frac32$, and at $x = 2$ (a left-hand jump at the endpoint, since $f(2) = 4$ and the left limit is $3$).
````

### Basic Practice

3. Prove the right-hand part of {prf:ref}`thm-monotone-one-sided`.
4. Let $f$ be increasing on $[a, b]$. Prove that $f$ is continuous at $a$ if and only if $f(a) = \lim_{x \to a^+} f(x)$.
5. Show that $f(x) := \frac{x}{1 + |x|}$ is strictly increasing on $\R$, find its range, and find its inverse.
6. Let $f$ and $g$ be increasing on $I$. Show $f + g$ is increasing. Is $fg$ increasing?

````{admonition} Solution to Exercise 5
:class: dropdown
For $x \ge 0$, $f(x) = \frac{x}{1 + x} = 1 - \frac{1}{1 + x}$, increasing with values in $[0, 1)$. For $x < 0$, $f(x) = \frac{x}{1 - x} = -1 + \frac{1}{1 - x}$, increasing with values in $(-1, 0)$. So $f$ is strictly increasing with range $(-1, 1)$. Solving $y = \frac{x}{1 + |x|}$: $f^{-1}(y) = \frac{y}{1 - |y|}$.
````

### Intermediate Practice

7. Let $f : [a, b] \to \R$ be increasing. Prove that $\sum_{k=1}^n j_f(c_k) \le f(b) - f(a)$ for any interior points $a < c_1 < \cdots < c_n < b$.
8. Prove that an increasing function on an interval whose range is an interval is continuous.
9. Construct an increasing function on $[0, 1]$ that is discontinuous at every rational number. *(Order the rationals as $r_1, r_2, \ldots$ and add jumps of size $2^{-k}$ at $r_k$.)*
10. Let $f$ be continuous and strictly decreasing on $I$. State and prove the Continuous Inverse Theorem for $f$.

### Valid or invalid argument?

11. *"Claim: $f(x) = x^2$ has a continuous inverse on $[-1, 1]$. Proof: $f$ is continuous on $[-1, 1]$, so by the Continuous Inverse Theorem its inverse is continuous."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The theorem needs $f$ to be strictly monotone. $x^2$ is not injective on $[-1, 1]$ ($f(-\frac12) = f(\frac12)$), so it has no inverse there. Restricted to $[0, 1]$, it does, and the inverse is $\sqrt y$.
````

### Counterexample hunt

12. Find a strictly increasing function on $[0, 1]$ whose inverse (on the range) is not continuous.

### Is it true?

13. Decide, and prove or disprove: (a) the composition of two increasing functions is increasing; (b) if $f$ is continuous and injective on an interval, then $f^{-1}$ is continuous; (c) a monotone function on $\R$ is continuous at all but finitely many points.

### Python Practice

14. For each year, compute the generalized inverse of cumulative rainfall at $25\%$, $50\%$ and $75\%$ of the annual total (the "quartile days"). Which year had its rain most concentrated in time?
15. Write a general `inverse(f, y, lo, hi)` by bisection for a continuous strictly increasing $f$, with a tolerance argument. Use it to evaluate the inverse of the seasonal model $M(x)$ on the rising half of the year $[16.5, 199.1]$ at $y = 25, 30, 33$.

### Challenge

16. Prove {prf:ref}`thm-countable-jumps` in full for an increasing function on an open interval $(a, b)$, possibly unbounded.
17. Let $f : I \to \R$ be continuous and injective on an interval $I$. Prove that $f$ is strictly monotone. *(Compare with Section 5.3, Challenge 17.)*

## 5.6.8 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why cumulative rainfall can jump but can never wiggle, and what that has to do with monotone functions having only jump discontinuities. Then explain why "the day by which half the year's rain had fallen" needs a convention when there are dry days.
```

## 5.6.9 Summary

Monotone functions on an interval have one-sided limits at every point, given by suprema and infima, and their only discontinuities are jumps; there are at most countably many jumps. A monotone function on an interval is continuous exactly when it has no jumps, which happens when its range is an interval. If $f$ is continuous and strictly increasing on an interval, its range is an interval and its inverse is continuous and strictly increasing; this defines $x^{1/n}$ and inverses with no formula, which can be evaluated by bisection. Cumulative totals in data are monotone, and their generalized inverses are quantiles, such as the day by which half a year's rain had fallen.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §5.6, "Monotone and Inverse Functions," pp. 153–160 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §5.7, "Monotone Functions," pp. 135–140, including Theorem 5.7.5 (countably many discontinuities) and Theorem 5.7.6 (continuous inverses) {cite}`davidson_donsig_2002`.
