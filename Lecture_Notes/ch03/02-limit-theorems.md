# 3.2 · Limit Theorems

<!--PHOTO-->
```{figure} figures/photo_0302.jpg
:alt: A maternity hospital building with a statue of a mother and child at the entrance
:width: 60%
:align: center

Photo: Theindigochxld, CC BY-SA 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Proving every limit straight from the $\varepsilon$–$K$ definition would be slow. This section proves a toolkit once, so it can be used everywhere: convergent sequences are bounded; limits respect sums, products, quotients and inequalities; a sequence squeezed between two sequences with the same limit has that limit; and ratios of successive terms can show that a sequence tends to $0$.

## 3.2.0 Objectives

**You will understand**

- why every convergent sequence is bounded, and why the converse fails;
- how limits interact with algebraic operations and with inequalities, and where the hypotheses (such as a nonzero limit in a quotient) are needed;
- why the Squeeze Theorem and the ratio test work.

**You will be able to**

- compute limits of rational expressions in $n$ by dividing by the highest power and applying the limit theorems;
- use the Squeeze Theorem with bounds such as $|\sin n| \le 1$;
- apply the ratio test to sequences such as $\frac{n^k}{b^n}$;
- write two-column proofs of the product rule and the order rule for limits;
- check the algebra of limits numerically in Python and on CDC data, where deaths, births and the rate are linked by a product.

## 3.2.1 Motivation: rates, counts and products

The infant mortality rate is a ratio, $\text{rate}_n = 1000 \cdot \frac{\text{deaths}_n}{\text{births}_n}$. Year-over-year factors multiply: the factor by which deaths changed equals the factor for births times the factor for the rate. If, in a model, births and the rate both settle down, do deaths settle down too, and to what? The limit theorems answer such questions: limits of products are products of limits, and limits of quotients are quotients of limits when the denominator's limit is not $0$.

## 3.2.2 Bounded sequences

```{prf:definition} Bounded sequence
:label: def-bounded-seq
A sequence $(x_n)$ is **bounded** if there is $M > 0$ with $|x_n| \le M$ for all $n \in \N$.
```

```{prf:theorem} Convergent sequences are bounded
:label: thm-conv-bounded
If $(x_n)$ converges, then it is bounded.
```

*Proof.* Let $x = \lim x_n$. With $\varepsilon = 1$, there is $K$ such that $|x_n - x| < 1$, so $|x_n| < |x| + 1$, for $n \ge K$. Let $M := \max\{|x_1|, \ldots, |x_{K-1}|, |x| + 1\}$. Then $|x_n| \le M$ for every $n$. $\blacksquare$

The converse fails: $((-1)^n)$ is bounded and divergent. The contrapositive is useful: an **unbounded sequence diverges**. For example, $(n)$ and $(2^n)$ diverge.

## 3.2.3 The algebra of limits

```{prf:theorem} Limits of sums, products and quotients
:label: thm-limit-algebra
Let $x_n \to x$, $y_n \to y$ and $c \in \R$. Then

