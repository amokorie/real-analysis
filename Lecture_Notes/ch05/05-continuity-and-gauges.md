# 5.5 · Continuity and Gauges

<!--PHOTO-->
```{figure} figures/photo_0505.jpg
:alt: Drawing of rain falling into a rain gauge
:width: 30%
:align: center

Photo: Cleonard1973, CC BY-SA 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Uniform continuity uses one $\delta$ for the whole interval. Continuity at each point gives a $\delta(x)$ that varies from point to point. A **gauge** is simply such a positive function $\delta(x)$, and the main result of this section says that for any gauge on $[a, b]$ there is a partition of $[a, b]$ whose pieces are each "small enough" for their own tag. This gives a second route to the theorems of Sections 5.3 and 5.4, and it is the starting point of the generalized Riemann integral studied in later courses.

## 5.5.0 Objectives

**You will understand**

- tagged partitions, gauges, and what it means for a tagged partition to be $\delta$-fine;
- why every gauge on a closed bounded interval has a $\delta$-fine partition, and why that needs completeness;
- how $\delta$-fine partitions give new proofs of the Boundedness and Uniform Continuity Theorems.

**You will be able to**

- check whether a tagged partition is $\delta$-fine for a given gauge;
- construct $\delta$-fine partitions by bisection;
- use a gauge built from local continuity to prove a global property on $[a, b]$;
- build an adaptive, gauge-fine partition of a year of temperature data in Python and compare its size with a uniform grid.

## 5.5.1 Motivation: adaptive grids

To keep a piecewise-linear temperature curve within $1^\circ$C on each piece, a uniform grid must use the smallest $\delta$ needed anywhere, which for Atlanta in 2015 is about $0.075$ day {cite}`ghcnd_v3`. That means almost 4,900 pieces for one year. Most days are calm and could use pieces a full day long. A gauge records the $\delta$ each point needs, and a $\delta$-fine partition uses short pieces only where the curve changes fast. For 2015 such a partition needs about 1,040 pieces. The existence theorem in this section guarantees that such adaptive partitions always exist.

## 5.5.2 Tagged partitions and gauges

```{prf:definition} Tagged partition
:label: def-tagged-partition
A **partition** of $I = [a, b]$ is a finite collection of non-overlapping closed intervals $I_i = [x_{i-1}, x_i]$ with $a = x_0 < x_1 < \cdots < x_n = b$. A **tagged partition** also chooses a point $t_i \in I_i$, the **tag** of $I_i$, for each $i$.
```

```{prf:definition} Gauge; $\delta$-fine partition
:label: def-gauge
A **gauge** on $I$ is a strictly positive function $\delta : I \to (0, \infty)$. A tagged partition $\{(I_i, t_i)\}_{i=1}^n$ of $I$ is **$\delta$-fine** if

$$
I_i \subseteq [t_i - \delta(t_i),\ t_i + \delta(t_i)] \qquad \text{for each } i.
$$
```

If $\delta$ is a constant, a partition with all pieces shorter than $\delta$ is $\delta$-fine for any choice of tags. When $\delta(t)$ is small at some points, pieces tagged near those points must be short. A gauge can force a particular tag: for $\delta(x) = \frac{x}{2}$ ($x > 0$), any piece $[0, x_1]$ must be tagged at $0$, because a tag $t > 0$ would need $t - \frac{t}{2} \le 0$.

## 5.5.3 Existence of $\delta$-fine partitions

```{prf:theorem} Existence of $\delta$-fine partitions
:label: thm-fine-partition
If $\delta$ is a gauge on $[a, b]$, then there is a $\delta$-fine tagged partition of $[a, b]$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $[a, b]$ has no $\delta$-fine partition. Let $I_1 := [a, b]$. | Assumption for contradiction |
| 2 | Halve $I_n$. If both halves had $\delta$-fine partitions, their union would be a $\delta$-fine partition of $I_n$. So at least one half, $I_{n+1}$, has none. | Combining partitions |
| 3 | $I_1 \supseteq I_2 \supseteq \cdots$ are closed, with lengths $\frac{b - a}{2^{n-1}} \to 0$. They share a unique point $\xi$. | Nested Intervals Property |
| 4 | Choose $n$ with $\frac{b - a}{2^{n-1}} < \delta(\xi)$. Then $I_n \subseteq [\xi - \delta(\xi), \xi + \delta(\xi)]$, since $\xi \in I_n$. | $\delta(\xi) > 0$; Archimedean Property |
| 5 | So $\{(I_n, \xi)\}$ is a $\delta$-fine partition of $I_n$ (one piece, tagged at $\xi$). Contradiction. | Step 2 says $I_n$ has none |

$\blacksquare$

