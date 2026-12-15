# 2.5 · Intervals

<!--PHOTO-->
```{figure} figures/photo_0205.jpg
:alt: Drawing of Celsius and Fahrenheit thermometer scales marked in degree intervals
:width: 30%
:align: center

Photo: Pearson Scott Foresman, public domain, via Wikimedia Commons.
```
<!--/PHOTO-->



Intervals are the simplest sets of real numbers. In data work they show up as bins, confidence intervals and measurement tolerances. This section names the kinds of intervals, proves a characterization of intervals, and proves the **Nested Intervals Property**: a shrinking chain of closed bounded intervals always has a common point. Two consequences follow. Every real number has a decimal expansion, and $\R$ is **uncountable**.

## 2.5.0 Objectives

**You will understand**

- the nine kinds of intervals, and which are open, closed, bounded or unbounded;
- why the Nested Intervals Property depends on completeness and fails in $\Q$;
- how binary and decimal expansions are nested intervals in disguise;
- why $\R$ cannot be listed as a sequence, unlike $\Q$.

**You will be able to**

- prove that a set $S$ with the "no gaps" property is an interval;
- use the Nested Intervals Property to show that a point exists, and use the lengths to show it is unique;
- explain Cantor's argument that $[0, 1]$ is uncountable;
- run bisection in Python, report the nested intervals it produces, and interpret a rounded reading as an interval.

## 2.5.1 Motivation: a reading is an interval

The NOAA daily record stores Atlanta's maximum temperature in tenths of a degree Celsius {cite}`ghcnd_v3`. A stored value of $37.8$ does not mean the temperature was exactly $37.8$. It means the true value lies in an interval of width $0.1$, roughly $[37.75, 37.85)$. Every measurement is an interval, and successive refinements (more digits) give a chain of nested intervals. Analysis asks the converse question: if we keep refining, is there always a real number in all the intervals? Completeness says yes.

## 2.5.2 Types of intervals

```{prf:definition} Intervals
:label: def-intervals
For $a, b \in \R$ with $a < b$:

- the **open interval** $(a, b) := \{x : a < x < b\}$;
- the **closed interval** $[a, b] := \{x : a \le x \le b\}$;
- the **half-open intervals** $[a, b) := \{x : a \le x < b\}$ and $(a, b] := \{x : a < x \le b\}$.

These four are **bounded intervals**, and each has **length** $b - a$. The **unbounded intervals** are $(a, \infty)$, $[a, \infty)$, $(-\infty, b)$, $(-\infty, b]$ and $(-\infty, \infty) := \R$.
```

The symbols $\infty$ and $-\infty$ are notation only. They are not real numbers. If $a = b$, then $(a, a) = \emptyset$ and $[a, a] = \{a\}$; these are called degenerate intervals.

```{prf:theorem} Characterization of intervals
:label: thm-interval-char
Let $S \subseteq \R$ contain at least two points. Suppose that whenever $x, y \in S$ and $x < y$, we have $[x, y] \subseteq S$. Then $S$ is an interval.
```

*Proof sketch (for $S$ bounded).* Let $a := \inf S$ and $b := \sup S$. Clearly $S \subseteq [a, b]$. Take $z$ with $a < z < b$. Since $z > \inf S$, some $x \in S$ has $x < z$. Since $z < \sup S$, some $y \in S$ has $z < y$. By hypothesis $z \in [x, y] \subseteq S$. So $(a, b) \subseteq S \subseteq [a, b]$, and $S$ is one of the four bounded intervals with endpoints $a, b$, depending on whether $a$ and $b$ belong to $S$. The unbounded cases are Exercise 9. $\blacksquare$

## 2.5.3 Nested intervals

```{prf:definition} Nested sequence of intervals
:label: def-nested
A sequence of intervals $I_n$, $n \in \N$, is **nested** if $I_1 \supseteq I_2 \supseteq I_3 \supseteq \cdots$.
```

