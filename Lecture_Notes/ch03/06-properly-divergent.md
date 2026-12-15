# 3.6 · Properly Divergent Sequences

<!--PHOTO-->
```{figure} figures/photo_0306.jpg
:alt: Fuel pump nozzles and grade buttons at a gas station
:width: 53%
:align: center

Photo: Tony Webster, CC BY 2.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Some divergent sequences wander, like $(-1)^n$. Others diverge in a definite direction: they eventually exceed every bound. Prices over the long run, the harmonic numbers $H_n$, and populations under constant growth are examples. This section defines "tending to $+\infty$" precisely and gives tools to prove it.

## 3.6.0 Objectives

**You will understand**

- what $\lim x_n = +\infty$ and $\lim x_n = -\infty$ mean, and why such sequences are still called divergent;
- that a monotone sequence either converges or diverges properly;
- that sequences can tend to $+\infty$ at very different speeds.

**You will be able to**

- prove from the definition that a sequence tends to $+\infty$, by finding $K(\alpha)$ for every bound $\alpha$;
- use the comparison theorem and the limit comparison theorem for proper divergence;
- compare growth rates such as $\ln n$, $\sqrt n$, $n$ and $b^n$;
- compute first-passage times (doubling dates, least $n$ with $x_n > M$) in Python, and explain why a non-monotone data series can still be modelled as tending to $+\infty$.

## 3.6.1 Motivation: prices without a ceiling

The Consumer Price Index was $21.48$ in January 1947 and $337.196$ in November 2026, about $15.7$ times higher {cite}`fred_cpiaucsl`. It first doubled in February 1973, doubled again by December 1980, and again by June 2000. Yet the CPI is not monotone: it fell in 110 of the 957 changes between consecutive months in the record. A model in which prices "grow without bound" says that, however high a level $\alpha$ you name, the index eventually stays above it. That is the definition of $\lim x_n = +\infty$. The data can show passages above levels; they cannot show "stays above forever."

## 3.6.2 Definition

```{prf:definition} Properly divergent sequence
:label: def-properly-divergent
Let $(x_n)$ be a sequence of real numbers.

1. $(x_n)$ **tends to $+\infty$**, written $\lim x_n = +\infty$, if for every $\alpha \in \R$ there is $K(\alpha) \in \N$ such that $x_n > \alpha$ for all $n \ge K(\alpha)$.
2. $(x_n)$ **tends to $-\infty$**, written $\lim x_n = -\infty$, if for every $\beta \in \R$ there is $K(\beta)$ such that $x_n < \beta$ for all $n \ge K(\beta)$.

In either case, $(x_n)$ is **properly divergent**.
```

The symbols $\pm\infty$ are not real numbers, and a properly divergent sequence is divergent: it has no limit in $\R$. The notation records *how* it diverges.

```{prf:example} Standard properly divergent sequences
:label: ex-proper-standard
1. $\lim n = +\infty$: given $\alpha$, the Archimedean Property gives $K > \alpha$, and $n \ge K$ implies $n > \alpha$.
2. If $b > 1$, then $\lim b^n = +\infty$: write $b = 1 + a$ with $a > 0$. Bernoulli's Inequality gives $b^n \ge 1 + na > na$, and $na > \alpha$ once $n > \frac{\alpha}{a}$.
3. $\lim H_n = +\infty$: from {prf:ref}`ex-harmonic-not-cauchy`, $H_{2^k} \ge 1 + \frac{k}{2}$, and $(H_n)$ is increasing, so $H_n > \alpha$ once $n \ge 2^k$ with $k > 2\alpha$.
4. $((-1)^n n)$ is divergent but not properly divergent: it has terms below every $\beta$ and above every $\alpha$.
```

```{prf:theorem} Monotone sequences
:label: thm-monotone-proper
A monotone sequence is properly divergent if and only if it is unbounded. If it is increasing and unbounded, its limit is $+\infty$; if decreasing and unbounded, $-\infty$.
```

*Proof (increasing case).* If $(x_n)$ is increasing and unbounded, it is unbounded above (it is bounded below by $x_1$). Given $\alpha$, some $x_K > \alpha$, and then $x_n \ge x_K > \alpha$ for $n \ge K$. The converse is clear. $\blacksquare$

Together with the Monotone Convergence Theorem: **every monotone sequence either converges or diverges properly.** Running records (Section 3.3) and partial sums of positive terms (Section 3.7) are always one or the other.

## 3.6.3 Comparison theorems

```{prf:theorem} Comparison for proper divergence
:label: thm-proper-comparison
Suppose $x_n \le y_n$ for all $n$ (or for all $n$ beyond some index).