The proof is a bisection algorithm: keep halving any piece that is not yet fine for some tag. The Python code below runs exactly that algorithm, trying the two endpoints and the midpoint as tags.

## 5.5.4 New proofs with gauges

```{prf:theorem} Boundedness Theorem (gauge proof)
:label: thm-boundedness-gauge
A continuous function on $[a, b]$ is bounded.
```

*Proof.* For each $t \in [a, b]$, continuity at $t$ with $\varepsilon = 1$ gives $\delta(t) > 0$ such that $|f(x)| \le |f(t)| + 1$ for $x \in [a, b]$ with $|x - t| \le \delta(t)$. This $\delta$ is a gauge. Take a $\delta$-fine partition $\{(I_i, t_i)\}_{i=1}^n$. Every $x \in [a, b]$ lies in some $I_i \subseteq [t_i - \delta(t_i), t_i + \delta(t_i)]$, so $|f(x)| \le |f(t_i)| + 1 \le M := \max_i |f(t_i)| + 1$. Finitely many tags give a single bound. $\blacksquare$

```{prf:theorem} Uniform Continuity Theorem (gauge proof)
:label: thm-uniform-gauge
A continuous function on $[a, b]$ is uniformly continuous.
```

*Proof sketch.* Fix $\varepsilon > 0$. For each $t$, continuity gives $\delta(t)$ such that $|f(x) - f(t)| < \frac{\varepsilon}{2}$ when $|x - t| \le 2\delta(t)$. Take a $\delta$-fine partition with tags $t_1, \ldots, t_n$, and let $\delta_\varepsilon := \min_i \delta(t_i) > 0$. If $|x - u| < \delta_\varepsilon$, then $x \in I_i$ for some $i$, so $|x - t_i| \le \delta(t_i)$ and $|u - t_i| \le |u - x| + |x - t_i| < 2\delta(t_i)$. Hence $|f(x) - f(u)| \le |f(x) - f(t_i)| + |f(t_i) - f(u)| < \varepsilon$. $\blacksquare$

The pattern in both proofs: continuity gives information *near each point*; a $\delta$-fine partition picks finitely many points whose neighbourhoods cover $[a, b]$; finitely many pieces of information combine into one global statement. This "local to global" step is what compactness of $[a, b]$ provides.

## 5.5.5 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Forgetting the tags.** $\delta$-fineness is a property of a *tagged* partition. The same intervals can be $\delta$-fine with one choice of tags and not with another.

**Requiring the gauge to be continuous or bounded below.** A gauge only needs $\delta(t) > 0$ at each point. Its infimum may be $0$, as for $\delta(x) = \frac{x}{2}$ on $(0, 1]$.

**Using the theorem on open intervals.** On $(0, 1]$ with $\delta(x) = \frac{x}{2}$, there is no $\delta$-fine partition: the piece containing points near $0$ would need a tag at $0$, which is not in the interval.

**Confusing $\delta$-fine with "mesh less than $\delta$."** For a constant gauge they agree. For a variable gauge, the allowed length of each piece depends on its tag.
```

## 5.5.6 Quick Check

1. Is the tagged partition $\{([0, \frac12], \frac14), ([\frac12, 1], \frac34)\}$ $\delta$-fine for the constant gauge $\delta = \frac14$? For $\delta = \frac15$?
2. For $\delta(x) = \frac{x}{2}$ on $(0, 1]$ and $\delta(0) = \frac14$ on $[0, 1]$, which tag must the first piece have?
3. Why does the gauge proof of the Boundedness Theorem need only finitely many tags?
4. Give a gauge on $[0, 1]$ for which every $\delta$-fine partition has at least 100 pieces.

````{admonition} Answers to Quick Checks
:class: dropdown
1. Yes for $\frac14$: each piece is within $\frac14$ of its tag. No for $\frac15$.
2. The tag $0$ (any $t > 0$ has $t - \frac{t}{2} > 0$).
3. Because a partition has finitely many pieces, so the maximum of $|f(t_i)| + 1$ over the tags is a finite number.
4. The constant gauge $\delta = \frac{1}{200}$ (each piece has length at most $2\delta = \frac{1}{100}$; length exactly $\frac{1}{100}$ needs the tag at the midpoint).
````

## 5.5.7 Now do it in Python

```python
import math
import numpy as np
import pandas as pd