```{prf:theorem} Nested Intervals Property
:label: thm-nested-intervals
If $I_n = [a_n, b_n]$, $n \in \N$, is a nested sequence of closed bounded intervals, then there is $\xi \in \R$ with $\xi \in I_n$ for every $n$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | $a_1 \le a_2 \le \cdots$ and $\cdots \le b_2 \le b_1$. | $I_{n+1} \subseteq I_n$ |
| 2 | $a_n \le b_k$ for all $n, k \in \N$. | If $n \le k$: $a_n \le a_k \le b_k$. If $n > k$: $a_n \le b_n \le b_k$ (Step 1) |
| 3 | $A := \{a_n : n \in \N\}$ is nonempty and bounded above by $b_1$. | Step 2 with $k = 1$ |
| 4 | $\xi := \sup A$ exists, and $a_n \le \xi$ for all $n$. | Completeness Property |
| 5 | $\xi \le b_k$ for each $k$. | Each $b_k$ is an upper bound of $A$ (Step 2), and $\xi$ is the *least* upper bound |
| 6 | $a_n \le \xi \le b_n$, so $\xi \in I_n$ for every $n$. | Steps 4 and 5 with $k = n$ |

$\blacksquare$

```{prf:theorem} Uniqueness when the lengths shrink
:label: thm-nested-unique
If, in addition, $\inf\{b_n - a_n : n \in \N\} = 0$, then the common point $\xi$ is unique.
```

*Proof.* Suppose $\xi \le \eta$ both lie in every $I_n$. Then $0 \le \eta - \xi \le b_n - a_n$ for all $n$, so $\eta - \xi$ is a lower bound of the lengths. Hence $\eta - \xi \le 0$, and $\eta = \xi$. $\blacksquare$

All three hypotheses matter:

- **Closed.** $I_n = (0, \frac1n)$ is nested with no common point: any $x > 0$ fails $x < \frac1n$ once $n > \frac1x$ (Archimedean Property).
- **Bounded.** $I_n = [n, \infty)$ is nested, closed, and has no common point.
- **In $\R$.** In $\Q$, the decimal truncations of $\sqrt 2$ give nested rational intervals $[1.4, 1.5] \supseteq [1.41, 1.42] \supseteq \cdots$ whose only common real point is the irrational $\sqrt 2$. In $\Q$ they have no common point.

## 2.5.4 Binary and decimal representations

Every bisection step produces a binary digit. Given $x \in [0, 1]$, halve the interval and record $0$ if $x$ is in the left half and $1$ if in the right half (if $x$ is the midpoint, either choice works). Repeat. The digits $a_1 a_2 a_3 \ldots$ describe nested intervals of length $2^{-n}$ that all contain $x$, and by {prf:ref}`thm-nested-unique` they determine $x$ uniquely. Using ten pieces instead of two gives the decimal expansion $x = 0.d_1 d_2 d_3 \ldots$, where

$$
\frac{d_1}{10} + \cdots + \frac{d_n}{10^n} \le x \le \frac{d_1}{10} + \cdots + \frac{d_n}{10^n} + \frac{1}{10^n}.
$$

Some numbers have two expansions, such as $0.5000\ldots = 0.4999\ldots$, because they are endpoints of subintervals. A real number is rational exactly when its decimal expansion is eventually periodic. For example, $\frac17 = 0.\overline{142857}$.

## 2.5.5 $\R$ is uncountable

```{prf:theorem} The unit interval is uncountable
:label: thm-uncountable
The interval $I := [0, 1]$ is not countable. Consequently $\R$ is uncountable.
```

*Proof (nested intervals).* Suppose $I$ is countable. It is infinite, so its elements can be listed as $x_1, x_2, x_3, \ldots$. We build nested closed intervals that avoid the listed points one at a time.

| Step | Statement | Reason |
|---|---|---|
| 1 | Divide $I$ into thirds. Choose a closed third $I_1$ with $x_1 \notin I_1$. | $x_1$ lies in at most two of the three closed thirds |
| 2 | Given $I_n$, divide it into closed thirds and choose $I_{n+1} \subseteq I_n$ with $x_{n+1} \notin I_{n+1}$. | Same reason |
| 3 | $I_1 \supseteq I_2 \supseteq \cdots$ are closed and bounded, so some $\xi$ lies in every $I_n$. | {prf:ref}`thm-nested-intervals` |
| 4 | $\xi \in I$, so $\xi = x_m$ for some $m$. | The list contains every element of $I$ |
| 5 | But $x_m \notin I_m$, while $\xi \in I_m$. Contradiction. | Steps 2 and 3 |

So $[0, 1]$ is uncountable. If $\R$ were countable, its subset $[0, 1]$ would be countable too (Section 1.3), so $\R$ is uncountable. $\blacksquare$

Cantor's original *diagonal argument* uses decimal expansions instead: given any list of numbers in $(0, 1)$, build a number whose $n$-th digit differs from the $n$-th digit of the $n$-th number (avoiding the digits $0$ and $9$ to sidestep double expansions). That number is not on the list.

Together with Section 1.3, this gives a striking picture: $\Q$ is countable and dense, yet "almost all" real numbers are irrational.

## 2.5.6 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Dropping "closed" or "bounded."** Nested open intervals, or nested unbounded intervals, can have empty intersection. Check the hypotheses before using {prf:ref}`thm-nested-intervals`.

**Confusing existence with uniqueness.** The Nested Intervals Property gives *at least one* common point. You need the lengths to shrink to $0$ to get exactly one. For example, $I_n = [-1 - \frac1n, 1 + \frac1n]$ has common part $[-1, 1]$.

**Treating $\infty$ as a number.** Writing $[a, \infty]$ or "$b = \infty$" in a calculation is not meaningful in $\R$.

**"Countable means finite."** $\N$, $\Z$ and $\Q$ are countable and infinite. Uncountable is a stronger kind of infinite.

**Reading a rounded value as exact.** A stored value of $37.8$ represents an interval. Two readings that agree to the stored precision may come from different true values.
```