1. If $\lim x_n = +\infty$, then $\lim y_n = +\infty$.
2. If $\lim y_n = -\infty$, then $\lim x_n = -\infty$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $\alpha \in \R$. There is $K$ with $x_n > \alpha$ for $n \ge K$. | $\lim x_n = +\infty$ |
| 2 | For $n \ge K$ (and beyond the index where $x_n \le y_n$ starts), $y_n \ge x_n > \alpha$. | Hypothesis |
| 3 | So $\lim y_n = +\infty$. Part 2 follows by applying part 1 to $-y_n \le -x_n$. | {prf:ref}`def-properly-divergent` |

$\blacksquare$

```{prf:theorem} Limit comparison
:label: thm-limit-comparison-proper
Let $x_n > 0$ and $y_n > 0$, and suppose $\lim \dfrac{x_n}{y_n} = L$ for some $L > 0$. Then $\lim x_n = +\infty$ if and only if $\lim y_n = +\infty$.
```

*Proof.* There is $K$ with $\frac{L}{2} < \frac{x_n}{y_n} < \frac{3L}{2}$ for $n \ge K$. So $\frac{L}{2} y_n < x_n < \frac{3L}{2} y_n$, and {prf:ref}`thm-proper-comparison` applies in both directions. $\blacksquare$

```{prf:example} Using limit comparison
:label: ex-limit-comparison
$x_n = \dfrac{n^2 + 1}{2n + 3}$ tends to $+\infty$: with $y_n = n$, $\frac{x_n}{y_n} = \frac{n^2 + 1}{2n^2 + 3n} \to \frac12 > 0$, and $n \to +\infty$.
```

Growth rates differ enormously. For the bound $M = 20$, the least $n$ with $\sqrt n > 20$ is $401$, while the least $n$ with $\ln n > 20$ is over 485 million. Both sequences tend to $+\infty$.

## 3.6.4 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Calling $+\infty$ a limit in $\R$.** "$\lim x_n = +\infty$" means the sequence diverges in a particular way. The limit theorems of Section 3.2 do not apply: for example, $n \to +\infty$ and $-n \to -\infty$, but $n + (-n) = 0$.

**Unbounded is not the same as properly divergent.** $((-1)^n n)$ is unbounded but does not tend to $+\infty$ or $-\infty$. Only for monotone sequences are the two the same.

**"Tends to $+\infty$" means "increasing."** The CPI tends upward but often decreases from one month to the next. The definition requires only that the sequence *eventually stays above* each level.

**Limit comparison with $L = 0$.** If $\frac{x_n}{y_n} \to 0$ and $y_n \to +\infty$, nothing follows about $x_n$: try $x_n = 1$, $y_n = n$.
```

## 3.6.5 Quick Check

1. Find $K(\alpha)$ for $x_n = 3n - 5$ and $\alpha = 1000$.
2. Does $x_n = \sqrt{n} - 10$ tend to $+\infty$?
3. Does $x_n = n \sin^2\left(\frac{n\pi}{2}\right)$ tend to $+\infty$?
4. If $x_n \to +\infty$ and $(y_n)$ is bounded, what is $\lim (x_n + y_n)$?

````{admonition} Answers to Quick Checks
:class: dropdown
1. $3n - 5 > 1000 \iff n > 335$, so $K = 336$.
2. Yes. Given $\alpha$, $\sqrt n - 10 > \alpha$ when $n > (\alpha + 10)^2$ (for $\alpha \ge -10$).
3. No: $x_n = 0$ for every even $n$.
4. $+\infty$: if $|y_n| \le M$, then $x_n + y_n \ge x_n - M$, and use {prf:ref}`thm-proper-comparison`.
````

## 3.6.6 Now do it in Python

```python
import math
import pandas as pd

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna()
first, last = c.iloc[0], c.iloc[-1]
print(f"CPI {first.Month} = {first.CPI}, CPI {last.Month} = {last.CPI}, ratio = {last.CPI / first.CPI:.4f}")
dec = (c.CPI.diff() < 0).sum()
print(f"months with a decrease: {dec} of {len(c) - 1} changes between consecutive available months (CPI is not monotone)")
# Each time the CPI first reaches 2^k times its January 1947 value
for k in range(1, 4):
    hit = c[c.CPI >= first.CPI * 2**k].iloc[0]
    print(f"first month with CPI >= {2**k} x {first.CPI}: {hit.Month} (CPI {hit.CPI})")