def fine_partition(a, b, delta, depth=60):
    """Bisect [a, b] until each piece [u, v] has a tag t in {u, (u+v)/2, v} with v - u < delta(t)...
    precisely: [u, v] is contained in (t - delta(t), t + delta(t))."""
    out, stack = [], [(a, b, 0)]
    while stack:
        u, v, k = stack.pop()
        tag = next((t for t in (u, (u + v) / 2, v) if t - delta(t) < u and v < t + delta(t)), None)
        if tag is not None:
            out.append((u, v, tag))
        elif k >= depth:
            raise RuntimeError("depth limit")
        else:
            m = (u + v) / 2
            stack += [(m, v, k + 1), (u, m, k + 1)]
    return sorted(out)

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
y = d.TMAX_C.to_numpy()[:365]
slopes = np.abs(np.diff(y))
eps = 1.0
def gauge(t):
    """delta(t) = eps / (largest slope within 1 day of t), capped at 1: the interpolated curve moves
    by less than eps on (t - delta, t + delta)."""
    i = int(min(max(math.floor(t) - 1, 0), len(slopes) - 1))
    near = slopes[max(i - 1, 0): i + 2].max()
    return min(1.0, eps / max(near, 1e-9))
P = fine_partition(1.0, 365.0, gauge)
lengths = np.array([v - u for u, v, _ in P])
print(f"gauge-fine partition of [1, 365]: {len(P)} subintervals, shortest {lengths.min():.4f}, longest {lengths.max():.4f} days")
dmin = min(gauge(t) for t in np.linspace(1, 365, 36401))
print(f"smallest gauge value on a fine grid: {dmin:.4f}; a uniform mesh with that width needs about {math.ceil(364 / dmin)} subintervals")

# Gauge delta(x) = x/2 on (0, 1], delta(0) = 1/4: tags near 0 must sit at 0
P2 = fine_partition(0.0, 1.0, lambda x: x / 2 if x > 0 else 0.25)
print("delta(x) = x/2 (delta(0) = 1/4):", [(round(u, 4), round(v, 4), round(t, 4)) for u, v, t in P2])
```

Output:

```text
gauge-fine partition of [1, 365]: 1042 subintervals, shortest 0.0889, longest 1.4219 days
smallest gauge value on a fine grid: 0.0746; a uniform mesh with that width needs about 4878 subintervals
delta(x) = x/2 (delta(0) = 1/4): [(0.0, 0.125, 0.0), (0.125, 0.25, 0.1875), (0.25, 0.5, 0.375), (0.5, 1.0, 0.75)]
```

**Reading the output.**

- The gauge $\delta(t)$ is $\frac{\varepsilon}{\text{local slope}}$ (capped at one day) for the 2015 piecewise-linear temperature curve with $\varepsilon = 1^\circ$C. On each piece of a $\delta$-fine partition, the curve stays within $1^\circ$C of its value at the tag.
- Bisection, as in the proof of {prf:ref}`thm-fine-partition`, produced a $\delta$-fine partition of $[1, 365]$ with 1,042 pieces, from $0.089$ to $1.42$ days long. (A piece can be longer than one day because it may extend up to $\delta(t)$ on *each* side of its tag.)
- The smallest gauge value is about $0.075$ day, so a uniform grid fine enough everywhere needs about 4,878 pieces, almost five times as many.
- For $\delta(x) = \frac{x}{2}$ with $\delta(0) = \frac14$, the algorithm returns the pieces $[0, \frac18]$, $[\frac18, \frac14]$, $[\frac14, \frac12]$, $[\frac12, 1]$, and the first is tagged at $0$, as Quick Check 2 predicts.

```{admonition} Data Science Connection
:class: tip
**Adaptive meshes.** Numerical integration, plotting and simulation often refine a grid only where a function changes quickly, using a local error estimate as a gauge. The existence theorem guarantees that such refinement by bisection terminates on a closed bounded interval.

