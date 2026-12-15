# 3.1 · Sequences and Their Limits

<!--PHOTO-->
```{figure} figures/photo_0301.jpg
:alt: A smiling mother lifting her baby
:width: 60%
:align: center

Photo: tabakpolska, CC0, via Wikimedia Commons.
```
<!--/PHOTO-->





"The infant mortality rate is leveling off near 5.5 deaths per 1,000 births." Statements like this are about where a sequence is heading. This section makes "heading toward $x$" precise. The definition of a limit uses two quantifiers, "for every $\varepsilon$" and "there exists $K$." Reading, writing and using that definition is the central skill of the course.

## 3.1.0 Objectives

**You will understand**

- a sequence as a function on $\N$, and the difference between the sequence $(x_n)$ and its set of values $\{x_n : n \in \N\}$;
- the $\varepsilon$–$K$ definition of the limit of a sequence, and why $K$ is allowed to depend on $\varepsilon$;
- why a limit, when it exists, is unique, and why changing finitely many terms does not affect convergence.

**You will be able to**

- prove from the definition that a given number is the limit of a sequence, by finding $K(\varepsilon)$;
- prove that a sequence does not converge to a given number, or does not converge at all;
- use a known limit and an inequality $|x_n - x| \le C\, a_n$ to prove convergence;
- compute $K(\varepsilon)$ in Python, and explain why checking finitely many terms of a data series is evidence about a limit, never proof.

## 3.1.1 Motivation: does the rate settle down?

From 2007 to 2024, the U.S. infant mortality rate fell from $6.75$ to $5.52$ deaths per 1,000 live births, with small rises in 2015, 2021 and 2022 {cite}`cdc_wonder_lbd`. Suppose someone claims the rate "is settling near $5.6$." How would we check? A natural test: pick a tolerance, say $0.1$, and ask whether, *from some year on*, every rate stays within $0.1$ of $5.6$. For the data, that holds from 2022 on. With tolerance $0.05$ it fails, because the 2024 rate is $0.08$ away. The definition of a limit asks this question for *every* tolerance $\varepsilon > 0$, and asks it about an infinite sequence, not an 18-year record.

## 3.1.2 Sequences

```{prf:definition} Sequence
:label: def-sequence
A **sequence** of real numbers is a function $X : \N \to \R$. Its value $x_n := X(n)$ is the **$n$-th term**. We write the sequence as $X = (x_n)$ or $(x_n : n \in \N)$.
```

A sequence is not the same as its set of values. The sequence $((-1)^n) = (-1, 1, -1, 1, \ldots)$ has infinitely many terms but its range is the two-point set $\{-1, 1\}$. Sequences can be given by a formula ($x_n = \frac1n$), by listing a pattern, or **recursively**, by giving $x_1$ and a rule for $x_{n+1}$ in terms of earlier terms. For example, $x_1 := 1$, $x_{n+1} := 2x_n + 1$ gives $1, 3, 7, 15, \ldots$, and induction shows $x_n = 2^n - 1$.

## 3.1.3 The limit of a sequence

```{prf:definition} Limit of a sequence
:label: def-seq-limit
A sequence $(x_n)$ **converges** to $x \in \R$, and $x$ is a **limit** of $(x_n)$, if for every $\varepsilon > 0$ there is a natural number $K(\varepsilon)$ such that

$$
|x_n - x| < \varepsilon \quad \text{for all } n \ge K(\varepsilon).
$$

A sequence that has a limit is **convergent**. A sequence with no limit is **divergent**. We write $\lim x_n = x$, or $x_n \to x$.
```

In words: however small a tolerance $\varepsilon$ you choose, the terms are eventually all within $\varepsilon$ of $x$. The number $K$ depends on $\varepsilon$; smaller tolerances usually need larger $K$. In the language of Section 2.2, $x_n \to x$ means every $\varepsilon$-neighborhood $V_\varepsilon(x)$ contains all but finitely many terms.

