# 2.4 · Applications of the Supremum Property

<!--PHOTO-->
```{figure} figures/photo_0204.jpg
:alt: The Atlanta skyline seen from a highway
:width: 60%
:align: center

Photo: Marc Merlin, CC BY-SA 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





The Completeness Property is short, but it has strong consequences. This section uses it to prove four facts used throughout analysis: suprema of functions behave well under addition; the natural numbers are unbounded (the **Archimedean Property**); $\sqrt 2$ exists as a real number; and rational numbers lie between any two real numbers (**density**).

## 2.4.0 Objectives

**You will understand**

- how the supremum of a function relates to the suprema of sums and of pieces of its domain;
- why the Archimedean Property needs completeness, and what it means: no real number is "infinitely large" compared with $1$;
- how completeness produces numbers, such as $\sqrt 2$, that $\Q$ lacks;
- that $\Q$ is dense in $\R$ even though it is countable.

**You will be able to**

- prove $\sup(f + g) \le \sup f + \sup g$ and give an example where the inequality is strict;
- use the Archimedean Property to find $n$ with $\frac1n < \varepsilon$, a step that appears in almost every limit proof;
- prove that a supremum satisfies an equation, by ruling out "too small" and "too large";
- find a rational (and an irrational) number between two given reals;
- check these facts in Python on NOAA data and with exact rational arithmetic.

## 2.4.1 Motivation: the widest daily swing

For each year, consider the largest daily temperature range, $\sup (\text{TMAX} - \text{TMIN})$ over the days of that year. A quick upper bound is the year's highest maximum minus its lowest minimum, $\sup \text{TMAX} - \inf \text{TMIN}$. In Atlanta in 2022 these are $22.7^\circ$C and $50.4^\circ$C {cite}`ghcnd_v3`. The bound is valid but loose, because the hottest afternoon and the coldest night fall in different seasons. Theorem {prf:ref}`thm-sup-sum` explains why the bound always holds and when it is far from sharp.

## 2.4.2 Suprema of functions

For a function $f : D \to \R$, write $\sup_{x \in D} f(x) := \sup f(D)$, the supremum of its range. $f$ is **bounded above** if $f(D)$ is bounded above.

```{prf:theorem} Suprema of sums
:label: thm-sup-sum
Let $f, g : D \to \R$ be bounded above on a nonempty set $D$. Then

$$
\sup_{x \in D} \big(f(x) + g(x)\big) \le \sup_{x \in D} f(x) + \sup_{x \in D} g(x).
$$
```

| Step | Statement | Reason |
|---|---|---|
| 1 | For each $x \in D$: $f(x) \le \sup f$ and $g(x) \le \sup g$. | Definition of upper bound |
| 2 | For each $x \in D$: $f(x) + g(x) \le \sup f + \sup g$. | Add the inequalities in Step 1 |
| 3 | $\sup f + \sup g$ is an upper bound of $\{f(x) + g(x) : x \in D\}$. | Step 2 |
| 4 | $\sup (f + g) \le \sup f + \sup g$. | The supremum is the *least* upper bound |

$\blacksquare$

```{prf:example} Strict inequality
:label: ex-sup-strict
On $D = [0, 1]$, let $f(x) := x$ and $g(x) := 1 - x$. Then $\sup f = \sup g = 1$, but $f(x) + g(x) = 1$ for all $x$, so $\sup(f + g) = 1 < 2$. The two suprema are reached at different points ($x = 1$ and $x = 0$), so they cannot be added at a single point. The temperature example fails to be sharp for the same reason.
```

## 2.4.3 The Archimedean Property

```{prf:theorem} Archimedean Property
:label: thm-archimedean
If $x \in \R$, there is $n_x \in \N$ with $x < n_x$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $n \le x$ for every $n \in \N$. | Assumption for contradiction |
| 2 | $\N$ is nonempty and bounded above, so $u := \sup \N$ exists. | Completeness Property |
| 3 | $u - 1$ is not an upper bound of $\N$, so there is $m \in \N$ with $u - 1 < m$. | $u - 1 < u$ and $u$ is the *least* upper bound |
| 4 | $u < m + 1$, and $m + 1 \in \N$. | Add $1$ to Step 3 |
| 5 | $u$ is not an upper bound of $\N$. | Step 4 |
| 6 | Contradiction with Step 2. So some $n \in \N$ satisfies $n > x$. | |

