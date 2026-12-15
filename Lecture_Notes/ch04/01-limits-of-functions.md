# 4.1 · Limits of Functions

<!--PHOTO-->
```{figure} figures/photo_0401.jpg
:alt: Sensors of an automated weather observing station against a blue sky
:width: 53%
:align: center

Photo: Famartin, CC BY-SA 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





To say "$f(x)$ approaches $L$ as $x$ approaches $c$" we need two things: points of the domain that come arbitrarily close to $c$, and a way to measure "close." The first is the idea of a **cluster point**. The second is the $\varepsilon$–$\delta$ definition, the function version of $\varepsilon$–$K$. This section states both, proves that the definition agrees with a test using sequences, and uses that test to show when a limit does not exist.

## 4.1.0 Objectives

**You will understand**

- what a cluster point of a set is, and why limits are only defined at cluster points of the domain;
- the $\varepsilon$–$\delta$ definition of $\lim_{x \to c} f(x) = L$, and why $x = c$ is excluded;
- the sequential criterion, which links limits of functions to limits of sequences.

**You will be able to**

- find the cluster points of sets such as $(0, 1)$, $\{\frac1n\}$, $\N$ and $\Q$;
- prove limits from the definition, by bounding $|f(x) - L|$ by a multiple of $|x - c|$ near $c$;
- prove that a limit does not exist, using two sequences;
- explain, with Python and NOAA data, why a function on whole days has no limits, and why rounding to $0.1^\circ$C creates jumps.

## 4.1.1 Motivation: temperatures on a grid

NOAA stores Atlanta's daily maximum temperature once per day, rounded to a tenth of a degree Celsius {cite}`ghcnd_v3`. As a function, "day number $\mapsto$ stored temperature" is defined only on the whole numbers $1, 2, \ldots, 3653$. Near $c = 100.3$ there is exactly one day number within $0.5$ of $c$, and no others come closer. So we cannot ask what the stored temperature "approaches" as the day approaches $100.3$: there is nothing to approach along. The actual air temperature varies continuously in time, and that is the kind of function limits are made for. The rounding step adds a second artifact: the stored value jumps from $37.7$ to $37.8$ as the true value crosses $37.75$.

## 4.1.2 Cluster points

```{prf:definition} Cluster point
:label: def-cluster-point
Let $A \subseteq \R$. A point $c \in \R$ is a **cluster point** of $A$ if for every $\delta > 0$ there is at least one point $x \in A$ with $x \neq c$ and $|x - c| < \delta$.
```

A cluster point need not belong to $A$, and a point of $A$ need not be a cluster point.

```{prf:example} Cluster points
:label: ex-cluster-points
1. Every point of $[0, 1]$ is a cluster point of $(0, 1)$.
2. The only cluster point of $A = \{\frac1n : n \in \N\}$ is $0$, which is not in $A$.
3. $\N$ has no cluster points: within $\delta = \frac12$ of any real $c$ there is at most one natural number, and if that number is $c$ itself it does not count.
4. Every real number is a cluster point of $\Q$ (by the Density Theorem).
```

```{prf:theorem} Cluster points and sequences
:label: thm-cluster-seq
$c$ is a cluster point of $A$ if and only if there is a sequence $(a_n)$ in $A$ with $a_n \neq c$ for all $n$ and $a_n \to c$.
```

*Proof.* If $c$ is a cluster point, choose $a_n \in A$ with $0 < |a_n - c| < \frac1n$. Conversely, given $\delta$, some $a_n$ satisfies $|a_n - c| < \delta$, and $a_n \neq c$. $\blacksquare$

## 4.1.3 The definition of the limit

```{prf:definition} Limit of a function
:label: def-function-limit
Let $A \subseteq \R$, $f : A \to \R$, and let $c$ be a cluster point of $A$. A number $L$ is a **limit of $f$ at $c$** if for every $\varepsilon > 0$ there is $\delta > 0$ such that

$$
x \in A \text{ and } 0 < |x - c| < \delta \implies |f(x) - L| < \varepsilon.
$$

