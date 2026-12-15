# 3.3 · Monotone Sequences

<!--PHOTO-->
```{figure} figures/photo_0303.jpg
:alt: Airliners at the gates of Hartsfield-Jackson Atlanta International Airport at sunset
:width: 53%
:align: center

Photo: Harrison Keely, CC BY 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





The limit theorems of Section 3.2 need limits that already exist. This section gives the first test that proves a limit exists *without knowing its value*: a sequence that only moves in one direction and cannot pass a fixed bound must converge. The proof is a direct use of the Completeness Property. It handles recursively defined sequences, such as square-root algorithms, and it produces the number $e$.

## 3.3.0 Objectives

**You will understand**

- what increasing, decreasing and monotone sequences are;
- why the Monotone Convergence Theorem depends on completeness, and why its limit is a supremum or infimum;
- how to analyse a recursively defined sequence: show it is monotone and bounded, then find the limit from the recursion.

**You will be able to**

- prove monotonicity by induction or by comparing $x_{n+1}$ with $x_n$;
- apply the Monotone Convergence Theorem and identify the limit as $\sup$ or $\inf$ of the terms;
- prove that the square-root iteration $x_{n+1} = \frac12\left(x_n + \frac{a}{x_n}\right)$ converges to $\sqrt a$;
- explain why $(1 + \frac1n)^n$ converges, and estimate $e$;
- compute running records in Python and explain why a running record always converges or diverges to $+\infty$.

## 3.3.1 Motivation: records only go up

The highest temperature ever recorded at Atlanta's airport, counted from 1930, can only stay the same or rise as each year is added. Such a "running record" is a **monotone** sequence. It is also **bounded**: no air temperature at that airport will reach, say, $60^\circ$C. A monotone bounded sequence cannot oscillate and cannot run off to infinity, so it must settle down. The Monotone Convergence Theorem turns that intuition into a proof, and says *where* it settles: at the supremum of its values.

## 3.3.2 Monotone sequences

```{prf:definition} Monotone sequence
:label: def-monotone
A sequence $(x_n)$ is **increasing** if $x_n \le x_{n+1}$ for all $n$, and **decreasing** if $x_n \ge x_{n+1}$ for all $n$. It is **monotone** if it is increasing or decreasing.
```

"Increasing" here allows equal terms; some books say "non-decreasing." Constant sequences are both increasing and decreasing.

```{prf:theorem} Monotone Convergence Theorem
:label: thm-mct
A monotone sequence converges if and only if it is bounded. Moreover:

1. if $(x_n)$ is increasing and bounded, then $\lim x_n = \sup\{x_n : n \in \N\}$;
2. if $(y_n)$ is decreasing and bounded, then $\lim y_n = \inf\{y_n : n \in \N\}$.
```

*Proof of 1.* A convergent sequence is bounded ({prf:ref}`thm-conv-bounded`). For the converse:

| Step | Statement | Reason |
|---|---|---|
| 1 | The set $\{x_n : n \in \N\}$ is nonempty and bounded above, so $x^* := \sup\{x_n\}$ exists. | Completeness Property |
| 2 | Let $\varepsilon > 0$. Then $x^* - \varepsilon$ is not an upper bound, so $x^* - \varepsilon < x_K$ for some $K$. | $x^*$ is the *least* upper bound |
| 3 | For $n \ge K$: $x^* - \varepsilon < x_K \le x_n \le x^*$. | $(x_n)$ is increasing; $x^*$ is an upper bound |
| 4 | $|x_n - x^*| < \varepsilon$ for all $n \ge K$, so $x_n \to x^*$. | Step 3, definition of limit |

Part 2 follows by applying part 1 to $(-y_n)$. $\blacksquare$

The theorem is not true in $\Q$: the increasing, bounded sequence of decimal truncations $1, 1.4, 1.41, 1.414, \ldots$ of $\sqrt 2$ has no rational limit.

## 3.3.3 Recursively defined sequences

The method for a sequence given by $x_{n+1} = f(x_n)$:

```{admonition} Method for recursive sequences
:class: important
1. Compute a few terms and guess whether the sequence increases or decreases, and a bound.
2. Prove the bound by induction.
3. Prove monotonicity, by induction or by showing $x_{n+1} - x_n$ has a fixed sign.
4. Conclude convergence from {prf:ref}`thm-mct`.
5. Only now, let $n \to \infty$ in $x_{n+1} = f(x_n)$ to find the limit. Step 5 is invalid without steps 1–4.
```

```{prf:example} A recursion with limit 2
:label: ex-recursive-2
Let $y_1 := 1$ and $y_{n+1} := \frac14(2 y_n + 3)$. Then $y_2 = \frac54$, $y_3 = \frac{11}{8}$. 