$\blacksquare$

The following forms are the ones used in practice.

```{prf:corollary} Forms of the Archimedean Property
:label: cor-archimedean
1. $\inf\{\frac1n : n \in \N\} = 0$.
2. If $t > 0$, there is $n_t \in \N$ with $0 < \frac{1}{n_t} < t$.
3. If $y > 0$, there is $n_y \in \N$ with $n_y - 1 \le y < n_y$.
```

*Proof of 2.* Apply {prf:ref}`thm-archimedean` to $x = \frac1t$: there is $n$ with $\frac1t < n$, and multiplying by the positive number $\frac{t}{n}$ gives $\frac1n < t$. Part 1 follows: $0$ is a lower bound, and by part 2 no $t > 0$ is a lower bound. For part 3, the set $\{m \in \N : y < m\}$ is nonempty by the theorem; let $n_y$ be its least element (Well-Ordering Property). Then $n_y - 1$ is not in the set, so $n_y - 1 \le y$. $\blacksquare$

Part 2 is the step "choose $n$ so large that $\frac1n < \varepsilon$," which appears in nearly every convergence proof in Chapter 3.

## 2.4.4 Existence of $\sqrt 2$

```{prf:theorem} $\sqrt 2$ exists in $\R$
:label: thm-sqrt2-exists
There is a positive real number $x$ with $x^2 = 2$.
```

*Proof.* Let $S := \{s \in \R : 0 \le s,\ s^2 < 2\}$. $S$ is nonempty ($1 \in S$) and bounded above by $2$ (if $t > 2$ then $t^2 > 4$). By completeness, $x := \sup S$ exists, and $x \ge 1$. We rule out $x^2 < 2$ and $x^2 > 2$.

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $x^2 < 2$. For $n \in \N$, $\left(x + \tfrac1n\right)^2 \le x^2 + \tfrac1n(2x + 1)$. | Expand, and use $\frac{1}{n^2} \le \frac1n$ |
| 2 | Choose $n$ with $\frac1n < \dfrac{2 - x^2}{2x + 1}$. | {prf:ref}`cor-archimedean`, part 2, since the right side is positive |
| 3 | $\left(x + \tfrac1n\right)^2 < x^2 + (2 - x^2) = 2$, so $x + \frac1n \in S$. | Steps 1–2 |
| 4 | Contradiction: $x + \frac1n > x = \sup S$. So $x^2 \ge 2$. | $x$ is an upper bound of $S$ |
| 5 | Suppose $x^2 > 2$. For $m \in \N$, $\left(x - \tfrac1m\right)^2 \ge x^2 - \tfrac{2x}{m}$. | Expand and drop $\frac{1}{m^2} > 0$ |
| 6 | Choose $m$ with $\frac1m < \dfrac{x^2 - 2}{2x}$. Then $\left(x - \tfrac1m\right)^2 > 2$, and $x - \frac1m > 0$. | {prf:ref}`cor-archimedean`; also $\frac1m < \frac{x^2 - 2}{2x} < \frac{x}{2}$ |
| 7 | Every $s \in S$ satisfies $s^2 < 2 < \left(x - \tfrac1m\right)^2$, so $s < x - \frac1m$. | Both numbers are nonnegative (Section 2.1, Exercise 8) |
| 8 | $x - \frac1m$ is an upper bound of $S$ smaller than $x$. Contradiction. So $x^2 \le 2$. | $x$ is the *least* upper bound |
| 9 | $x^2 = 2$. | Steps 4 and 8, trichotomy |

$\blacksquare$

The same argument, with more algebra, shows that every $a > 0$ has a unique positive $n$-th root. The method, "show the supremum can be neither too small nor too large," is used again in Section 5.3 to prove the Intermediate Value Theorem.

## 2.4.5 Density of the rationals

```{prf:theorem} Density Theorem
:label: thm-density
If $x, y \in \R$ and $x < y$, there is a rational number $r$ with $x < r < y$.
```

*Proof for $0 < x < y$.* Since $y - x > 0$, the Archimedean Property gives $n \in \N$ with $n(y - x) > 1$, that is, $nx + 1 < ny$. Since $nx > 0$, {prf:ref}`cor-archimedean`, part 3, gives $m \in \N$ with $m - 1 \le nx < m$. Then $nx < m \le nx + 1 < ny$, so dividing by $n$ gives $x < \frac mn < y$. The cases $x \le 0$ are Exercise 9. $\blacksquare$