**Local to global.** Many guarantees in data science combine local information into a global statement using a finite cover: bounding a model's error on a region by checking finitely many points and using local Lipschitz bounds, for example. $\delta$-fine partitions are the one-dimensional prototype.
```

```{admonition} Looking Ahead
:class: seealso
Gauges are the basis of the generalized (Henstock–Kurzweil) Riemann integral, which uses $\delta$-fine partitions in place of partitions with small mesh and integrates more functions than the ordinary Riemann integral. Section 5.6 returns to monotone functions and inverses.
```

## 5.5.8 Exercises

### Quick Check

1. Let $\delta(x) := \frac14$ on $[0, 1]$. Write down a $\delta$-fine tagged partition with two pieces.
2. Let $\delta(0) := \frac{1}{10}$ and $\delta(x) := \frac{1}{2}$ for $x \in (0, 1]$. Must every $\delta$-fine partition of $[0, 1]$ have a piece tagged at $0$?

````{admonition} Answers
:class: dropdown
1. $\{([0, \frac12], \frac14), ([\frac12, 1], \frac34)\}$. 2. No: the single piece $[0, 1]$ tagged at $\frac12$ is $\delta$-fine, since $[0, 1] = [\frac12 - \frac12, \frac12 + \frac12]$.
````

### Basic Practice

3. Let $\delta(x) := \frac{1}{4}$ for $x \in [0, \frac12)$ and $\delta(x) := \frac{1}{8}$ for $x \in [\frac12, 1]$. Find a $\delta$-fine partition of $[0, 1]$ with as few pieces as you can.
4. Show that if $\delta_1 \le \delta_2$ are gauges, every $\delta_1$-fine partition is $\delta_2$-fine.
5. Show that $\delta(x) := \min\{\delta_1(x), \delta_2(x)\}$ is a gauge, and that a $\delta$-fine partition is both $\delta_1$-fine and $\delta_2$-fine.
6. Give an example showing that {prf:ref}`thm-fine-partition` fails on $[0, \infty)$.

````{admonition} Solution to Exercise 6
:class: dropdown
A partition of $[0, \infty)$ in the sense of {prf:ref}`def-tagged-partition` would be a finite set of closed bounded intervals covering an unbounded set, which is impossible. So no partition of any kind exists, $\delta$-fine or not. (With a constant gauge, any finite set of pieces covers only a bounded set.)
````

### Intermediate Practice

7. Use a gauge to prove the Maximum–Minimum Theorem. *(Suppose $f$ does not attain $M = \sup f$; consider $g = \frac{1}{M - f}$.)*
8. Use a gauge to prove the Location of Roots Theorem. *(If $f$ has no root, continuity gives, near each $t$, a neighbourhood where $f$ has the sign of $f(t)$.)*
9. Let $f : [a, b] \to \R$ be **locally bounded**: each $t$ has a neighbourhood on which $f$ is bounded. Prove $f$ is bounded on $[a, b]$.
10. Prove that if each $t \in [a, b]$ has a neighbourhood on which $f$ is increasing, then $f$ is increasing on $[a, b]$.

### Valid or invalid argument?

11. *"Claim: every continuous function on $(0, 1]$ is bounded. Proof: continuity gives a gauge $\delta(t)$ as in {prf:ref}`thm-boundedness-gauge`, and a $\delta$-fine partition gives a bound."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The existence theorem needs a closed bounded interval $[a, b]$. On $(0, 1]$ there may be no $\delta$-fine partition, and indeed $\frac1x$ is continuous and unbounded on $(0, 1]$.
````

### Counterexample hunt

12. Find a gauge on $[0, 1]$ such that every $\delta$-fine partition must use the tag $\frac12$.

### Is it true?

13. Decide, and prove or disprove: (a) for a constant gauge $\delta$, every partition with all pieces of length less than $\delta$ is $\delta$-fine for any tags; (b) if a gauge $\delta$ satisfies $\delta(x) \ge c > 0$ for all $x$, then there is a $\delta$-fine partition with at most $\lceil \frac{b - a}{c} \rceil$ pieces; (c) the number of pieces in a $\delta$-fine partition is always at least $\frac{b - a}{2 \sup \delta}$.

### Python Practice

14. Rerun the gauge partition with $\varepsilon = 0.5$ and $\varepsilon = 2$. How do the number of pieces and the uniform-grid size scale with $\varepsilon$?
15. Change the algorithm to try only the midpoint as a tag. How many pieces does it produce for the 2015 gauge? Explain the difference.

### Challenge

16. Prove that a partition produced by the bisection algorithm (trying endpoints and midpoint as tags) has every piece of length at most $2 \delta(t)$ for its tag $t$, and that the algorithm stops after finitely many steps for any gauge on $[a, b]$.
17. Use gauges to prove the Bolzano–Weierstrass Theorem for sequences in $[a, b]$. *(If no point is a limit of a subsequence, each $t$ has a neighbourhood containing only finitely many terms.)*

## 5.5.9 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate what a gauge is, using the example of a grid that is fine where the temperature changes fast and coarse where it is calm. Then explain the "local to global" idea: how finitely many tags turn a bound that holds near each point into one bound for the whole interval.
```

## 5.5.10 Summary

A gauge on $[a, b]$ is a positive function $\delta(t)$, and a tagged partition is $\delta$-fine if each piece lies within $\delta(t_i)$ of its tag $t_i$. Every gauge on a closed bounded interval has a $\delta$-fine partition; the proof is bisection plus the Nested Intervals Property. Taking a gauge from local continuity and a $\delta$-fine partition turns local facts into global ones, giving short proofs of the Boundedness and Uniform Continuity Theorems. The theorem fails on open or unbounded intervals. In practice, gauge-fine partitions are adaptive grids, much smaller than uniform grids when a function changes quickly only in a few places.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §5.5, "Continuity and Gauges," pp. 149–153 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, has no section on gauges; the closest is §4.4, "Compact Sets and the Heine–Borel Theorem," pp. 101–107, where finite covers play the same "local to global" role {cite}`davidson_donsig_2002`.