We write $\lim_{x \to c} f(x) = L$, or $f(x) \to L$ as $x \to c$.
```

Two points about the definition:

- The condition $0 < |x - c|$ means the value $f(c)$, if it exists, is ignored. The limit describes $f$ *near* $c$, not *at* $c$.
- $c$ must be a cluster point, so that there are points $x$ to test. If $c$ were not a cluster point, every $L$ would satisfy the definition vacuously.

```{prf:theorem} Uniqueness
:label: thm-function-limit-unique
If $c$ is a cluster point of $A$, then $f : A \to \R$ has at most one limit at $c$.
```

The proof follows the proof for sequences ({prf:ref}`thm-limit-unique`), using a point $x \in A$ with $0 < |x - c| < \delta$, which exists because $c$ is a cluster point.

## 4.1.4 Worked examples

```{prf:example} Linear functions
:label: ex-limit-linear
$\lim_{x \to c} (mx + b) = mc + b$. If $m = 0$, any $\delta$ works. If $m \neq 0$: $|f(x) - (mc + b)| = |m|\,|x - c| < \varepsilon$ when $|x - c| < \frac{\varepsilon}{|m|}$, so take $\delta := \frac{\varepsilon}{|m|}$. For the Fahrenheit-to-Celsius conversion $C(F) = \frac59(F - 32)$, $\delta = \frac95 \varepsilon$: to know a Celsius value within $0.05$, it is enough to know the Fahrenheit value within $0.09$.
```

```{prf:example} $\lim_{x \to 3} x^2 = 9$
:label: ex-limit-x-squared
Write $|x^2 - 9| = |x + 3|\,|x - 3|$. The factor $|x + 3|$ is not constant, so first restrict $x$: if $|x - 3| < 1$, then $2 < x < 4$ and $|x + 3| < 7$. Then $|x^2 - 9| < 7|x - 3|$. Given $\varepsilon > 0$, take

$$
\delta(\varepsilon) := \min\left\{1, \frac{\varepsilon}{7}\right\}.
$$

If $0 < |x - 3| < \delta$, both restrictions hold and $|x^2 - 9| < 7 \cdot \frac{\varepsilon}{7} = \varepsilon$.
```

```{prf:example} $\lim_{x \to c} \frac1x = \frac1c$ for $c > 0$
:label: ex-limit-reciprocal
$\left|\frac1x - \frac1c\right| = \frac{|x - c|}{xc}$. If $|x - c| < \frac{c}{2}$, then $x > \frac{c}{2}$ and $\frac{1}{xc} < \frac{2}{c^2}$. So $\delta := \min\left\{\frac{c}{2}, \frac{c^2 \varepsilon}{2}\right\}$ works.
```

The pattern is the same as for sequences: simplify $|f(x) - L|$, restrict $x$ to a fixed neighbourhood of $c$ to bound the awkward factors, and choose $\delta$ as the minimum of the restriction and what $\varepsilon$ needs.

## 4.1.5 The sequential criterion

```{prf:theorem} Sequential Criterion
:label: thm-sequential-criterion
Let $f : A \to \R$ and let $c$ be a cluster point of $A$. Then $\lim_{x \to c} f(x) = L$ if and only if for **every** sequence $(x_n)$ in $A$ with $x_n \neq c$ and $x_n \to c$, the sequence $(f(x_n))$ converges to $L$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | ($\Rightarrow$) Let $\varepsilon > 0$ and take $\delta$ from {prf:ref}`def-function-limit`. | Hypothesis |
| 2 | Since $x_n \to c$, there is $K$ with $|x_n - c| < \delta$ for $n \ge K$; also $x_n \neq c$. | Definition of sequence limit with $\delta$ in place of $\varepsilon$ |
| 3 | For $n \ge K$: $0 < |x_n - c| < \delta$, so $|f(x_n) - L| < \varepsilon$. So $f(x_n) \to L$. | Step 1 |
| 4 | ($\Leftarrow$) Suppose $L$ is not the limit. Then there is $\varepsilon_0 > 0$ such that for every $\delta = \frac1n$ some $x_n \in A$ has $0 < |x_n - c| < \frac1n$ but $|f(x_n) - L| \ge \varepsilon_0$. | Negation of {prf:ref}`def-function-limit` |
| 5 | Then $x_n \to c$, $x_n \neq c$, and $f(x_n) \not\to L$, contradicting the hypothesis. | Step 4 |

$\blacksquare$

The criterion is most useful in the negative direction.

```{prf:theorem} Divergence criteria
:label: thm-function-divergence
Let $c$ be a cluster point of $A$ and $f : A \to \R$.

1. If there is a sequence $x_n \to c$ in $A$, $x_n \neq c$, such that $(f(x_n))$ does not converge to $L$, then $L$ is not the limit of $f$ at $c$.
2. If there is a sequence $x_n \to c$ in $A$, $x_n \neq c$, such that $(f(x_n))$ diverges, or two such sequences whose image sequences have different limits, then $\lim_{x \to c} f(x)$ does not exist.
```