```{prf:corollary} Irrationals are dense too
:label: cor-irrational-dense
If $x < y$, there is an irrational number $z$ with $x < z < y$.
```

*Proof.* Apply the Density Theorem to $\frac{x}{\sqrt 2} < \frac{y}{\sqrt 2}$ to get a rational $r \neq 0$ between them. (If the theorem gives $r = 0$, apply it again to $0 < \frac{y}{\sqrt 2}$.) Then $z := r\sqrt 2$ satisfies $x < z < y$, and $z$ is irrational because $\sqrt 2 = z/r$ would otherwise be rational. $\blacksquare$

## 2.4.6 Common mistakes

```{admonition} Common Mistakes
:class: warning
**"$\sup(f + g) = \sup f + \sup g$."** Only "$\le$" holds in general ({prf:ref}`ex-sup-strict`).

**Treating the Archimedean Property as obvious.** It is not an axiom here. It is a consequence of completeness. There are ordered fields (not $\R$) in which it fails.

**Choosing $n$ in the wrong order.** In "for every $\varepsilon > 0$ there is $n$ with $\frac1n < \varepsilon$," the number $n$ depends on $\varepsilon$. You cannot choose one $n$ that works for every $\varepsilon$.

**Confusing dense with "all."** Between any two reals there is a rational, yet most reals are irrational: $\Q$ is countable and $\R$ is not (Section 2.5).

**Using $\sqrt 2$ before proving it exists.** In this course, "$\sqrt a$" for $a > 0$ is justified by {prf:ref}`thm-sqrt2-exists` and its generalization.
```

## 2.4.7 Quick Check

1. Find the least $n \in \N$ with $\frac1n < 0.003$.
2. Find a rational number strictly between $\sqrt 2$ and $1.415$.
3. On $D = [-1, 1]$, compute $\sup f$, $\sup g$ and $\sup(f + g)$ for $f(x) = x^2$ and $g(x) = -x^2$.
4. Is $\{n \in \N : n < 10^{100}\}$ bounded above? Is $\N$?

````{admonition} Answers to Quick Checks
:class: dropdown
1. $\frac1n < 0.003 \iff n > 333.\overline{3}$, so $n = 334$.
2. $\sqrt 2 = 1.41421\ldots$, so $1.4143 = \frac{14143}{10000}$ works.
3. $\sup f = 1$, $\sup g = 0$, $\sup(f + g) = \sup 0 = 0 < 1$.
4. Yes, by $10^{100}$. No, by the Archimedean Property.
````

## 2.4.8 Now do it in Python

```python
import math
from fractions import Fraction
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
d["Year"] = d["Date"].dt.year

# 1. sup(f + g) <= sup f + sup g, with f = TMAX and g = -TMIN on the days of each year
rows = []
for y, g in d.groupby("Year"):
    lhs = (g.TMAX_C - g.TMIN_C).max()                  # sup of daily range
    rhs = g.TMAX_C.max() + (-g.TMIN_C).max()           # sup TMAX - inf TMIN
    rows.append((y, round(lhs, 1), round(rhs, 1)))
print("year, sup(TMAX - TMIN), sup TMAX - inf TMIN")
for r in rows:
    print(*r)
print("inequality holds every year:", all(l <= r for _, l, r in rows))

# 2. Archimedean property: for t > 0 find the least n with 1/n < t
for t in [0.5, 0.01, 0.0003]:
    n = math.floor(1 / t) + 1
    print(f"t = {t}: least n with 1/n < t is {n} (1/n = {1/n:.6g}); n-1 fails: {1/(n-1) >= t}")

# 3. sqrt(2) = sup{x >= 0 : x^2 < 2}, approximated by bisection on [1, 2]
lo, hi = Fraction(1), Fraction(2)
for _ in range(30):
    mid = (lo + hi) / 2
    if mid * mid < 2:
        lo = mid
    else:
        hi = mid
print("after 30 halvings:", float(lo), "<= sqrt 2 <=", float(hi), "| width =", float(hi - lo))
print("lo^2 < 2 < hi^2:", lo * lo < 2 < hi * hi, "| math.sqrt(2) =", math.sqrt(2))

# 4. Density: a rational strictly between two readings that differ by 0.1 C
x, y = Fraction(378, 10), Fraction(379, 10)
n = math.floor(1 / (y - x)) + 1                        # n(y - x) > 1
m = math.floor(n * x) + 1                              # nx < m < ny
print(f"n = {n}, m = {m}: {x} < {Fraction(m, n)} < {y} :", x < Fraction(m, n) < y)
```