```{prf:theorem} Uniqueness of limits
:label: thm-limit-unique
A sequence of real numbers can have at most one limit.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $x_n \to x'$ and $x_n \to x''$, and let $\varepsilon > 0$. | Assumption |
| 2 | There is $K'$ with $|x_n - x'| < \frac{\varepsilon}{2}$ for $n \ge K'$, and $K''$ with $|x_n - x''| < \frac{\varepsilon}{2}$ for $n \ge K''$. | {prf:ref}`def-seq-limit` with $\frac{\varepsilon}{2}$ |
| 3 | Let $K := \max\{K', K''\}$. Then $|x' - x''| \le |x' - x_K| + |x_K - x''| < \varepsilon$. | Triangle Inequality, Step 2 at $n = K$ |
| 4 | $|x' - x''| < \varepsilon$ for every $\varepsilon > 0$, so $x' = x''$. | Section 2.1: a nonnegative number below every positive number is $0$ |

$\blacksquare$

## 3.1.4 Worked examples

```{prf:example} $\lim \frac1n = 0$
:label: ex-lim-1-over-n
Let $\varepsilon > 0$. By the Archimedean Property there is $K \in \N$ with $\frac1K < \varepsilon$. For $n \ge K$, $|x_n - 0| = \frac1n \le \frac1K < \varepsilon$. So $\frac1n \to 0$.
```

```{prf:example} Finding $K(\varepsilon)$ explicitly
:label: ex-lim-3n2
Claim: $\lim \dfrac{3n + 2}{n + 1} = 3$. Compute the distance first:

$$
\left|\frac{3n + 2}{n + 1} - 3\right| = \left|\frac{3n + 2 - 3n - 3}{n + 1}\right| = \frac{1}{n + 1}.
$$

So $|x_n - 3| < \varepsilon$ exactly when $n + 1 > \frac1\varepsilon$. Given $\varepsilon > 0$, choose $K \in \N$ with $K > \frac1\varepsilon - 1$ (Archimedean Property). For $n \ge K$, $\frac{1}{n+1} \le \frac{1}{K+1} < \varepsilon$. For $\varepsilon = 0.01$ the least such $K$ is $100$.
```

```{prf:example} A sequence with no limit
:label: ex-alternating
$((-1)^n)$ diverges. Suppose $x_n \to a$. With $\varepsilon = 1$, there is $K$ such that $|(-1)^n - a| < 1$ for all $n \ge K$. Taking an odd $n \ge K$ gives $|{-1} - a| < 1$, and an even one gives $|1 - a| < 1$. Then $2 = |1 - (-1)| \le |1 - a| + |a - (-1)| < 2$, a contradiction.
```

```{prf:example} Geometric sequences
:label: ex-geometric-seq
If $0 < b < 1$, then $b^n \to 0$. Write $b = \frac{1}{1 + a}$ with $a > 0$. By Bernoulli's Inequality (Section 2.1), $(1 + a)^n \ge 1 + na > na$, so $0 < b^n < \frac{1}{na}$. Given $\varepsilon > 0$, choose $K > \frac{1}{a\varepsilon}$. For $n \ge K$, $b^n < \frac{1}{na} \le \frac{1}{Ka} < \varepsilon$.
```

The last example uses a pattern worth naming.

```{prf:theorem} Comparison with a null sequence
:label: thm-compare-null
Let $(a_n)$ be a sequence of positive numbers with $a_n \to 0$. If there are a constant $C > 0$ and $m \in \N$ with $|x_n - x| \le C a_n$ for all $n \ge m$, then $x_n \to x$.
```

*Proof.* Let $\varepsilon > 0$. Since $a_n \to 0$, there is $K_1$ with $a_n < \frac{\varepsilon}{C}$ for $n \ge K_1$. For $n \ge K := \max\{K_1, m\}$, $|x_n - x| \le C a_n < \varepsilon$. $\blacksquare$

## 3.1.5 Tails

```{prf:definition} Tail of a sequence
:label: def-tail
For $m \in \N$, the **$m$-tail** of $X = (x_n)$ is the sequence $X_m := (x_{m+n} : n \in \N) = (x_{m+1}, x_{m+2}, \ldots)$.
```

```{prf:theorem} Tails converge together
:label: thm-tail
For each $m$, $X_m$ converges if and only if $X$ converges, and then $\lim X_m = \lim X$.
```

The proof is Exercise 9: the index $K$ for one sequence shifts by $m$ to give an index for the other. The practical meaning is that convergence depends only on the long run. Changing, deleting or adding finitely many terms never affects whether a sequence converges, or its limit.

## 3.1.6 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Choosing $K$ before $\varepsilon$.** The definition says "for every $\varepsilon$ there is $K$." A single $K$ that works for all $\varepsilon$ would force the tail to be constant.

**Checking a few terms.** "The first 1,000 terms get closer to 3" proves nothing. Convergence is about *all* $n \ge K$. In Python, a check of many terms is evidence, not proof.

**"Getting closer means converging."** The sequence $1 + \frac1n$ gets closer to $0$ with every step, but its limit is $1$. Converging to $x$ means getting *arbitrarily* close to $x$, not merely closer.

**Requiring the limit to be attained.** $\frac1n \to 0$, but no term equals $0$.

**Treating a data series as a sequence with a limit.** Eighteen years of rates have no limit in this sense. The data can be *consistent* with a model limit, and that is a modeling claim.
```