*Bound:* $y_1 = 1 < \frac32$, and if $y_k < \frac32$ then $y_{k+1} < \frac14(3 + 3) = \frac32$. So $y_n < \frac32$ for all $n$.

*Increasing:* $y_{n+1} - y_n = \frac{3 - 2y_n}{4} > 0$, because $y_n < \frac32$.

*Limit:* By {prf:ref}`thm-mct`, $y_n \to y$ for some $y \le \frac32$. Letting $n \to \infty$ in the recursion (the tail $(y_{n+1})$ has the same limit) gives $y = \frac14(2y + 3)$, so $y = \frac32$.
```

How was the bound $\frac32$ found? A weaker bound such as $y_n < 2$ is also true, but it does not show that $y_{n+1} - y_n > 0$. Solving $y = \frac14(2y + 3)$ first, as a guess, suggests the right bound: the candidate limit itself.

```{prf:theorem} Square roots by iteration
:label: thm-sqrt-iteration
Let $a > 0$, $s_1 > 0$, and $s_{n+1} := \frac12\left(s_n + \frac{a}{s_n}\right)$. Then $s_n \to \sqrt a$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | $s_n > 0$ for all $n$. | Induction: the average of two positive numbers is positive |
| 2 | $s_{n+1}^2 - a = \frac14\left(s_n - \frac{a}{s_n}\right)^2 \ge 0$ for all $n \ge 1$, so $s_n^2 \ge a$ for $n \ge 2$. | Expand $\frac14\left(s_n + \frac{a}{s_n}\right)^2 - a$ |
| 3 | For $n \ge 2$: $s_n - s_{n+1} = \frac{s_n^2 - a}{2 s_n} \ge 0$. | Step 2 |
| 4 | $(s_n)_{n \ge 2}$ is decreasing and bounded below by $0$, so it converges to some $s \ge 0$. | {prf:ref}`thm-mct` |
| 5 | $s^2 \ge a > 0$, so $s > 0$. | Step 2 and {prf:ref}`thm-limit-order` |
| 6 | Letting $n \to \infty$: $s = \frac12\left(s + \frac{a}{s}\right)$, so $s^2 = a$ and $s = \sqrt a$. | {prf:ref}`thm-limit-algebra` (quotient, since $s \ne 0$) |

$\blacksquare$

This is the Babylonian method, a special case of Newton's method. The number of correct digits roughly doubles each step.

## 3.3.4 The number $e$

```{prf:theorem} The sequence $(1 + \frac1n)^n$
:label: thm-e
The sequence $e_n := \left(1 + \frac1n\right)^n$ is increasing and bounded above by $3$. Its limit is the number $e$.
```

*Proof sketch.* By the Binomial Theorem,

$$
e_n = 1 + 1 + \frac{1}{2!}\left(1 - \frac1n\right) + \frac{1}{3!}\left(1 - \frac1n\right)\left(1 - \frac2n\right) + \cdots + \frac{1}{n!}\left(1 - \frac1n\right)\cdots\left(1 - \frac{n-1}{n}\right).
$$

Going from $n$ to $n + 1$, each factor $\left(1 - \frac{k}{n}\right)$ increases, and one more positive term is added, so $e_n < e_{n+1}$. Every factor is at most $1$, and $k! \ge 2^{k-1}$, so $e_n < 1 + 1 + \frac12 + \frac14 + \cdots + \frac{1}{2^{n-1}} < 3$. {prf:ref}`thm-mct` gives the limit. $\blacksquare$