Output:

```text
year, sup(TMAX - TMIN), sup TMAX - inf TMIN
2015 21.0 47.7
2016 21.6 44.4
2017 18.9 43.7
2018 22.2 45.5
2019 21.1 43.3
2020 18.8 41.1
2021 18.4 39.9
2022 22.7 50.4
2023 19.5 39.3
2024 17.7 48.3
inequality holds every year: True
t = 0.5: least n with 1/n < t is 3 (1/n = 0.333333); n-1 fails: True
t = 0.01: least n with 1/n < t is 101 (1/n = 0.00990099); n-1 fails: True
t = 0.0003: least n with 1/n < t is 3334 (1/n = 0.00029994); n-1 fails: True
after 30 halvings: 1.4142135614529252 <= sqrt 2 <= 1.4142135623842478 | width = 9.313225746154785e-10
lo^2 < 2 < hi^2: True | math.sqrt(2) = 1.4142135623730951
n = 11, m = 416: 189/5 < 416/11 < 379/10 : True
```

**Reading the output.**

- In every year, the largest daily range is far below $\sup \text{TMAX} - \inf \text{TMIN}$, by about 20 to 31 degrees. {prf:ref}`thm-sup-sum` guarantees "$\le$." The large gap happens because the two suprema occur in different seasons, as in {prf:ref}`ex-sup-strict`.
- For $t = 0.5, 0.01, 0.0003$ the code finds the least $n$ with $\frac1n < t$ and confirms that $n - 1$ fails. The formula $n = \lfloor 1/t \rfloor + 1$ is the constructive version of {prf:ref}`cor-archimedean`.
- Thirty bisection steps trap $\sqrt 2$ in an interval of width $2^{-30} \approx 9.3 \times 10^{-10}$, with endpoints that are exact rationals satisfying $\text{lo}^2 < 2 < \text{hi}^2$. Every endpoint is rational, but the number they close in on is not. Completeness is what guarantees there is a number there at all.
- The density construction finds $\frac{416}{11} \approx 37.818$ strictly between the readings $37.8$ and $37.9$, using $n = 11$ and $m = 416$ exactly as in the proof of {prf:ref}`thm-density`.

```{admonition} Data Science Connection
:class: tip
**Combining worst cases overstates risk.** Adding the worst value of each component, as in $\sup f + \sup g$, gives a valid but often very loose bound when the worst cases do not happen together. Risk models and capacity planning that add up separate maxima can be extremely conservative. Seeing how far apart the two sides of {prf:ref}`thm-sup-sum` are in real data is a quick way to see whether worst cases tend to coincide.

**Every computer number is rational.** Floating-point numbers are rationals with power-of-two denominators. Algorithms such as bisection produce rational approximations that close in on real numbers like $\sqrt 2$. Density is the reason this works: there is always a representable rational within any tolerance you choose.
```

```{admonition} Looking Ahead
:class: seealso
Section 2.5 turns bisection into a theorem, the Nested Intervals Property, and uses it to show that $\R$ is uncountable. In Chapter 3, {prf:ref}`cor-archimedean` is the first step of the proof that $\frac1n \to 0$.
```

## 2.4.9 Exercises

### Quick Check

1. Find $n \in \N$ with $\frac{1}{n^2} < 10^{-6}$.
2. Find a rational number between $\frac{5}{7}$ and $\frac{5}{7} + 10^{-3}$, using the method in the proof of {prf:ref}`thm-density`.

````{admonition} Answers
:class: dropdown
1. $n > 1000$, so $n = 1001$. 2. $y - x = 10^{-3}$, so take $n = 1001$; $nx = 715$, so $m = 716$, and $\frac{716}{1001} \approx 0.715285$, which lies between $0.714286$ and $0.715286$.
````

### Basic Practice

3. Let $f, g : D \to \R$ be bounded. Prove $\inf f + \inf g \le \inf (f + g)$.
4. Let $f(x) := 2x + 1$ and $g(x) := 3 - x$ on $D := [0, 1]$. Compute $\sup f$, $\sup g$, $\sup(f+g)$, and compare.
5. Prove that $\inf\left\{\frac{1}{2^n} : n \in \N\right\} = 0$. *(Hint: $2^n > n$.)*
6. If $S := \left\{\frac1n - \frac1m : n, m \in \N\right\}$, find $\sup S$ and $\inf S$.