1. $x_n + y_n \to x + y$, $\ x_n - y_n \to x - y$, and $c\, x_n \to c x$;
2. $x_n y_n \to x y$;
3. if $y_n \neq 0$ for all $n$ and $y \neq 0$, then $\dfrac{x_n}{y_n} \to \dfrac{x}{y}$.
```

*Proof of 2.*

| Step | Statement | Reason |
|---|---|---|
| 1 | $|x_n y_n - xy| = |x_n y_n - x_n y + x_n y - xy| \le |x_n|\,|y_n - y| + |y|\,|x_n - x|$. | Add and subtract $x_n y$; Triangle Inequality |
| 2 | There is $M_1$ with $|x_n| \le M_1$ for all $n$. Let $M := \max\{M_1, |y|\}$. | {prf:ref}`thm-conv-bounded` |
| 3 | $|x_n y_n - xy| \le M\left(|y_n - y| + |x_n - x|\right)$. | Steps 1–2 |
| 4 | Given $\varepsilon > 0$, choose $K_1$ with $|x_n - x| < \frac{\varepsilon}{2M}$ and $K_2$ with $|y_n - y| < \frac{\varepsilon}{2M}$ for $n$ beyond each. | Definition of limit |
| 5 | For $n \ge \max\{K_1, K_2\}$, $|x_n y_n - xy| < M \cdot \frac{\varepsilon}{M} = \varepsilon$. | Steps 3–4 |

$\blacksquare$

For part 3 it is enough to show $\frac{1}{y_n} \to \frac1y$ and then use part 2. Since $y_n \to y \neq 0$, eventually $|y_n| > \frac{|y|}{2}$, so $\left|\frac{1}{y_n} - \frac1y\right| = \frac{|y - y_n|}{|y_n|\,|y|} \le \frac{2}{|y|^2}|y_n - y|$, and {prf:ref}`thm-compare-null` applies (Exercise 9).

```{prf:example} Rational expressions in $n$
:label: ex-rational-limit
To find $\lim \dfrac{2n^2 + 3n}{n^2 + 1}$, divide numerator and denominator by $n^2$: $\dfrac{2 + 3/n}{1 + 1/n^2}$. Since $\frac1n \to 0$ and $\frac{1}{n^2} = \frac1n \cdot \frac1n \to 0$, the numerator tends to $2$ and the denominator to $1 \neq 0$. So the limit is $2$. Dividing first is essential: the original numerator and denominator are unbounded, so {prf:ref}`thm-limit-algebra` does not apply to them directly.
```

## 3.2.4 Limits and inequalities

```{prf:theorem} Limits preserve weak inequalities
:label: thm-limit-order
1. If $x_n \to x$ and $x_n \ge 0$ for all $n$, then $x \ge 0$.
2. If $x_n \to x$, $y_n \to y$ and $x_n \le y_n$ for all $n$, then $x \le y$.
3. If $x_n \to x$ and $a \le x_n \le b$ for all $n$, then $a \le x \le b$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose (for part 1) that $x < 0$. Let $\varepsilon := -x > 0$. | Assumption for contradiction |
| 2 | There is $K$ with $x - \varepsilon < x_K < x + \varepsilon = 0$. | Definition of limit at $n = K$ |
| 3 | $x_K < 0$, contradicting $x_K \ge 0$. So $x \ge 0$. | Step 2 |
| 4 | For part 2, apply part 1 to $y_n - x_n \ge 0$, which tends to $y - x$. | {prf:ref}`thm-limit-algebra` |
| 5 | Part 3 follows from part 2 with constant sequences $a$ and $b$. | Constant sequences converge to their value |

$\blacksquare$

Strict inequalities are *not* preserved: $\frac1n > 0$ for all $n$, yet $\lim \frac1n = 0$.

```{prf:theorem} Squeeze Theorem
:label: thm-squeeze
If $x_n \le y_n \le z_n$ for all $n$, and $\lim x_n = \lim z_n = w$, then $(y_n)$ converges and $\lim y_n = w$.
```

*Proof.* Given $\varepsilon > 0$, choose $K$ so that $|x_n - w| < \varepsilon$ and $|z_n - w| < \varepsilon$ for $n \ge K$. Then $-\varepsilon < x_n - w \le y_n - w \le z_n - w < \varepsilon$. $\blacksquare$

Note that the Squeeze Theorem *proves* that $(y_n)$ converges. {prf:ref}`thm-limit-order` only compares limits already known to exist.

```{prf:example} $\frac{\sin n}{n} \to 0$
:label: ex-sin-over-n
Since $-1 \le \sin n \le 1$, we have $-\frac1n \le \frac{\sin n}{n} \le \frac1n$, and both bounds tend to $0$.
```

## 3.2.5 The ratio test for sequences

```{prf:theorem} Ratio test
:label: thm-ratio-seq
Let $(x_n)$ be a sequence of positive numbers such that $L := \lim \dfrac{x_{n+1}}{x_n}$ exists. If $L < 1$, then $x_n \to 0$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Choose $r$ with $L < r < 1$, and let $\varepsilon := r - L > 0$. | Density of $\R$ |
| 2 | There is $K$ with $\frac{x_{n+1}}{x_n} < L + \varepsilon = r$ for $n \ge K$. | Definition of limit |
| 3 | For $n \ge K$: $0 < x_{n+1} < r x_n$, so $0 < x_n < r^{n-K} x_K = \frac{x_K}{r^K}\, r^n$. | Induction on $n$ from Step 2 |
| 4 | $r^n \to 0$, so $x_n \to 0$. | {prf:ref}`ex-geometric-seq` and {prf:ref}`thm-compare-null` |

$\blacksquare$

```{prf:example} Exponentials beat powers
:label: ex-n5-over-2n
For $x_n = \dfrac{n^5}{2^n}$, $\dfrac{x_{n+1}}{x_n} = \dfrac{1}{2}\left(1 + \dfrac1n\right)^5 \to \dfrac12 < 1$. So $\dfrac{n^5}{2^n} \to 0$, even though the terms first rise (to about $131.3$ at $n = 7$) before falling.
```

If $L > 1$, the sequence is unbounded (Exercise 13). If $L = 1$, the test gives no information: $\frac1n$ and $n$ and the constant $1$ all have ratio limit $1$.

## 3.2.6 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Splitting limits that do not exist.** $\lim (x_n + y_n) = \lim x_n + \lim y_n$ needs both limits on the right to exist. With $x_n = n$ and $y_n = -n$, the left side is $0$ and the right side is meaningless.

**Dividing by a limit of $0$.** Part 3 of {prf:ref}`thm-limit-algebra` needs $\lim y_n \neq 0$. Limits like $\frac{1/n}{1/n^2}$ must be simplified first.

**Assuming strict inequalities survive.** From $x_n < y_n$ for all $n$ you can only conclude $\lim x_n \le \lim y_n$.

**Using the Squeeze Theorem with different limits.** If the lower and upper sequences have different limits, nothing follows about the middle one.

**Using the ratio test when $L = 1$.** The test says nothing in that case.
```