```{prf:example} Functions with no limit at 0
:label: ex-no-limit
1. $\lim_{x \to 0} \frac1x$ does not exist: with $x_n = \frac1n$, the sequence $f(x_n) = n$ is unbounded.
2. The **signum** function $\operatorname{sgn}(x)$ ($1$ for $x > 0$, $-1$ for $x < 0$, $0$ at $0$) has no limit at $0$: $\operatorname{sgn}(\frac1n) \to 1$ and $\operatorname{sgn}(-\frac1n) \to -1$.
3. $\sin \frac1x$ has no limit at $0$: along $x_n = \frac{1}{\pi/2 + 2\pi n}$ the values are all $1$, and along $y_n = \frac{1}{n\pi}$ they are all $0$.
```

## 4.1.6 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Using $f(c)$.** The limit ignores the value at $c$. The function equal to $x$ for $x \neq 0$ and $5$ at $x = 0$ has limit $0$ at $0$.

**Testing a few sequences to prove a limit exists.** The sequential criterion needs *every* sequence. One or two sequences can only *disprove* a limit.

**Letting $\delta$ depend on $x$.** $\delta$ may depend on $\varepsilon$ and $c$, but not on the point $x$ being tested.

**Ignoring cluster points.** A limit at a point that is not a cluster point of the domain is meaningless. For data indexed by whole days or months, ask "limit along what?"

**Forgetting to restrict $x$ first.** In {prf:ref}`ex-limit-x-squared`, without the restriction $|x - 3| < 1$, the factor $|x + 3|$ is unbounded and no $\delta$ can be found.
```

## 4.1.7 Quick Check

1. Find the cluster points of $A = \{(-1)^n + \frac1n : n \in \N\}$.
2. Find $\delta(\varepsilon)$ for $\lim_{x \to 2} (5x - 1) = 9$.
3. Does $\lim_{x \to 0} |x|$ exist? Does $\lim_{x \to 0} \frac{|x|}{x}$?
4. Is $2$ a cluster point of $(0, 1) \cup \{2\}$?

````{admonition} Answers to Quick Checks
:class: dropdown
1. $1$ and $-1$.
2. $\delta = \frac{\varepsilon}{5}$.
3. Yes, it is $0$ (take $\delta = \varepsilon$). No: $\frac{|x|}{x} = \operatorname{sgn}(x)$ for $x \neq 0$.
4. No. $2$ is an isolated point of the set: no other point is within $\delta = \frac12$.
````

## 4.1.8 Now do it in Python

```python
import math
import pandas as pd

# 1. delta(eps) for f(x) = x^2 at c = 3: |x^2 - 9| = |x - 3||x + 3| <= 7|x - 3| when |x - 3| < 1
for eps in [1, 0.1, 0.001]:
    delta = min(1, eps / 7)
    # check on a fine grid inside (3 - delta, 3 + delta)
    worst = max(abs((3 + t * delta) ** 2 - 9) for t in [k / 10000 for k in range(-9999, 10000)])
    print(f"eps = {eps}: delta = {delta:.6f}, largest |x^2 - 9| found on the grid = {worst:.6f} < eps: {worst < eps}")

# 2. Fahrenheit -> Celsius is linear: |C(F) - C(c)| = (5/9)|F - c|, so delta = (9/5) eps
C = lambda F: (F - 32) * 5 / 9
print("C(100) =", round(C(100), 4), "| delta for eps = 0.05 C:", round(9 / 5 * 0.05, 4), "F")

# 3. The data live on a grid: days are integers, so the domain {1, ..., 3653} has no cluster points
d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
n = len(d)
print("domain = day numbers 1 ..", n, "| points of the domain within 0.5 of c = 100.3:",
      [k for k in range(1, n + 1) if 0 < abs(k - 100.3) < 0.5], "| within 0.5 of c = 100:",
      [k for k in range(1, n + 1) if 0 < abs(k - 100) < 0.5])

# 4. Stored values are rounded to 0.1 C: R(t) = round(t, 1) is a step function
vals = sorted(set(d.TMAX_C))
print("distinct stored TMAX values:", len(vals), "| smallest gaps between neighbours:",
      sorted(set(round(b - a, 1) for a, b in zip(vals, vals[1:])))[:4])
R = lambda t: math.floor(10 * t + 0.5) / 10           # round half up to 0.1
for h in [1e-2, 1e-4, 1e-8]:
    print(f"h = {h:g}: R(37.75 - h) = {R(37.75 - h)}, R(37.75 + h) = {R(37.75 + h)}")
for h in [1e-2, 1e-4, 1e-8]:
    print(f"h = {h:g}: R(37.8 - h) = {R(37.8 - h)}, R(37.8 + h) = {R(37.8 + h)}")