## 3.1.7 Quick Check

1. For $x_n = \frac{1}{n^2}$, find the least $K$ with $x_n < 0.001$ for all $n \ge K$.
2. Write the negation of "$x_n \to x$" using quantifiers.
3. Does $x_n = \frac{n}{n + 1}$ converge? To what?
4. True or false: if $x_n \to 2$, then $x_n > 1.9$ for all but finitely many $n$.

````{admonition} Answers to Quick Checks
:class: dropdown
1. $n^2 > 1000$ iff $n \ge 32$, so $K = 32$.
2. There is $\varepsilon_0 > 0$ such that for every $K \in \N$ there is some $n \ge K$ with $|x_n - x| \ge \varepsilon_0$.
3. Yes, to $1$: $\left|\frac{n}{n+1} - 1\right| = \frac{1}{n+1}$.
4. True. Use $\varepsilon = 0.1$.
````

## 3.1.8 Now do it in Python

```python
import math
import pandas as pd

# 1. K(eps) for x_n = (3n + 2)/(n + 1) -> 3:  |x_n - 3| = 1/(n + 1) < eps  iff  n > 1/eps - 1
x = lambda n: (3 * n + 2) / (n + 1)
for eps in [0.1, 0.01, 0.001]:
    K = math.floor(1 / eps - 1) + 1
    tail_ok = all(abs(x(n) - 3) < eps for n in range(K, K + 100000))
    print(f"eps = {eps}: K = {K}, |x_K - 3| = {abs(x(K) - 3):.6f}, |x_(K-1) - 3| = {abs(x(K - 1) - 3):.6f}, next 100000 terms within eps: {tail_ok}")

# 2. (-1)^n has no limit: every candidate L is at distance >= 1 from x_n for infinitely many n
for L in [-1, 0, 0.5, 1]:
    far = [n for n in range(1, 11) if abs((-1) ** n - L) >= 1]
    print(f"L = {L}: n <= 10 with |(-1)^n - L| >= 1: {far}")

# 3. b^n -> 0 for b = 0.98824 (the geometric-mean annual factor from Section 1.2)
b = 0.98824
for eps in [0.5, 0.1, 0.01]:
    K = math.ceil(math.log(eps) / math.log(b))
    while b ** K >= eps:
        K += 1
    print(f"b = {b}, eps = {eps}: least K with b^K < eps is {K}")

# 4. The data: national infant mortality rate per 1000 births, 2007-2024
d = pd.read_excel("data/cdc_wonder_infant_national_by_year_2007_2024.xlsx", sheet_name="national_by_year")
r = dict(zip(d.Year, d.RatePer1000))
print("rates:", [f"{y}:{r[y]}" for y in d.Year])
for L in [5.5, 5.6]:
    for eps in [0.2, 0.1, 0.05]:
        ok = [y for y in d.Year if all(abs(r[z] - L) < eps for z in d.Year if z >= y)]
        print(f"L = {L}, eps = {eps}: first year after which every rate is within eps: {ok[0] if ok else 'none'}")
```

Output:

```text
eps = 0.1: K = 10, |x_K - 3| = 0.090909, |x_(K-1) - 3| = 0.100000, next 100000 terms within eps: True
eps = 0.01: K = 100, |x_K - 3| = 0.009901, |x_(K-1) - 3| = 0.010000, next 100000 terms within eps: True
eps = 0.001: K = 1000, |x_K - 3| = 0.000999, |x_(K-1) - 3| = 0.001000, next 100000 terms within eps: True
L = -1: n <= 10 with |(-1)^n - L| >= 1: [2, 4, 6, 8, 10]
L = 0: n <= 10 with |(-1)^n - L| >= 1: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
L = 0.5: n <= 10 with |(-1)^n - L| >= 1: [1, 3, 5, 7, 9]
L = 1: n <= 10 with |(-1)^n - L| >= 1: [1, 3, 5, 7, 9]
b = 0.98824, eps = 0.5: least K with b^K < eps is 59
b = 0.98824, eps = 0.1: least K with b^K < eps is 195
b = 0.98824, eps = 0.01: least K with b^K < eps is 390
rates: ['2007:6.75', '2008:6.61', '2009:6.39', '2010:6.14', '2011:6.07', '2012:5.98', '2013:5.96', '2014:5.82', '2015:5.9', '2016:5.87', '2017:5.79', '2018:5.67', '2019:5.58', '2020:5.42', '2021:5.44', '2022:5.61', '2023:5.61', '2024:5.52']
L = 5.5, eps = 0.2: first year after which every rate is within eps: 2018
L = 5.5, eps = 0.1: first year after which every rate is within eps: 2024
L = 5.5, eps = 0.05: first year after which every rate is within eps: 2024
L = 5.6, eps = 0.2: first year after which every rate is within eps: 2017
L = 5.6, eps = 0.1: first year after which every rate is within eps: 2022
L = 5.6, eps = 0.05: first year after which every rate is within eps: none
```

**Reading the output.**

- For $\frac{3n+2}{n+1}$, the least valid $K$ is $10$, $100$ and $1000$ for $\varepsilon = 0.1, 0.01, 0.001$. The term just before $K$ sits exactly at distance $\varepsilon$, so $K - 1$ fails, as {prf:ref}`ex-lim-3n2` predicts. The next 100,000 terms also pass, which is consistent with the proof but does not replace it.
- For $(-1)^n$, every candidate limit $L$ has infinitely many terms (here, half or all of the first ten) at distance at least $1$. That is the negation of convergence with $\varepsilon_0 = 1$.
- For the geometric sequence $0.98824^n$ (the average year-over-year factor of the national infant mortality rate, from Section 1.2), the least $K$ with $b^K < 0.01$ is $390$. A geometric sequence with ratio close to $1$ converges slowly.
- For the CDC rates, the "from some year on, within $\varepsilon$ of $L$" test passes for $L = 5.6$, $\varepsilon = 0.1$ from 2022, and fails for $\varepsilon = 0.05$. With an 18-year record, the test can only be run for a few values of $\varepsilon$. It never checks "all $n \ge K$."

```{admonition} Data Science Connection
:class: tip
**Convergence diagnostics.** Iterative algorithms (gradient descent, the EM algorithm, Markov chain Monte Carlo) stop when successive values change by less than a tolerance, or when a statistic stays inside a band. These are finite versions of the $\varepsilon$–$K$ definition. They can stop too early: a sequence can stay inside a band for many steps and then leave it.

**Long-run claims.** "The rate is converging to 5.5" is a statement about a model, not about the data. A careful report gives the tolerance and the time window, as in "every rate since 2022 has been within 0.1 of 5.6."
```

```{admonition} Looking Ahead
:class: seealso
Section 3.2 proves limit theorems, so that limits of sums, products and quotients follow from simpler limits without new $\varepsilon$–$K$ arguments. The definition here will be adapted to limits of functions in Chapter 4.
```

## 3.1.9 Exercises

### Quick Check

1. Find $K(\varepsilon)$ for $x_n = \frac{2}{\sqrt n}$ and $\varepsilon = 0.1$.
2. Give the first five terms of $x_1 := 2$, $x_{n+1} := \frac{x_n}{2} + 1$, and guess the limit.

````{admonition} Answers
:class: dropdown
1. $\frac{2}{\sqrt n} < 0.1 \iff \sqrt n > 20 \iff n > 400$, so $K = 401$.
2. $2, 2, 2, 2, 2$: the sequence is constant, with limit $2$. (Starting from $x_1 = 0$ gives $0, 1, 1.5, 1.75, 1.875$, which also approaches $2$.)
````

### Basic Practice