## 3.2.7 Quick Check

1. Find $\lim \dfrac{5n^3 - n}{2n^3 + 7}$.
2. Find $\lim \dfrac{(-1)^n}{n^2 + 1}$, and say which theorem you used.
3. Does $\lim \dfrac{n!}{n^n}$ exist? *(Use the ratio test.)*
4. If $x_n \to 3$, what is $\lim \dfrac{x_n^2 - 1}{x_n + 1}$?

````{admonition} Answers to Quick Checks
:class: dropdown
1. $\frac52$.
2. $0$, by the Squeeze Theorem with $\pm\frac{1}{n^2 + 1}$.
3. $\frac{x_{n+1}}{x_n} = \left(\frac{n}{n+1}\right)^n = \left(1 + \frac1n\right)^{-n} \to \frac1e < 1$, so the limit is $0$. (The limit $e$ is proved in Section 3.3.)
4. Eventually $x_n \neq -1$, and the limit is $\frac{9 - 1}{3 + 1} = 2$.
````

## 3.2.8 Now do it in Python

```python
from fractions import Fraction as F
import pandas as pd

# 1. Algebra of limits on x_n = (2n^2 + 3n)/(n^2 + 1) -> 2 and y_n = (n + 1)/n -> 1
x = lambda n: F(2 * n * n + 3 * n, n * n + 1)
y = lambda n: F(n + 1, n)
for n in [10, 100, 10000]:
    print(f"n = {n}: x_n = {float(x(n)):.6f}, y_n = {float(y(n)):.6f}, x_n*y_n = {float(x(n) * y(n)):.6f}, x_n/y_n = {float(x(n) / y(n)):.6f}")

# 2. Squeeze: |sin(n)/n| <= 1/n
import math
worst = max(range(1, 100001), key=lambda n: abs(math.sin(n)))
print(f"largest |sin n| for n <= 100000: n = {worst}, |sin n| = {abs(math.sin(worst)):.15f}, 1 - |sin n| = {1 - abs(math.sin(worst)):.2e}")
print("|sin n / n| at n = 10, 1000, 100000:", [round(abs(math.sin(n) / n), 8) for n in (10, 1000, 100000)])

# 3. Ratio test: x_n = n^5 / 2^n, ratio (1 + 1/n)^5 / 2 -> 1/2
r = lambda n: (1 + 1 / n) ** 5 / 2
first_below = next(n for n in range(1, 1000) if r(n) < 0.75)
print("least n with ratio x_(n+1)/x_n < 0.75:", first_below, "| x_n at n = 10, 50, 100:",
      [float(F(n**5, 2**n)) for n in (10, 50, 100)])
peak = max(range(1, 100), key=lambda n: F(n**5, 2**n))
print("largest term of n^5/2^n occurs at n =", peak, "value", float(F(peak**5, 2**peak)))

# 4. Data: deaths = births * rate / 1000 (limit of a product, finite version)
d = pd.read_excel("data/cdc_wonder_infant_national_by_year_2007_2024.xlsx", sheet_name="national_by_year")
d["exact_rate"] = 1000 * d.Deaths / d.Births
d["ratio_deaths"] = d.Deaths / d.Deaths.shift(1)
d["ratio_births"] = d.Births / d.Births.shift(1)
d["ratio_rate"] = d.exact_rate / d.exact_rate.shift(1)
d["check"] = (d.ratio_deaths - d.ratio_births * d.ratio_rate).abs()
print(d[["Year", "Deaths", "Births", "exact_rate", "ratio_deaths", "ratio_births", "ratio_rate"]].round(4).tail(6).to_string(index=False))
print("max |deaths ratio - births ratio * rate ratio| =", float(d.check.max()))
print("mean of the 17 year-over-year death ratios:", round(float(d.ratio_deaths.mean()), 5),
      "| deaths 2024 / deaths 2007:", round(float(d.Deaths.iloc[-1] / d.Deaths.iloc[0]), 5))
```