```

Output:

```text
eps = 1: delta = 0.142857, largest |x^2 - 9| found on the grid = 0.877461 < eps: True
eps = 0.1: delta = 0.014286, largest |x^2 - 9| found on the grid = 0.085910 < eps: True
eps = 0.001: delta = 0.000143, largest |x^2 - 9| found on the grid = 0.000857 < eps: True
C(100) = 37.7778 | delta for eps = 0.05 C: 0.09 F
domain = day numbers 1 .. 3653 | points of the domain within 0.5 of c = 100.3: [100] | within 0.5 of c = 100: []
distinct stored TMAX values: 73 | smallest gaps between neighbours: [0.5, 0.6, 1.1]
h = 0.01: R(37.75 - h) = 37.7, R(37.75 + h) = 37.8
h = 0.0001: R(37.75 - h) = 37.7, R(37.75 + h) = 37.8
h = 1e-08: R(37.75 - h) = 37.7, R(37.75 + h) = 37.8
h = 0.01: R(37.8 - h) = 37.8, R(37.8 + h) = 37.8
h = 0.0001: R(37.8 - h) = 37.8, R(37.8 + h) = 37.8
h = 1e-08: R(37.8 - h) = 37.8, R(37.8 + h) = 37.8
```

**Reading the output.**

- For $x^2$ at $c = 3$, the choice $\delta = \min\{1, \frac{\varepsilon}{7}\}$ from {prf:ref}`ex-limit-x-squared` keeps $|x^2 - 9|$ below $\varepsilon$ at every grid point tested, with room to spare. The bound $|x + 3| < 7$ is a little generous.
- The Fahrenheit-to-Celsius conversion needs $\delta = 0.09^\circ$F for $\varepsilon = 0.05^\circ$C ({prf:ref}`ex-limit-linear`).
- The day-number domain $\{1, \ldots, 3653\}$ has no cluster points: near $c = 100.3$ only the day $100$ is within $0.5$, and near $c = 100$ no *other* day is. Limits of "temperature as a function of day number" are not defined.
- The 3,653 stored maxima take only 73 distinct values, separated by gaps of $0.5$ or $0.6^\circ$C or more. This is the trace of whole-degree Fahrenheit readings converted to Celsius (Section 2.5).
- The rounding function $R(t)$ has different values just left and right of $37.75$ ($37.7$ and $37.8$) however small $h$ is, so $\lim_{t \to 37.75} R(t)$ does not exist. At $37.8$, in the middle of a step, $R$ is constant nearby and the limit is $37.8$.

```{admonition} Data Science Connection
:class: tip
**Discrete data, continuous models.** Data are recorded at discrete times. Statements such as "the rate of change at noon" or "the temperature as the clock approaches 3 pm" are about a continuous model, interpolation or fit, not about the data table. Be explicit about which one you mean.

**Rounding is a step function.** Every stored number passes through a rounding function, which has jumps. Thresholds that fall exactly on a rounding boundary (such as $100^\circ$F) can flip with tiny measurement changes. Sensitivity checks near such boundaries are good practice.