# purchasing power of a January-1947 dollar
print(f"value in {last.Month} of 1 January-1947 dollar, in 1947 dollars: {first.CPI / last.CPI:.4f}")

# Geometric model x_n = a b^n with b > 1 is properly divergent: least n with x_n > M
a, b = 100.0, 1.03
for M in [1e3, 1e6, 1e9]:
    n = math.ceil(math.log(M / a) / math.log(b))
    while a * b**n <= M:
        n += 1
    print(f"b = {b}: least n with 100*b^n > {M:.0e} is {n}")

# Slow divergence: least n with log n > M, and with sqrt n > M
for M in [5, 10, 20]:
    print(f"M = {M}: least n with sqrt(n) > M is {M * M + 1}; least n with ln(n) > M is {math.floor(math.exp(M)) + 1:,}")
```

Output:

```text
CPI 1947-01 = 21.48, CPI 2026-11 = 337.196, ratio = 15.6981
months with a decrease: 110 of 957 changes between consecutive available months (CPI is not monotone)
first month with CPI >= 2 x 21.48: 1973-02 (CPI 43.0)
first month with CPI >= 4 x 21.48: 1980-12 (CPI 86.4)
first month with CPI >= 8 x 21.48: 2000-06 (CPI 172.2)
value in 2026-11 of 1 January-1947 dollar, in 1947 dollars: 0.0637
b = 1.03: least n with 100*b^n > 1e+03 is 78
b = 1.03: least n with 100*b^n > 1e+06 is 312
b = 1.03: least n with 100*b^n > 1e+09 is 546
M = 5: least n with sqrt(n) > M is 26; least n with ln(n) > M is 149
M = 10: least n with sqrt(n) > M is 101; least n with ln(n) > M is 22,027
M = 20: least n with sqrt(n) > M is 401; least n with ln(n) > M is 485,165,196
```

**Reading the output.**

- The CPI rose by a factor of about $15.7$ from January 1947 to November 2026, but fell in 110 of the 957 changes between consecutive available months. (October 2025 is blank in the FRED download, so one change spans two months.) A model with $\lim \text{CPI}_n = +\infty$ allows such dips; it requires only that the index eventually stays above any level.
- The CPI first reached $2\times$, $4\times$ and $8\times$ its 1947 value in February 1973, December 1980 and June 2000. The waiting times (about 26, 8 and 19.5 years) differ because inflation was much higher in the 1970s.
- A January-1947 dollar was worth about $0.064$ 1947-dollars in November 2026. In a model where prices tend to $+\infty$, the purchasing power $\frac{1}{\text{CPI}_n}$ tends to $0$ (Exercise 4).
- In the geometric model $100 \cdot 1.03^n$, each thousand-fold increase in the level $M$ takes the same number of extra steps (234), because $\ln M$ grows by the same amount. For $\sqrt n$ and $\ln n$, the first-passage times show how slowly some sequences diverge.

```{admonition} Data Science Connection
:class: tip
**Nominal versus real values.** Dividing a price series by the CPI converts it into constant dollars. Because the CPI grows without bound in the long run, comparisons of nominal amounts across decades are misleading; reports should state the price level used.

**Growth rates and complexity.** Proper divergence comes with a speed. Algorithms whose cost grows like $\ln n$, $\sqrt n$, $n$ or $2^n$ all have cost tending to $+\infty$, but the first-passage times show why only the first few scale to large inputs.