## 3.3.5 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Solving for the limit before proving it exists.** The recursion $x_{n+1} = 2x_n$ with $x_1 = 1$ "gives" $L = 2L$, so $L = 0$. But $x_n = 2^{n-1}$ diverges.

**Bounded is not enough.** $((-1)^n)$ is bounded and diverges. The theorem needs monotone *and* bounded.

**Monotone is not enough.** $(n)$ is increasing and diverges.

**Checking monotonicity on a few terms.** "The first five terms increase" is not a proof. Use induction or the sign of $x_{n+1} - x_n$.

**Forgetting where the limit is.** For an increasing sequence, the limit is the supremum of the terms, so every term is at most the limit.
```

## 3.3.6 Quick Check

1. Is $x_n = \frac{n}{n + 1}$ increasing? What is its supremum, and is it attained?
2. Let $x_1 = 0$, $x_{n+1} = \sqrt{2 + x_n}$. Compute $x_2, x_3$ and guess the limit.
3. Why does a decreasing sequence of positive numbers always converge?
4. Name an increasing sequence of rational numbers whose limit is irrational.

````{admonition} Answers to Quick Checks
:class: dropdown
1. Yes. $\sup = 1$, not attained.
2. $x_2 = \sqrt2 \approx 1.414$, $x_3 = \sqrt{2 + \sqrt 2} \approx 1.848$. The limit $L$ satisfies $L = \sqrt{2 + L}$, so $L = 2$ (after proving convergence).
3. It is monotone and bounded below by $0$ and above by $x_1$.
4. The decimal truncations of $\sqrt 2$, or $\left(1 + \frac1n\right)^n$ (limit $e$).
````

## 3.3.7 Now do it in Python

```python
from fractions import Fraction as F
import math
import pandas as pd

# 1. Running record of annual maximum temperature, Atlanta 1930-2024: increasing and bounded
a = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="annual_1930_2024")
rec = a.TMAX_max_C.cummax()
print("running record is increasing:", bool(rec.is_monotonic_increasing))
up = rec.diff().fillna(1) > 0
print("years the record rose:", [(int(y), float(v)) for y, v in zip(a.Year[up], rec[up])])
print("final value (sup of the sequence):", float(rec.iloc[-1]), "| an upper bound used: 60 C")
lows = a.TMIN_min_C.cummin()
print("running record low is decreasing:", bool(lows.is_monotonic_decreasing), "| inf:", float(lows.iloc[-1]),
      "| years it fell:", [(int(y), float(v)) for y, v in zip(a.Year[lows.diff().fillna(-1) < 0], lows[lows.diff().fillna(-1) < 0])])

# 2. x_1 = 2, x_(n+1) = (x_n + 2/x_n)/2: decreasing, bounded below by sqrt 2
x = F(2)
for n in range(1, 6):
    print(f"x_{n} = {float(x):.15f}, x_n^2 - 2 = {float(x * x - 2):.3e}")
    x = (x + 2 / x) / 2

# 3. e_n = (1 + 1/n)^n is increasing and bounded above by 3
e = lambda n: F(n + 1, n) ** n
print("increasing for n = 1..200:", all(e(n) < e(n + 1) for n in range(1, 200)))
for n in [1, 2, 10, 100, 1000]:
    print(f"e_{n} = {float(e(n)):.10f}")