## 2.5.7 Quick Check

1. Is $\bigcap_{n=1}^\infty \left[0, \frac1n\right]$ empty? Is $\bigcap_{n=1}^\infty \left(0, \frac1n\right]$?
2. Write the first three binary digits of $x = 0.7$, and the interval of length $\frac18$ they describe.
3. Is $\{x \in \R : x^2 \le 3\}$ an interval? Is $\{x \in \Q : 0 < x < 1\}$?
4. Name an uncountable subset of $[0, 1]$ other than $[0, 1]$ itself.

````{admonition} Answers to Quick Checks
:class: dropdown
1. The first is $\{0\}$. The second is empty: for $x > 0$, choose $n > \frac1x$.
2. $0.7 \in [\frac12, 1]$ gives $1$; $0.7 \in [\frac12, \frac34]$ gives $0$; $0.7 \in [\frac58, \frac34]$ gives $1$. So $0.101\ldots$ and the interval is $[0.625, 0.75]$.
3. Yes, $[-\sqrt3, \sqrt3]$. No: it contains $\frac13$ and $\frac23$ but not the irrational $\frac{\sqrt 2}{2}$ between them.
4. For example $[0, \frac12]$, or the irrationals in $[0, 1]$ (uncountable because $\Q \cap [0, 1]$ is countable).
````

## 2.5.8 Now do it in Python

```python
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
T = d["TMAX_C"].to_numpy()

# 1. Nested intervals by bisection: find c with "share of days with TMAX >= c" crossing 10%
share = lambda c: (T >= c).mean()
a, b = float(T.min()), float(T.max()) + 1          # share(a) = 1 >= 0.1 > share(b) = 0
print("I_0 = [", a, ",", b, "]")
for n in range(1, 21):
    m = (a + b) / 2
    if share(m) >= 0.10:
        a = m
    else:
        b = m
    if n in (1, 2, 3, 10, 20):
        print(f"I_{n} = [{a:.6f}, {b:.6f}], length {b - a:.2e}, share(a) = {share(a):.4f}, share(b) = {share(b):.4f}")
vals = sorted(set(float(v) for v in T))
print("largest recorded TMAX value <= a:", max(v for v in vals if v <= a), "| smallest > a:", min(v for v in vals if v > a))
near = [v for v in vals if 32 <= v <= 35]
print("recorded values in [32, 35]:", near, "-> in F:", [round(9 / 5 * v + 32, 2) for v in near])

# 2. A reading of 37.8 C (rounded to 0.1) stands for the interval [37.75, 37.85)
lo, hi = 37.75, 37.85
print("reading 37.8 C <-> interval [", lo, ",", hi, ") of length", round(hi - lo, 10))
print("in Fahrenheit: [", round(9 / 5 * lo + 32, 3), ",", round(9 / 5 * hi + 32, 3), ")")

# 3. Decimal digits as nested intervals: 1/7 = 0.142857...
x = 1 / 7
for n in range(1, 7):
    k = int(x * 10**n)
    print(f"n = {n}: 1/7 in [{k}/10^{n}, {k + 1}/10^{n}] = [{k / 10**n:.{n}f}, {(k + 1) / 10**n:.{n}f}]")
```

Output:

```text
I_0 = [ -2.7 , 38.8 ]
I_1 = [18.050000, 38.800000], length 2.08e+01, share(a) = 0.7468, share(b) = 0.0000
I_2 = [28.425000, 38.800000], length 1.04e+01, share(a) = 0.3403, share(b) = 0.0000
I_3 = [28.425000, 33.612500], length 5.19e+00, share(a) = 0.3403, share(b) = 0.0753
I_10 = [33.288281, 33.328809], length 4.05e-02, share(a) = 0.1029, share(b) = 0.0753
I_20 = [33.299996, 33.300036], length 3.96e-05, share(a) = 0.1029, share(b) = 0.0753
largest recorded TMAX value <= a: 32.8 | smallest > a: 33.3
recorded values in [32, 35]: [32.2, 32.8, 33.3, 33.9, 34.4, 35.0] -> in F: [89.96, 91.04, 91.94, 93.02, 93.92, 95.0]
reading 37.8 C <-> interval [ 37.75 , 37.85 ) of length 0.1
in Fahrenheit: [ 99.95 , 100.13 )
n = 1: 1/7 in [1/10^1, 2/10^1] = [0.1, 0.2]
n = 2: 1/7 in [14/10^2, 15/10^2] = [0.14, 0.15]
n = 3: 1/7 in [142/10^3, 143/10^3] = [0.142, 0.143]
n = 4: 1/7 in [1428/10^4, 1429/10^4] = [0.1428, 0.1429]
n = 5: 1/7 in [14285/10^5, 14286/10^5] = [0.14285, 0.14286]
n = 6: 1/7 in [142857/10^6, 142858/10^6] = [0.142857, 0.142858]
```

**Reading the output.**

- Bisection looks for the temperature $c$ above which $10\%$ of days fall. Each step keeps the half where "share $\ge 10\%$" changes to "share $< 10\%$." The nested intervals $I_1 \supseteq I_2 \supseteq \cdots$ have lengths $20.75, 10.4, 5.2, \ldots$, and after 20 steps the width is about $4 \times 10^{-5}$. All of them contain $33.3$.
- The share jumps from $0.1029$ to $0.0753$ at $33.3$, so no threshold gives *exactly* $10\%$. The data take only finitely many values ($32.2, 32.8, 33.3, \ldots$), which correspond to whole degrees Fahrenheit ($90, 91, 92, \ldots$ after rounding). The nested intervals still close in on a single real number, as {prf:ref}`thm-nested-unique` promises, but that number is where the share *jumps*, not where it equals $10\%$.
- The stored reading $37.8^\circ$C stands for the interval $[37.75, 37.85)$, which is $[99.95, 100.13)^\circ$F. Whether that day "reached $100^\circ$F" cannot be decided from the stored value alone.
- The decimal digits of $\frac17$ appear as nested intervals of length $10^{-n}$, exactly as in Section 2.5.4.

```{admonition} Data Science Connection
:class: tip
**Bisection is everywhere.** Finding a quantile, a decision threshold, a root of an equation or a bug in a commit history (`git bisect`) all use the same nested-intervals idea: keep the half that still contains the answer. The number of steps to reach width $\varepsilon$ from width $L$ is about $\log_2(L/\varepsilon)$, which is 20 to 30 steps for most practical problems.

**Measurement intervals.** Rounding and unit conversion turn a value into an interval. Reporting uncertainty as an interval, and asking which conclusions survive for every value in it, is a basic part of honest data analysis. Here, a "100°F day" claim depends on information the stored reading does not contain.

**Bins.** Histograms divide a range into half-open intervals $[a_k, a_{k+1})$ so that every value falls in exactly one bin. Using closed bins would count boundary values twice.
```

```{admonition} Looking Ahead
:class: seealso
Chapter 3 studies sequences. The Nested Intervals Property reappears in the proof of the Bolzano–Weierstrass Theorem (Section 3.4), and bisection returns in the proofs of the Intermediate Value Theorem and the Location of Roots Theorem (Section 5.3).
```

## 2.5.9 Exercises

### Quick Check

1. Find $\bigcap_{n=1}^\infty \left(-\frac1n, 1 + \frac1n\right)$.
2. Write $\frac{3}{8}$ in binary and in decimal. Does either expansion end?

````{admonition} Answers
:class: dropdown
1. $[0, 1]$: points of $[0, 1]$ lie in every interval, and any $x < 0$ or $x > 1$ is excluded once $n$ is large. 2. $\frac38 = 0.011_2 = 0.375_{10}$. Both end (and each also has a second, repeating-digit expansion).
````