**Trends with noise.** A series can trend to $+\infty$ while falling often in the short run. Detecting a trend is a statement about long-run behaviour, which needs a model and cannot be read from a few observations.
```

```{admonition} Looking Ahead
:class: seealso
Section 3.7 studies running totals. The partial sums of a series with positive terms are increasing, so by {prf:ref}`thm-monotone-proper` they either converge or tend to $+\infty$. The harmonic series is the standard example of the second case.
```

## 3.6.7 Exercises

### Quick Check

1. Show that $\lim \left(n^2 - 10n\right) = +\infty$.
2. Show that $\lim \dfrac{-n^3}{n + 1} = -\infty$.

````{admonition} Answers
:class: dropdown
1. For $n \ge 20$, $n^2 - 10n = n(n - 10) \ge 10n$, and $10n \to +\infty$. 2. $\frac{n^3}{n+1} \ge \frac{n^3}{2n} = \frac{n^2}{2} \to +\infty$, so its negative tends to $-\infty$.
````

### Basic Practice

3. Show that if $x_n > 0$, then $\lim x_n = 0$ if and only if $\lim \frac{1}{x_n} = +\infty$.
4. Use Exercise 3 to show that $\frac{1}{\text{CPI}_n} \to 0$ in any model where $\text{CPI}_n \to +\infty$.
5. Show that $\lim \sqrt{n^2 + 2} = +\infty$ and $\lim \dfrac{n}{\sqrt{n + 1}} = +\infty$.
6. Let $x_n \to +\infty$ and $y_n \to +\infty$. Show $x_n + y_n \to +\infty$ and $x_n y_n \to +\infty$.

````{admonition} Solution to Exercise 3
:class: dropdown
Suppose $x_n \to 0$. Given $\alpha > 0$, choose $K$ with $x_n < \frac1\alpha$ for $n \ge K$; then $\frac{1}{x_n} > \alpha$. (For $\alpha \le 0$, any $K$ works.) Conversely, if $\frac{1}{x_n} \to +\infty$, given $\varepsilon > 0$ choose $K$ with $\frac{1}{x_n} > \frac1\varepsilon$ for $n \ge K$; then $0 < x_n < \varepsilon$.
````

### Intermediate Practice

7. Prove that $\lim \dfrac{\ln n}{n^p} = 0$ for every $p > 0$. Conclude that $\ln n$ tends to $+\infty$ more slowly than any power.
8. Show that if $x_n > 0$ and $\frac{x_{n+1}}{x_n} \to L > 1$, then $x_n \to +\infty$.
9. Let $(x_n)$ be properly divergent and $(y_n)$ be a subsequence. Show $(y_n)$ is properly divergent in the same direction.
10. Find $\lim \left(\sqrt{n^2 + n} - n\right)$. Is the sequence properly divergent?

### Valid or invalid argument?

11. *"Claim: $x_n = n - \sqrt n$ is not properly divergent. Proof: $n \to +\infty$ and $\sqrt n \to +\infty$, and $\infty - \infty = 0$."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** "$\infty - \infty$" is not a number, and the limit theorems do not apply to properly divergent sequences. In fact $n - \sqrt n = \sqrt n(\sqrt n - 1) \ge \sqrt n$ for $n \ge 4$, so $x_n \to +\infty$.
````

### Counterexample hunt

12. Find sequences with $x_n \to +\infty$ and $y_n \to -\infty$ such that $(x_n + y_n)$ (a) tends to $+\infty$; (b) converges to $7$; (c) is bounded and divergent.

### Is it true?

13. Decide, and prove or disprove: (a) if $x_n \to +\infty$, then $(x_n)$ is eventually increasing; (b) if $(x_n)$ is unbounded above and increasing from some index on, then $x_n \to +\infty$; (c) if $x_n \to +\infty$ and $y_n \to +\infty$, then $\frac{x_n}{y_n} \to 1$.

### Python Practice

14. For the CPI, find the longest stretch of consecutive months in which the index stayed *below* an earlier peak. How does this relate to the difference between "tends to $+\infty$" and "is increasing"?
15. For $x_n = \frac{n}{\ln n}$ ($n \ge 2$), compute the least $n$ with $x_n > M$ for $M = 10, 100, 1000$, and compare with $\sqrt n$.

### Challenge

16. Prove that if $x_n \to +\infty$, then the averages $\frac{x_1 + \cdots + x_n}{n} \to +\infty$.
17. Prove that for every $k \in \N$ and $b > 1$, $\lim \dfrac{b^n}{n^k} = +\infty$.

## 3.6.8 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why "the CPI tends to infinity" is a reasonable long-run model even though the CPI sometimes falls from one month to the next. Then explain why $(-1)^n n$ is unbounded but does not tend to $+\infty$ or $-\infty$.
```

## 3.6.9 Summary

A sequence tends to $+\infty$ if for every level $\alpha$ it eventually stays above $\alpha$, and to $-\infty$ if it eventually stays below every level $\beta$. Such sequences are properly divergent: they diverge, in a definite direction. Every monotone sequence either converges or diverges properly. Comparison ($x_n \le y_n$) and limit comparison ($\frac{x_n}{y_n} \to L > 0$) transfer proper divergence between sequences. Standard examples are $n$, $b^n$ for $b > 1$, $\sqrt n$, $\ln n$ and $H_n$, with very different speeds. The CPI shows how a long-run upward model can coexist with frequent short-run declines.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §3.6, "Properly Divergent Sequences," pp. 91–94 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, Exercises for §2.5, Exercise A (the definition of $\lim a_n = +\infty$), pp. 49–50, and §3.1, "Convergent Series," p. 66 onward, where the harmonic series is shown to diverge to $+\infty$ {cite}`davidson_donsig_2002`.