print("math.e =", math.e, "| e - e_1000 =", f"{math.e - float(e(1000)):.3e}")
```

Output:

```text
running record is increasing: True
years the record rose: [(1930, 39.4), (1980, 40.6), (2012, 41.1)]
final value (sup of the sequence): 41.1 | an upper bound used: 60 C
running record low is decreasing: True | inf: -22.2 | years it fell: [(1930, -9.4), (1933, -14.4), (1936, -15.0), (1940, -15.6), (1950, -16.1), (1962, -17.2), (1963, -19.4), (1982, -20.6), (1985, -22.2)]
x_1 = 2.000000000000000, x_n^2 - 2 = 2.000e+00
x_2 = 1.500000000000000, x_n^2 - 2 = 2.500e-01
x_3 = 1.416666666666667, x_n^2 - 2 = 6.944e-03
x_4 = 1.414215686274510, x_n^2 - 2 = 6.007e-06
x_5 = 1.414213562374690, x_n^2 - 2 = 4.511e-12
increasing for n = 1..200: True
e_1 = 2.0000000000
e_2 = 2.2500000000
e_10 = 2.5937424601
e_100 = 2.7048138294
e_1000 = 2.7169239322
math.e = 2.718281828459045 | e - e_1000 = 1.358e-03
```

**Reading the output.**

- The running record high is increasing and rose only three times, in 1930 (the first year), 1980 and 2012. Its largest value is $41.1^\circ$C. The running record low is decreasing and fell nine times, the last in 1985, to $-22.2^\circ$C.
- A running record of a bounded quantity is a monotone bounded sequence. If observation went on forever, {prf:ref}`thm-mct` guarantees that the record would converge to its supremum. The data cannot tell us what that supremum is.
- The square-root iteration from $s_1 = 2$ decreases, and $s_n^2 - 2$ shrinks from $0.25$ to $7 \times 10^{-3}$, $6 \times 10^{-6}$ and $5 \times 10^{-12}$, so the number of correct digits roughly doubles each step.
- $e_n = (1 + \frac1n)^n$ increases (checked for $n \le 200$, proved in {prf:ref}`thm-e`), but slowly. Even $e_{1000}$ differs from $e$ by about $1.4 \times 10^{-3}$.

```{admonition} Data Science Connection
:class: tip
**Running maxima and records.** Running maxima are monotone, so they always converge or diverge to $+\infty$. In practice, records in a changing climate may be driven by a trend as well as by chance, so a running record is not evidence by itself that a limit is near. Extreme-value statistics model how often records should break when there is no trend.

**Monotone algorithms.** Many algorithms improve an objective at each step (coordinate ascent, the EM algorithm, the Babylonian method after the first step). If the objective is bounded, the Monotone Convergence Theorem guarantees that the objective values converge, though not necessarily to the best possible value.