````{admonition} Solution to Exercise 6
:class: dropdown
Every element is $< 1$ (since $\frac1n \le 1$ and $\frac1m > 0$). Taking $n = 1$ and $m$ large gives elements $1 - \frac1m$ arbitrarily close to $1$, so $\sup S = 1$ (not attained). By symmetry ($n \leftrightarrow m$ changes the sign), $\inf S = -1$ (not attained).
````

### Intermediate Practice

7. Prove that for every $a > 0$ there is a positive real $x$ with $x^2 = a$. Follow the proof of {prf:ref}`thm-sqrt2-exists`.
8. Prove that the positive square root is unique: if $x, y > 0$ and $x^2 = y^2$, then $x = y$.
9. Finish the proof of the Density Theorem for the cases $x \le 0 < y$ and $x < y \le 0$.
10. Let $D$ be nonempty, $f : D \to \R$ bounded above, and $D_0 \subseteq D$ nonempty. Show that $\sup_{D_0} f \le \sup_D f$. Interpret this for the 1941 missing day in Section 2.3.

### Valid or invalid argument?

11. *"Claim: $\N$ is bounded above. Proof: $\N \subseteq \R$, and $\R$ is complete, so $\N$ has a supremum, which is an upper bound."* Valid? If not, find the error.

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** Completeness applies only to sets that are *already* bounded above. The argument assumes its conclusion. In fact the proof of {prf:ref}`thm-archimedean` shows that assuming $\N$ is bounded above leads to a contradiction.
````

### Counterexample hunt

12. (a) Find bounded $f, g$ on $\N$ with $\sup(fg) \neq (\sup f)(\sup g)$. (b) Find bounded $f, g$ with $\sup(f + g) = \sup f + \sup g$ but $f \neq g$.

### Is it true?

13. Decide, and prove or disprove: (a) between any two distinct rationals there is an irrational; (b) the set of rationals in $(0, 1)$ has a supremum in $\Q$; (c) the set $\{r \in \Q : r^2 < 2\}$ has a supremum in $\Q$.

### Python Practice

14. For each year in the daily sheet, compute $\sup(\text{TMAX} + \text{TMIN})$ (the warmest "average" day, up to a factor of 2) and compare it with $\sup \text{TMAX} + \sup \text{TMIN}$. Is the gap smaller than for the range? Why would you expect that?
15. Implement the density construction as a function `rational_between(x, y)` using `fractions.Fraction`. Test it on 1,000 random pairs and confirm the result is always strictly between them.

### Challenge

16. Let $S$ be nonempty and bounded above, and let $x := \sup S$. Show that for every $n \in \N$, $x - \frac1n$ is not an upper bound but $x$ is. Use this to show there is a sequence $s_n \in S$ with $x - \frac1n < s_n \le x$.
17. Prove that $x^3 = 2$ has a positive real solution.

## 2.4.10 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why adding "the hottest afternoon of the year" and "the coldest night of the year" overstates the largest daily temperature swing, and connect this to $\sup(f + g) \le \sup f + \sup g$. Then explain in plain words why we need the Completeness Property to know that $\sqrt 2$ exists, even though a computer can print $1.41421356\ldots$.
```

## 2.4.11 Summary

For functions bounded above, $\sup(f + g) \le \sup f + \sup g$, and the inequality is strict when the suprema occur at different points. The Archimedean Property, proved from completeness, says $\N$ is unbounded. Its consequences are $\inf\{\frac1n\} = 0$, the existence of $n$ with $\frac1n < t$ for any $t > 0$, and $n_y - 1 \le y < n_y$. Completeness proves that $\sqrt 2$ exists, by showing that $\sup\{s \ge 0 : s^2 < 2\}$ can have square neither less than nor greater than $2$. The Density Theorem gives a rational strictly between any two reals, and irrationals are dense too. In data, adding separate worst cases overstates the combined worst case, and every computed number is rational.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §2.4, "Applications of the Supremum Property," pp. 40–46 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.5, "Upper and Lower Bounds," pp. 46–51 {cite}`davidson_donsig_2002`.