Output:

```text
n = 10: x_n = 2.277228, y_n = 1.100000, x_n*y_n = 2.504950, x_n/y_n = 2.070207
n = 100: x_n = 2.029797, y_n = 1.010000, x_n*y_n = 2.050095, x_n/y_n = 2.009700
n = 10000: x_n = 2.000300, y_n = 1.000100, x_n*y_n = 2.000500, x_n/y_n = 2.000100
largest |sin n| for n <= 100000: n = 52174, |sin n| = 0.999999999984834, 1 - |sin n| = 1.52e-11
|sin n / n| at n = 10, 1000, 100000: [0.05440211, 0.00082688, 3.6e-07]
least n with ratio x_(n+1)/x_n < 0.75: 12 | x_n at n = 10, 50, 100: [97.65625, 2.7755575615628914e-07, 7.888609052210118e-21]
largest term of n^5/2^n occurs at n = 7 value 131.3046875
 Year  Deaths  Births  exact_rate  ratio_deaths  ratio_births  ratio_rate
 2019   20927 3747540      5.5842        0.9734        0.9884      0.9849
 2020   19578 3613647      5.4178        0.9355        0.9643      0.9702
 2021   19928 3664292      5.4384        1.0179        1.0140      1.0038
 2022   20577 3667758      5.6102        1.0326        1.0009      1.0316
 2023   20162 3596017      5.6068        0.9798        0.9804      0.9994
 2024   20048 3628934      5.5245        0.9943        1.0092      0.9853
max |deaths ratio - births ratio * rate ratio| = 2.220446049250313e-16
mean of the 17 year-over-year death ratios: 0.97859 | deaths 2024 / deaths 2007: 0.68768
```

**Reading the output.**

- The values of $x_n y_n$ and $x_n / y_n$ approach $2 \cdot 1$ and $2 / 1$, as {prf:ref}`thm-limit-algebra` says. Exact `Fraction` arithmetic avoids rounding errors in the terms.
- Among $n \le 100{,}000$, the largest $|\sin n|$ is within $2 \times 10^{-11}$ of $1$, at $n = 52{,}174$. The bound $|\sin n| \le 1$ in {prf:ref}`ex-sin-over-n` is essentially sharp, and the squeeze still forces $\frac{\sin n}{n} \to 0$.
- For $\frac{n^5}{2^n}$, the ratio of successive terms first drops below $0.75$ at $n = 12$. The largest term is at $n = 7$, after which the terms decrease toward $0$, reaching about $7.9 \times 10^{-21}$ at $n = 100$.
- For the CDC data, the year-over-year factor for deaths equals the factor for births times the factor for the rate, up to floating-point error ($2.2 \times 10^{-16}$). This is the finite identity behind the product rule. Deaths fell by about $31\%$ from 2007 to 2024 (factor $0.688$).

```{admonition} Data Science Connection
:class: tip
**Decomposing change.** Changes in a count can be split into changes in the population and changes in the rate, because $\text{count} = \text{population} \times \text{rate}$. The product rule for limits says this decomposition also holds in the long run: if births and rates settle down, deaths settle down to the product.

**Exponentials beat polynomials.** {prf:ref}`ex-n5-over-2n` is why algorithms with running time $n^5$ are eventually far faster than those with running time $2^n$, even if the exponential one wins for small inputs.
```

```{admonition} Looking Ahead
:class: seealso
The limit theorems need the limits to exist. Section 3.3 gives the first general way to prove that a limit exists without knowing its value in advance: monotone and bounded sequences converge.
```

## 3.2.9 Exercises

### Quick Check

1. Find $\lim \dfrac{\sqrt n}{n + 1}$.
2. Find $\lim \left(\sqrt{n + 1} - \sqrt n\right)$. *(Multiply by $\frac{\sqrt{n+1} + \sqrt n}{\sqrt{n+1} + \sqrt n}$.)*

````{admonition} Answers
:class: dropdown
1. $\frac{\sqrt n}{n+1} \le \frac{\sqrt n}{n} = \frac{1}{\sqrt n} \to 0$, so the limit is $0$. 2. $\sqrt{n+1} - \sqrt n = \frac{1}{\sqrt{n+1} + \sqrt n} \le \frac{1}{2\sqrt n} \to 0$.
````

### Basic Practice