**Compounding.** $(1 + \frac{r}{n})^n \to e^r$ connects compounding $n$ times per year with continuous compounding, the basis of continuously compounded growth rates.
```

```{admonition} Looking Ahead
:class: seealso
Not every bounded sequence is monotone. Section 3.4 shows that every sequence *contains* a monotone subsequence, and so every bounded sequence has a convergent subsequence (Bolzano–Weierstrass).
```

## 3.3.8 Exercises

### Quick Check

1. Let $x_1 = 8$ and $x_{n+1} = \frac12 x_n + 2$. Show $(x_n)$ is decreasing and bounded below, and find its limit.
2. Is $x_n = \frac{2^n}{n!}$ eventually decreasing? From which $n$?

````{admonition} Answers
:class: dropdown
1. By induction $x_n > 4$, so $x_{n+1} - x_n = 2 - \frac12 x_n < 0$. The limit satisfies $L = \frac12 L + 2$, so $L = 4$. 2. $\frac{x_{n+1}}{x_n} = \frac{2}{n+1} \le 1$ for $n \ge 1$, with equality only at $n = 1$. So $x_2 \ge x_3 \ge \cdots$ (strictly from $n = 2$).
````

### Basic Practice

3. Let $x_1 > 1$ and $x_{n+1} := 2 - \frac{1}{x_n}$. Prove $(x_n)$ is decreasing and bounded below by $1$, and find the limit.
4. Let $x_1 := 1$ and $x_{n+1} := \sqrt{2 x_n}$. Prove $x_n \to 2$.
5. Prove that $x_n = \sum_{k=1}^n \frac{1}{k^2}$ converges. *(Hint: $\frac{1}{k^2} \le \frac{1}{k(k-1)} = \frac{1}{k - 1} - \frac1k$ for $k \ge 2$.)*
6. Let $a > 0$. Use the Monotone Convergence Theorem to show $a^{1/n} \to 1$. *(Treat $a > 1$ and $a < 1$ separately.)*

````{admonition} Solution to Exercise 4
:class: dropdown
By induction $1 \le x_n < 2$: $x_1 = 1$, and if $1 \le x_k < 2$ then $\sqrt 2 \le x_{k+1} = \sqrt{2x_k} < 2$. Increasing: $x_{n+1} \ge x_n \iff 2 x_n \ge x_n^2 \iff x_n \le 2$. So $x_n \to L$ with $1 \le L \le 2$, and $L = \sqrt{2L}$, so $L^2 = 2L$, and $L = 2$ (since $L \ge 1$).
````

### Intermediate Practice

7. Let $y_1 := \sqrt p$ for some $p > 0$, and $y_{n+1} := \sqrt{p + y_n}$. Prove that $(y_n)$ converges and find the limit.
8. Prove that the square-root iteration satisfies $s_{n+1} - \sqrt a = \frac{(s_n - \sqrt a)^2}{2 s_n}$. Explain why this means the number of correct digits roughly doubles.
9. Show that $(1 + \frac1n)^{n+1}$ is decreasing, and conclude $e_n < e < (1 + \frac1n)^{n+1}$ for all $n$.
10. Prove that every bounded monotone sequence of integers is eventually constant.

### Valid or invalid argument?

11. *"Let $x_1 = 1$ and $x_{n+1} = x_n^2 + 1$. If $x_n \to L$, then $L = L^2 + 1$, which has no real solution. So the sequence converges to a complex number."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The argument shows only that the sequence *cannot converge* to a real number. In fact $x_n \ge n$ by induction, so it is unbounded and diverges. Real sequences have real limits when they converge (the limit is a supremum in $\R$).
````

### Counterexample hunt

12. Find a sequence that is bounded and eventually increasing, and whose limit is *not* $\sup\{x_n\}$.

### Is it true?

13. Decide, and prove or disprove: (a) if $(x_n)$ is increasing and $(x_{2n})$ is bounded, then $(x_n)$ converges; (b) the sum of two monotone sequences is monotone; (c) if $(x_n)$ converges and $x_n > 0$, then $(x_n)$ is eventually monotone.

### Python Practice

14. Compute the running record of the annual minimum temperature (`TMIN_min_C`) from 1930, and the number of years between new record lows. Would a running *average* of annual maxima be monotone? Check.
15. Run the square-root iteration for $a = 10$ from $s_1 = 1$, with exact `Fraction` arithmetic, and print the number of correct decimal digits at each step.

### Challenge

16. Let $x_1 := 1$ and $x_{n+1} := 1 + \frac{1}{x_n}$. Show $(x_n)$ is not monotone, but $(x_{2n})$ and $(x_{2n-1})$ are. Find the limit of $(x_n)$.
17. Prove that $e$ is irrational. *(Assume $e = \frac pq$ and consider $q!\left(e - \sum_{k=0}^q \frac{1}{k!}\right)$.)*

## 3.3.9 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why a running record high temperature must "settle down" if it is bounded, and why that does not tell you what the final record will be. Then explain why you must prove a recursive sequence converges *before* solving $L = f(L)$, using $x_{n+1} = 2x_n$ as the warning example.
```

## 3.3.10 Summary

A monotone sequence converges exactly when it is bounded, and then its limit is the supremum (increasing case) or infimum (decreasing case) of its terms. The proof is a direct use of completeness, and the theorem fails in $\Q$. For a recursion $x_{n+1} = f(x_n)$, prove a bound and monotonicity by induction, conclude convergence, and only then solve $L = f(L)$. The iteration $s_{n+1} = \frac12(s_n + a/s_n)$ converges to $\sqrt a$, and $(1 + \frac1n)^n$ increases to $e$. Running records in data are monotone sequences.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §3.3, "Monotone Sequences," pp. 70–78 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.5, "Upper and Lower Bounds," pp. 46–51, which contains the Monotone Convergence Theorem (2.5.4) {cite}`davidson_donsig_2002`.