**Tolerance propagation.** The $\delta$ for a linear conversion is the tolerance you must meet on the input to get tolerance $\varepsilon$ on the output. For non-linear transformations, the needed $\delta$ depends on where you are, as for $x^2$.
```

```{admonition} Looking Ahead
:class: seealso
Section 4.2 proves the limit theorems for functions, mostly by combining the sequential criterion with the theorems of Section 3.2. Section 4.3 adds one-sided limits, which describe the jumps of step functions like $R(t)$.
```

## 4.1.9 Exercises

### Quick Check

1. Prove from the definition that $\lim_{x \to -1} (x^2 + 2x) = -1$.
2. Show that $\lim_{x \to 0} \cos\frac1x$ does not exist.

````{admonition} Answers
:class: dropdown
1. $|x^2 + 2x + 1| = |x + 1|^2 < \varepsilon$ when $|x + 1| < \sqrt\varepsilon$; take $\delta = \sqrt\varepsilon$. 2. Along $x_n = \frac{1}{2n\pi}$, $\cos\frac{1}{x_n} = 1$; along $y_n = \frac{1}{(2n+1)\pi}$, it is $-1$.
````

### Basic Practice

3. Find the cluster points of: (a) $(0, 1) \cup \{3\}$; (b) $\{\frac1n + \frac1m : n, m \in \N\}$; (c) $\Z$.
4. Prove from the definition: (a) $\lim_{x \to 2} \frac{1}{x} = \frac12$; (b) $\lim_{x \to 4} \sqrt x = 2$; (c) $\lim_{x \to 1} \frac{x^2 - 1}{x - 1} = 2$.
5. Let $f(x) = x^3$. Find $\delta(\varepsilon)$ for the limit at $c = 2$.
6. Show that if $\lim_{x \to c} f(x) = L$, then $\lim_{x \to c} |f(x)| = |L|$.

````{admonition} Solution to Exercise 4(b)
:class: dropdown
$|\sqrt x - 2| = \dfrac{|x - 4|}{\sqrt x + 2} \le \dfrac{|x - 4|}{2}$ for $x \ge 0$. Take $\delta := \min\{4, 2\varepsilon\}$ (the first term keeps $x \ge 0$).
````

### Intermediate Practice

7. Let $f(x) := x$ for $x \in \Q$ and $f(x) := 0$ for $x \notin \Q$. Show that $\lim_{x \to 0} f(x) = 0$ and that $\lim_{x \to c} f(x)$ does not exist for $c \neq 0$.
8. Prove {prf:ref}`thm-function-limit-unique` in full.
9. Show that $\lim_{x \to 0} x \sin\frac1x = 0$ from the definition.
10. Let $f : A \to \R$, $c$ a cluster point of $A$, and $B \subseteq A$ with $c$ a cluster point of $B$. Show that if $\lim_{x \to c} f(x) = L$, then the restriction of $f$ to $B$ has limit $L$ at $c$. Is the converse true?

### Valid or invalid argument?

11. *"Claim: $\lim_{x \to 0} \sin\frac1x = 0$. Proof: along $x_n = \frac{1}{n\pi}$, $\sin\frac{1}{x_n} = 0$ for every $n$, so by the sequential criterion the limit is $0$."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The sequential criterion requires the image sequences to converge to $L$ for *every* sequence $x_n \to 0$, not one. Along $x_n = \frac{1}{\pi/2 + 2\pi n}$ the values are $1$, so the limit does not exist.
````

### Counterexample hunt

12. Find a function $f$ and a point $c$ such that $\lim_{x \to c} f(x)$ exists but is not equal to $f(c)$, and another where $f(c)$ is not defined but the limit exists.

### Is it true?

13. Decide, and prove or disprove: (a) if $\lim_{x \to c} f(x)^2 = L^2$, then $\lim_{x \to c} f(x) = L$; (b) every point of a finite set is a cluster point of it; (c) if $c$ is a cluster point of $A \cup B$, it is a cluster point of $A$ or of $B$.

### Python Practice

14. Write `delta_for(f, c, L, eps)` that searches $\delta = 2^{-k}$ for the largest value such that $|f(x) - L| < \varepsilon$ at 10,001 grid points in $0 < |x - c| < \delta$. Compare its output with the formula $\min\{1, \frac{\varepsilon}{7}\}$ for $x^2$ at $3$. Why is the search only evidence?
15. Count how many stored TMAX values lie within $0.05^\circ$C of a whole-degree Fahrenheit value converted to Celsius. What does this suggest about how the data were measured?

### Challenge

16. Prove that $c$ is a cluster point of $A$ if and only if every $\delta$-neighbourhood of $c$ contains *infinitely many* points of $A$.
17. Let $f(x) := \frac1q$ if $x = \frac pq$ in lowest terms with $q \ge 1$, and $f(x) := 0$ if $x$ is irrational. Show that $\lim_{x \to c} f(x) = 0$ for every $c \in \R$.

## 4.1.10 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why it does not make sense to ask for the limit of "the stored temperature as the day number approaches 100.3," and what kind of function would make the question meaningful. Then explain the $\varepsilon$–$\delta$ definition as a promise: "tell me how close you need the output, and I will tell you how close the input must be."
```

## 4.1.11 Summary

A point $c$ is a cluster point of $A$ if points of $A$ other than $c$ come arbitrarily close to it; limits are only defined at cluster points of the domain. $\lim_{x \to c} f(x) = L$ means that for every $\varepsilon > 0$ there is $\delta > 0$ with $|f(x) - L| < \varepsilon$ whenever $x \in A$ and $0 < |x - c| < \delta$; the value $f(c)$ plays no role. Limits are unique. The sequential criterion says $f(x) \to L$ exactly when $f(x_n) \to L$ for every sequence $x_n \to c$ with $x_n \ne c$, and two sequences with different image limits prove that no limit exists. Discrete time indices have no cluster points, and rounding creates jumps.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §4.1, "Limits of Functions," pp. 103–111 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §5.1, "Limits and Continuity," pp. 108–114, which defines limits for functions on subsets of $\R^n$ (Definition 5.1.1) {cite}`davidson_donsig_2002`.