### Basic Practice

3. Prove that if $I_n = [a_n, b_n]$ is nested and $\eta := \inf\{b_n\}$, then $\eta \in I_n$ for every $n$. Then show $\bigcap I_n = [\xi, \eta]$, where $\xi := \sup\{a_n\}$.
4. Give an example of nested closed intervals whose intersection is a closed interval of positive length.
5. Show that $\bigcap_{n=1}^\infty \left(1 - \frac1n, 1 + \frac1n\right) = \{1\}$.
6. List the first four decimal intervals containing $\frac{2}{3}$, and the first four binary intervals containing $\frac13$.

````{admonition} Solution to Exercise 5
:class: dropdown
$1$ is in every interval because $1 - \frac1n < 1 < 1 + \frac1n$. If $x \ne 1$, then $|x - 1| > 0$, so by the Archimedean Property there is $n$ with $\frac1n < |x - 1|$. Then $x \notin (1 - \frac1n, 1 + \frac1n)$. So the intersection is $\{1\}$.
````

### Intermediate Practice

7. Use the Nested Intervals Property, with bisection, to give a second proof that there is $x > 0$ with $x^2 = 2$.
8. Prove that a number with eventually periodic decimal expansion is rational. *(Hint: for $0.\overline{142857}$, compare $10^6 x$ and $x$.)*
9. Complete the proof of {prf:ref}`thm-interval-char` for $S$ unbounded above or below.
10. Prove that the set of irrational numbers in $[0, 1]$ is uncountable.

### Valid or invalid argument?

11. *"Claim: $\bigcap_{n=1}^\infty (0, \frac1n) \neq \emptyset$. Proof: each interval $(0, \frac1n)$ is nonempty, and they are nested, so by the Nested Intervals Property they have a common point."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The Nested Intervals Property requires *closed* bounded intervals. The intervals here are open, and the intersection is in fact empty (Quick Check 1).
````

### Counterexample hunt

12. Find a nested sequence of nonempty sets $S_1 \supseteq S_2 \supseteq \cdots$ of real numbers, each bounded, with empty intersection. Which hypothesis of {prf:ref}`thm-nested-intervals` fails?

### Is it true?

13. Decide, and prove or disprove: (a) the union of two intervals is an interval; (b) the intersection of two intervals is an interval or empty (allowing degenerate intervals); (c) every uncountable subset of $\R$ contains an interval.

### Python Practice

14. Modify `s2_5_intervals.py` to find, by bisection, the temperature that is exceeded on $25\%$ of days, and compare it with `numpy.quantile(T, 0.75)`. Explain any difference in terms of the jumps in the share.
15. Write `binary_digits(x, n)` that returns the first $n$ binary digits of $x \in [0, 1)$ using exact `Fraction` arithmetic, and the final interval. Test it on $x = \frac{1}{10}$ and explain why `0.1` is not exactly representable as a float.

### Challenge

16. Let $C$ be the set of $x \in [0, 1]$ that have a base-3 expansion using only the digits $0$ and $2$ (the Cantor set). Show that $C$ contains no interval of positive length but is uncountable.
17. Show that the Nested Intervals Property, together with the Archimedean Property, implies the Completeness Property. *(So in an Archimedean ordered field the two are equivalent.)*

## 2.5.10 Say it out loud

```{admonition} Say it out loud
:class: note
A classmate says: "The weather station recorded 37.8°C, which is 100.04°F, so it hit 100°F that day." Explain why that conclusion does not follow, using the word "interval." Then explain, without formulas, why a list of real numbers can never include every number in $[0, 1]$.
```

## 2.5.11 Summary

Intervals are open, closed, half-open, or unbounded, and a set is an interval exactly when it contains every point between any two of its points. The Nested Intervals Property says a nested sequence of closed bounded intervals has a common point; it relies on completeness and fails in $\Q$, for open intervals, and for unbounded intervals. If the lengths shrink to zero, the common point is unique, which is why bisection and decimal or binary expansions determine a single real number. Building nested intervals that avoid each listed point proves that $[0, 1]$, and hence $\R$, is uncountable. In data, every stored reading is an interval, and bisection is a general method for thresholds, quantiles and roots.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §2.5, "Intervals," pp. 46–53 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.5, "Upper and Lower Bounds," pp. 46–51, including the Nested Intervals Lemma on p. 51, and §2.8, "Cardinality," pp. 60–65 {cite}`davidson_donsig_2002`.