3. Use the definition to prove: (a) $\lim \dfrac{n}{n^2 + 1} = 0$; (b) $\lim \dfrac{2n}{n + 3} = 2$; (c) $\lim \dfrac{(-1)^n n}{n^2 + 1} = 0$.
4. Prove that $\lim x_n = 0$ if and only if $\lim |x_n| = 0$.
5. Prove that if $x_n \to x$, then $|x_n| \to |x|$. Is the converse true?
6. Show that $\lim \left(\frac{1}{\sqrt n} - \frac{1}{\sqrt{n+1}}\right) = 0$.

````{admonition} Solution to Exercise 5
:class: dropdown
By the reverse Triangle Inequality, $\big||x_n| - |x|\big| \le |x_n - x|$, so the $K$ that works for $(x_n)$ works for $(|x_n|)$. The converse fails: $|(-1)^n| \to 1$ but $((-1)^n)$ diverges ({prf:ref}`ex-alternating`).
````

### Intermediate Practice

7. Prove that $\lim \dfrac{1}{\ln(n + 1)} = 0$. For $\varepsilon = 0.1$, how large must $n$ be?
8. Prove that $\lim n^{1/n} = 1$. *(Hint: write $n^{1/n} = 1 + k_n$ and use $(1 + k_n)^n \ge \frac{n(n-1)}{2} k_n^2$.)*
9. Prove {prf:ref}`thm-tail`.
10. Suppose $x_n \to x$ and $x > 0$. Prove there is $M$ with $x_n > 0$ for all $n \ge M$.

### Valid or invalid argument?

11. *"Claim: $\frac{n+1}{n} \to 1$. Proof: let $K = 1000$. For $n \ge 1000$, $\left|\frac{n+1}{n} - 1\right| = \frac1n \le 0.001$, which is small. So the limit is 1."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid** (as a proof, although the claim is true). It shows only that the terms are eventually within $0.001$ of $1$. The definition requires a $K$ for *every* $\varepsilon > 0$. A correct proof chooses $K > \frac1\varepsilon$ for arbitrary $\varepsilon$.
````

### Counterexample hunt

12. Find a sequence such that $|x_{n+1} - x_n| \to 0$ but $(x_n)$ does not converge. *(This will matter in Section 3.5.)*

### Is it true?

13. Decide, and prove or disprove: (a) if $x_n \to x$ and $x_n > 0$ for all $n$, then $x > 0$; (b) if $x_n^2 \to 4$, then $x_n \to 2$ or $x_n \to -2$; (c) if $(x_n)$ converges and $(y_n)$ diverges, then $(x_n + y_n)$ diverges.

### Python Practice

14. Write `least_K(x, L, eps, N)` that returns the least $K \le N$ such that $|x_n - L| < \varepsilon$ for all $K \le n \le N$. Run it on $x_n = \frac{\sin n}{\sqrt n}$ with $L = 0$ and $\varepsilon = 0.01$, for $N = 10^4$ and $N = 10^6$. Why can the answer change with $N$?
15. Using the national CDC rates, find the smallest $\varepsilon$ (to two decimals) for which "every rate from 2020 on is within $\varepsilon$ of $5.5$" is true. Then explain what this does and does not say about a limit.

### Challenge

16. Prove that if $x_n \to x$, then the averages $\sigma_n := \frac{x_1 + \cdots + x_n}{n}$ also converge to $x$. Give an example where $(\sigma_n)$ converges but $(x_n)$ does not.
17. Let $0 < b < 1$. Prove that $n b^n \to 0$.

## 3.1.10 Say it out loud

```{admonition} Say it out loud
:class: note
Explain the definition of $x_n \to x$ to a classmate as a game between a skeptic, who chooses $\varepsilon$, and a prover, who answers with $K$. Who moves first, and what does the prover need to win? Then explain why an 18-year table of infant mortality rates cannot settle whether the rate "converges."
```

## 3.1.11 Summary

A sequence is a function on $\N$. It converges to $x$ when every tolerance $\varepsilon > 0$ has an index $K(\varepsilon)$ beyond which all terms are within $\varepsilon$ of $x$. Limits are unique, and convergence depends only on tails. Standard limits include $\frac1n \to 0$ and $b^n \to 0$ for $0 < b < 1$, and $((-1)^n)$ diverges. To prove convergence, simplify $|x_n - x|$, bound it by a multiple of a known null sequence, and choose $K$. Finite data and finite computations can be consistent with a limit, but never prove one.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §3.1, "Sequences and Their Limits," pp. 55–63 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.3, "Limits," pp. 37–42 {cite}`davidson_donsig_2002`.