3. Find the limits: (a) $\dfrac{3n^2 + 2}{n^2 - 5n + 1}$ (for $n \ge 5$); (b) $\dfrac{n + (-1)^n}{n}$; (c) $\dfrac{2^n + 3^n}{3^n}$.
4. Prove: if $x_n \to x$ and $x_n \ge 0$, then $\sqrt{x_n} \to \sqrt x$.
5. Give an example of divergent $(x_n)$ and $(y_n)$ whose sum converges, and whose product converges.
6. Use the ratio test to show $\dfrac{n^{10}}{(1.01)^n} \to 0$.

````{admonition} Solution to Exercise 4
:class: dropdown
If $x = 0$: given $\varepsilon > 0$, choose $K$ with $x_n < \varepsilon^2$ for $n \ge K$; then $\sqrt{x_n} < \varepsilon$. If $x > 0$: $\left|\sqrt{x_n} - \sqrt x\right| = \dfrac{|x_n - x|}{\sqrt{x_n} + \sqrt x} \le \dfrac{1}{\sqrt x}|x_n - x|$, so {prf:ref}`thm-compare-null` applies.
````

### Intermediate Practice

7. Prove that if $(x_n)$ is bounded and $y_n \to 0$, then $x_n y_n \to 0$.
8. Prove that if $x_n \to x > 0$, then $x_n^{1/k} \to x^{1/k}$ for each $k \in \N$.
9. Complete the proof of part 3 of {prf:ref}`thm-limit-algebra`.
10. Let $a, b > 0$. Find $\lim \left(a^n + b^n\right)^{1/n}$. *(Squeeze it.)*

### Valid or invalid argument?

11. *"Claim: $\lim \left(\frac1n\right)^{1/n}$ does not exist. Proof: the base tends to $0$ and the exponent tends to $0$, and $0^0$ is undefined."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The limit theorems do not cover $x_n^{y_n}$ when the result would be "$0^0$," so they give no conclusion either way. In fact $\left(\frac1n\right)^{1/n} = \frac{1}{n^{1/n}} \to 1$ by Section 3.1, Exercise 8. "Undefined form" means "this method does not decide it," not "the limit does not exist."
````

### Counterexample hunt

12. Find sequences with $x_n < y_n$ for all $n$, both convergent, and $\lim x_n = \lim y_n$.

### Is it true?

13. Decide, and prove or disprove: (a) if $x_n > 0$ and $\frac{x_{n+1}}{x_n} \to L > 1$, then $(x_n)$ is unbounded; (b) if $x_n y_n \to 0$, then $x_n \to 0$ or $y_n \to 0$; (c) if $x_n \to x$ and $(y_n)$ is bounded, then $(x_n y_n)$ converges.

### Python Practice

14. Using the CDC sheet, compute the year-over-year factors for births, deaths and the rate. Find the years when deaths rose while the rate fell, or the reverse. Explain using the product identity.
15. Plot $\frac{n^5}{2^n}$ for $1 \le n \le 60$ on a log scale. Where does the ratio test's bound $x_n \le \frac{x_K}{r^K} r^n$ (with $r = 0.75$, $K = 12$) become a good approximation?

### Challenge

16. Let $x_1 > 0$ and $x_{n+1} := \frac{x_n}{1 + x_n}$. Prove $x_n \to 0$, and find $\lim n x_n$.
17. Prove that if $x_n \to x$ and $x_n > 0$, $x > 0$, then $\frac{x_{n+1}}{x_n} \to 1$. Explain why this means the ratio test can only prove convergence to $0$.

## 3.2.10 Say it out loud

```{admonition} Say it out loud
:class: note
Explain why "the limit of a product is the product of the limits" needs the two limits to exist, using the example $x_n = n$, $y_n = \frac1n$. Then explain, in a sentence a policy audience would understand, how the number of infant deaths can rise in a year when the infant mortality rate falls.
```

## 3.2.11 Summary

Convergent sequences are bounded, so unbounded sequences diverge. If $x_n \to x$ and $y_n \to y$, then sums, differences, constant multiples and products converge to the corresponding combination, and quotients do too when $y \neq 0$. Weak inequalities between terms pass to limits, but strict ones may become equalities. The Squeeze Theorem proves convergence of a sequence trapped between two sequences with a common limit. The ratio test shows $x_n \to 0$ when $\frac{x_{n+1}}{x_n} \to L < 1$; it is silent when $L = 1$. In data, a count is a population times a rate, and its changes decompose as products.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §3.2, "Limit Theorems," pp. 63–70 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.3, "Limits" (Squeeze Theorem 2.3.6), pp. 37–42, and §2.4, "Basic Properties of Limits," pp. 42–46 {cite}`davidson_donsig_2002`.
