# 4.2 · Limit Theorems

<!--PHOTO-->
```{figure} figures/photo_0402.jpg
:alt: Piedmont Park lake with the Atlanta skyline behind the trees
:width: 53%
:align: center

Photo: public domain, via Wikimedia Commons.
```
<!--/PHOTO-->





The limit theorems for sequences (Section 3.2) have direct analogues for functions, and the sequential criterion of Section 4.1 lets us prove most of them in one line each. With them, limits of polynomials, rational functions and combinations of known limits follow without new $\varepsilon$–$\delta$ work. The Squeeze Theorem handles the important trigonometric limit $\lim_{x \to 0} \frac{\sin x}{x} = 1$.

## 4.2.0 Objectives

**You will understand**

- what it means for a function to be bounded on a neighbourhood of a point, and why a function with a limit at $c$ is bounded near $c$;
- how the algebra of limits for functions follows from the sequence version;
- why weak inequalities pass to limits and why the Squeeze Theorem proves existence.

**You will be able to**

- compute limits of polynomials and rational functions, including cases that need cancellation first;
- apply the Squeeze Theorem to products such as $x \sin\frac1x$ and to $\frac{\sin x}{x}$;
- prove that a limit is positive near $c$ if $L > 0$;
- fit a continuous seasonal model to NOAA daily data in Python and use it where the discrete data cannot answer limit questions.

## 4.2.1 Motivation: a continuous model for daily data

In Section 4.1 the stored daily temperatures had no limits at all, because their domain had no cluster points. A standard remedy in data science is to fit a continuous model. For Atlanta's daily maxima, 2015–2024, the model

$$
M(x) = a + b\cos(\omega x) + d\sin(\omega x), \qquad \omega = \frac{2\pi}{365.25},
$$

fitted by least squares, has a mean of about $23.6^\circ$C, a seasonal amplitude of about $9.6^\circ$C, and a peak in mid-July {cite}`ghcnd_v3`. $M$ is defined for every real $x$, so $\lim_{x \to c} M(x)$ makes sense at every $c$, including half-days. Why does that limit equal $M(c)$? Because $M$ is built from constants, $\cos$ and $\sin$ by sums and products, and the limit theorems say limits pass through sums and products.

## 4.2.2 Boundedness near a limit

```{prf:definition} Bounded on a neighbourhood
:label: def-bounded-nbhd
Let $f : A \to \R$ and let $c$ be a cluster point of $A$. $f$ is **bounded on a neighbourhood of $c$** if there are $\delta > 0$ and $M > 0$ with $|f(x)| \le M$ for all $x \in A \cap V_\delta(c)$.
```

```{prf:theorem} Limits imply local boundedness
:label: thm-limit-local-bounded
If $\lim_{x \to c} f(x) = L$, then $f$ is bounded on some neighbourhood of $c$.
```

*Proof.* With $\varepsilon = 1$ there is $\delta$ such that $|f(x)| < |L| + 1$ for $x \in A$, $0 < |x - c| < \delta$. Let $M := |L| + 1$ if $c \notin A$, and $M := \max\{|f(c)|, |L| + 1\}$ if $c \in A$. $\blacksquare$

## 4.2.3 The algebra of limits

```{prf:theorem} Limits of combinations
:label: thm-function-limit-algebra
Let $c$ be a cluster point of $A$, $f, g : A \to \R$, $\lim_{x \to c} f(x) = L$ and $\lim_{x \to c} g(x) = M$, and $b \in \R$. Then

1. $\lim_{x \to c}(f \pm g)(x) = L \pm M$ and $\lim_{x \to c} (bf)(x) = bL$;
2. $\lim_{x \to c} (fg)(x) = LM$;
3. if $M \neq 0$ and $g(x) \neq 0$ for $x \in A$, then $\lim_{x \to c} \dfrac{f(x)}{g(x)} = \dfrac{L}{M}$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $(x_n)$ be any sequence in $A$ with $x_n \neq c$, $x_n \to c$. | Setup for the sequential criterion |
| 2 | $f(x_n) \to L$ and $g(x_n) \to M$. | {prf:ref}`thm-sequential-criterion` ($\Rightarrow$) |
| 3 | $f(x_n) g(x_n) \to LM$, and similarly for the other combinations. | {prf:ref}`thm-limit-algebra` |
| 4 | Since $(x_n)$ was arbitrary, $\lim_{x \to c} (fg)(x) = LM$. | {prf:ref}`thm-sequential-criterion` ($\Leftarrow$) |

$\blacksquare$

```{prf:example} Polynomials and rational functions
:label: ex-poly-limit
Since $\lim_{x \to c} x = c$ and constants have constant limits, part 2 and induction give $\lim_{x \to c} x^k = c^k$. Then part 1 gives $\lim_{x \to c} p(x) = p(c)$ for every polynomial $p$. For a rational function $\frac{p}{q}$ with $q(c) \neq 0$, part 3 gives $\lim_{x \to c} \frac{p(x)}{q(x)} = \frac{p(c)}{q(c)}$.
```

```{prf:example} Cancel first
:label: ex-cancel-first
$\lim_{x \to 2} \dfrac{x^2 - 4}{x - 2}$: part 3 does not apply, since the denominator tends to $0$. For $x \neq 2$, $\dfrac{x^2 - 4}{x - 2} = x + 2$, and the limit ignores $x = 2$. So the limit is $4$.
```

## 4.2.4 Limits and inequalities

```{prf:theorem} Order and limits
:label: thm-function-limit-order
Let $c$ be a cluster point of $A$ and $f : A \to \R$ with $\lim_{x \to c} f(x) = L$.

1. If $a \le f(x) \le b$ for all $x \in A$ with $x \neq c$, then $a \le L \le b$.
2. If $L > 0$, there is a neighbourhood $V_\delta(c)$ with $f(x) > 0$ for all $x \in A \cap V_\delta(c)$, $x \neq c$.
```

*Proof.* Part 1 follows from {prf:ref}`thm-limit-order` and the sequential criterion. For part 2, take $\varepsilon := \frac{L}{2}$: then $f(x) > L - \frac{L}{2} = \frac{L}{2} > 0$ for $0 < |x - c| < \delta$. $\blacksquare$

```{prf:theorem} Squeeze Theorem for functions
:label: thm-function-squeeze
Let $c$ be a cluster point of $A$ and $f, g, h : A \to \R$ with $f(x) \le g(x) \le h(x)$ for all $x \in A$, $x \neq c$. If $\lim_{x \to c} f(x) = L = \lim_{x \to c} h(x)$, then $\lim_{x \to c} g(x) = L$.
```

This follows from the Squeeze Theorem for sequences ({prf:ref}`thm-squeeze`) and the sequential criterion.

```{prf:example} Two trigonometric limits
:label: ex-sin-x-over-x
1. $\lim_{x \to 0} x \sin\frac1x = 0$, since $-|x| \le x \sin\frac1x \le |x|$.
2. $\lim_{x \to 0} \dfrac{\sin x}{x} = 1$. For $0 < |x| < \frac{\pi}{2}$, comparing areas in the unit circle (a triangle, a sector and a larger triangle) gives $\cos x \le \dfrac{\sin x}{x} \le 1$. Since $\cos x \to 1$ as $x \to 0$, the Squeeze Theorem applies.
```

The inequality $\cos x \le \frac{\sin x}{x} \le 1$ uses facts about $\sin$ and $\cos$ from calculus (their geometric definition and $\lim_{x \to 0} \cos x = 1$). A fully rigorous treatment defines the trigonometric functions by power series, which is beyond this course.

## 4.2.5 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Splitting a limit that does not exist.** $\lim_{x \to 0} x \sin\frac1x \neq \left(\lim_{x \to 0} x\right)\left(\lim_{x \to 0} \sin\frac1x\right)$, because the second limit does not exist. Use the Squeeze Theorem instead.

**Applying the quotient rule when $M = 0$.** "$\frac{0}{0}$" means the theorem does not apply. Simplify first, as in {prf:ref}`ex-cancel-first`.

**Assuming the limit equals the value.** $\lim_{x \to c} p(x) = p(c)$ is a theorem for polynomials, not a rule for every function.

**Strict inequalities.** $f(x) > 0$ near $c$ gives only $L \ge 0$. For example, $x^2 > 0$ for $x \neq 0$, but $\lim_{x \to 0} x^2 = 0$.
```

## 4.2.6 Quick Check

1. Find $\lim_{x \to 1} \dfrac{x^3 + 2x}{x^2 + 1}$.
2. Find $\lim_{x \to 3} \dfrac{x^2 - 9}{x^2 - 3x}$.
3. Find $\lim_{x \to 0} \dfrac{\sin 3x}{x}$.
4. Find $\lim_{x \to 0} x^2 \cos\frac{1}{x^2}$.

````{admonition} Answers to Quick Checks
:class: dropdown
1. $\frac{3}{2}$.
2. For $x \ne 3$, $\frac{(x-3)(x+3)}{x(x-3)} = \frac{x+3}{x}$, so the limit is $2$.
3. $3 \cdot \frac{\sin 3x}{3x} \to 3$.
4. $0$, by squeezing between $\pm x^2$.
````

## 4.2.7 Now do it in Python

```python
import math
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
t = np.arange(1, len(d) + 1, dtype=float)                 # day number, 1 = 2015-01-01
w = 2 * math.pi / 365.25
X = np.column_stack([np.ones_like(t), np.cos(w * t), np.sin(w * t)])
coef, *_ = np.linalg.lstsq(X, d.TMAX_C.to_numpy(), rcond=None)
a, b, c2 = (float(v) for v in coef)
amp, peak_day = math.hypot(b, c2), (math.atan2(c2, b) / w) % 365.25
print(f"model M(x) = {a:.3f} {b:+.3f} cos(wx) {c2:+.3f} sin(wx), w = 2 pi / 365.25")
print(f"mean {a:.2f} C, amplitude {amp:.2f} C, peak at day {peak_day:.1f} of the cycle (day 1 = Jan 1)")
M = lambda x: a + b * math.cos(w * x) + c2 * math.sin(w * x)
resid = d.TMAX_C.to_numpy() - X @ coef
print(f"residual standard deviation {resid.std():.2f} C, largest |residual| {np.abs(resid).max():.1f} C")

# Sequential criterion at c = 200.5 (between two days): x_n = c + 1/n -> c gives M(x_n) -> M(c)
cpt = 200.5
for n in [1, 10, 1000, 10**6]:
    print(f"n = {n}: M(c + 1/n) = {M(cpt + 1 / n):.6f}, |M(c + 1/n) - M(c)| = {abs(M(cpt + 1 / n) - M(cpt)):.2e}")

# Squeeze: sin(x)/x -> 1 and x sin(1/x) -> 0 as x -> 0
for x in [0.1, 0.01, 0.001]:
    print(f"x = {x}: cos x = {math.cos(x):.8f} <= sin(x)/x = {math.sin(x) / x:.8f} <= 1 ; |x sin(1/x)| = {abs(x * math.sin(1 / x)):.2e} <= |x|")

# No limit: sgn(x) along x_n = 1/n and y_n = -1/n; sin(1/x) along two sequences
print("sgn(1/n) -> 1, sgn(-1/n) -> -1")
xs = [1 / (math.pi / 2 + 2 * math.pi * k) for k in (1, 10, 1000)]
ys = [1 / (math.pi * k) for k in (1, 10, 1000)]
print("sin(1/x_n) for x_n = 1/(pi/2 + 2 pi n):", [round(math.sin(1 / x), 6) for x in xs], "| sin(1/y_n) for y_n = 1/(n pi):", [round(math.sin(1 / y), 6) + 0.0 for y in ys])
```

Output:

```text
model M(x) = 23.621 -9.215 cos(wx) -2.690 sin(wx), w = 2 pi / 365.25
mean 23.62 C, amplitude 9.60 C, peak at day 199.1 of the cycle (day 1 = Jan 1)
residual standard deviation 4.15 C, largest |residual| 17.7 C
n = 1: M(c + 1/n) = 33.213266, |M(c + 1/n) - M(c)| = 5.30e-03
n = 10: M(c + 1/n) = 33.218165, |M(c + 1/n) - M(c)| = 4.02e-04
n = 1000: M(c + 1/n) = 33.218564, |M(c + 1/n) - M(c)| = 3.88e-06
n = 1000000: M(c + 1/n) = 33.218568, |M(c + 1/n) - M(c)| = 3.88e-09
x = 0.1: cos x = 0.99500417 <= sin(x)/x = 0.99833417 <= 1 ; |x sin(1/x)| = 5.44e-02 <= |x|
x = 0.01: cos x = 0.99995000 <= sin(x)/x = 0.99998333 <= 1 ; |x sin(1/x)| = 5.06e-03 <= |x|
x = 0.001: cos x = 0.99999950 <= sin(x)/x = 0.99999983 <= 1 ; |x sin(1/x)| = 8.27e-04 <= |x|
sgn(1/n) -> 1, sgn(-1/n) -> -1
sin(1/x_n) for x_n = 1/(pi/2 + 2 pi n): [1.0, 1.0, 1.0] | sin(1/y_n) for y_n = 1/(n pi): [0.0, 0.0, 0.0]
```

**Reading the output.**

- The least-squares fit gives $M(x) = 23.621 - 9.215\cos(\omega x) - 2.690\sin(\omega x)$: a mean of $23.6^\circ$C, an amplitude of $9.6^\circ$C, and a peak about 199 days into the yearly cycle (mid-July, counting day 1 as January 1). The model is defined at every real $x$.
- The model is a summary, not the data: the residuals have a standard deviation of $4.15^\circ$C and reach $17.7^\circ$C on some days. Limits of $M$ say nothing about how a particular day deviates from the seasonal curve.
- At the half-day $c = 200.5$, the values $M(c + \frac1n)$ approach $M(c)$, with the gap shrinking roughly in proportion to $\frac1n$. This is one sequence; {prf:ref}`thm-function-limit-algebra` guarantees the same for every sequence, because $M$ is built from $\cos$, $\sin$ and constants by sums and products.
- The numbers confirm $\cos x \le \frac{\sin x}{x} \le 1$ and $|x \sin\frac1x| \le |x|$ at the sampled points. The sequences for $\sin\frac1x$ give the constant values $1$ and $0$, so that limit does not exist ({prf:ref}`ex-no-limit`).

```{admonition} Data Science Connection
:class: tip
**Models make limits meaningful.** A fitted curve (seasonal model, spline, regression) is a function on an interval, so limits, continuity and later derivatives apply to it. Report the fit quality alongside the model: the residual spread here ($4.15^\circ$C) is large compared with day-to-day questions.

**Building blocks.** Most models used in practice are built from a few basic functions by sums, products, quotients and compositions. The limit theorems (and in Chapter 5, continuity theorems) are why such models behave predictably, except where a denominator vanishes.
```

```{admonition} Looking Ahead
:class: seealso
Section 4.3 handles limits from one side, limits that are infinite, and limits as $x \to \pm\infty$. In Chapter 5, "$\lim_{x \to c} f(x) = f(c)$" becomes the definition of continuity, and this section's theorems become the statement that sums, products and quotients of continuous functions are continuous.
```

## 4.2.8 Exercises

### Quick Check

1. Find $\lim_{x \to 4} \dfrac{\sqrt x - 2}{x - 4}$.
2. Find $\lim_{x \to 0} \dfrac{1 - \cos x}{x}$. *(Multiply by $1 + \cos x$.)*

````{admonition} Answers
:class: dropdown
1. $\frac{\sqrt x - 2}{x - 4} = \frac{1}{\sqrt x + 2} \to \frac14$. 2. $\frac{1 - \cos x}{x} = \frac{\sin x}{x} \cdot \frac{\sin x}{1 + \cos x} \to 1 \cdot 0 = 0$.
````

### Basic Practice

3. Find the limits: (a) $\lim_{x \to 2} \frac{x^2 + 1}{x - 1}$; (b) $\lim_{x \to 1} \frac{x^3 - 1}{x - 1}$; (c) $\lim_{x \to 0} \frac{(1 + x)^2 - 1}{x}$.
4. Prove that if $\lim_{x \to c} f(x) = L$ and $L < 0$, then $f(x) < 0$ for $x \neq c$ near $c$.
5. Show that $\lim_{x \to 0} \frac{\tan x}{x} = 1$.
6. Give an example of $f, g$ with no limits at $c$ such that $f + g$ and $fg$ both have limits at $c$.

````{admonition} Solution to Exercise 6
:class: dropdown
Take $f = \operatorname{sgn}$ and $g = -\operatorname{sgn}$ at $c = 0$. Then $f + g = 0$ and $fg = -1$ for $x \neq 0$, so both limits exist, while neither $f$ nor $g$ has a limit at $0$.
````

### Intermediate Practice

7. Prove {prf:ref}`thm-function-squeeze` directly from the $\varepsilon$–$\delta$ definition.
8. Let $f$ be bounded near $c$ and $\lim_{x \to c} g(x) = 0$. Prove $\lim_{x \to c} f(x) g(x) = 0$.
9. Prove that $\lim_{x \to c} \sqrt{f(x)} = \sqrt L$ if $f(x) \ge 0$ and $\lim_{x \to c} f(x) = L$.
10. Let $c > 0$. Use the identity $\sin x - \sin c = 2 \sin\frac{x - c}{2} \cos\frac{x + c}{2}$ and $|\sin t| \le |t|$ to prove $\lim_{x \to c} \sin x = \sin c$.

### Valid or invalid argument?

11. *"$\lim_{x \to 0} \frac{x}{x} = \frac{\lim_{x \to 0} x}{\lim_{x \to 0} x} = \frac00$, which is undefined, so the limit does not exist."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The quotient rule requires a nonzero limit in the denominator, so it does not apply; it says nothing either way. For $x \neq 0$, $\frac{x}{x} = 1$, so the limit is $1$.
````

### Counterexample hunt

12. Find $f$ with $f(x) > 0$ for all $x \neq 0$ and $\lim_{x \to 0} f(x) = 0$, and $g$ with $g(x) < 1$ for all $x$ but $\lim_{x \to 0} g(x) = 1$.

### Is it true?

13. Decide, and prove or disprove: (a) if $\lim_{x \to c} (f + g)(x)$ and $\lim_{x \to c} f(x)$ exist, then $\lim_{x \to c} g(x)$ exists; (b) if $\lim_{x \to c} (fg)(x)$ and $\lim_{x \to c} f(x)$ exist, then $\lim_{x \to c} g(x)$ exists; (c) if $\lim_{x \to c} |f(x)| = 0$, then $\lim_{x \to c} f(x) = 0$.

### Python Practice

14. Add a second harmonic $\cos(2\omega x)$, $\sin(2\omega x)$ to the seasonal model. Report how much the residual standard deviation changes. Is the new model still covered by {prf:ref}`thm-function-limit-algebra`?
15. Fit the seasonal model to `TMIN_C` instead. Compare mean, amplitude and peak day with the TMAX model, and interpret the difference.

### Challenge

16. Let $f : \R \to \R$ satisfy $f(x + y) = f(x) + f(y)$ for all $x, y$. Show that if $\lim_{x \to 0} f(x) = 0$, then $\lim_{x \to c} f(x) = f(c)$ for every $c$.
17. Prove that $\lim_{x \to 0} \frac{\sin x - x}{x^3}$ exists if you are given the inequalities $x - \frac{x^3}{6} \le \sin x \le x - \frac{x^3}{6} + \frac{x^5}{120}$ for $x \ge 0$. Find the limit.

## 4.2.9 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate how the sequential criterion lets you "borrow" every limit theorem for sequences and use it for functions. Then explain why the seasonal temperature model has a limit at every time $c$, while the table of daily readings does not, and what is lost when you replace the table by the model.
```

## 4.2.10 Summary

A function with a limit at $c$ is bounded on a neighbourhood of $c$. Limits of functions respect sums, differences, multiples, products, and quotients with nonzero denominator limits; the proofs pass through the sequential criterion and the sequence theorems. Polynomials and rational functions (where the denominator is nonzero) have limits equal to their values. Weak inequalities pass to limits, a positive limit makes the function positive nearby, and the Squeeze Theorem gives $x\sin\frac1x \to 0$ and $\frac{\sin x}{x} \to 1$. A fitted continuous model turns discrete data into a function where limits are meaningful, at the cost of residual error.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §4.2, "Limit Theorems," pp. 111–116 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §5.1, "Limits and Continuity," pp. 108–114, and §5.3, "Properties of Continuous Functions," pp. 120–124 {cite}`davidson_donsig_2002`.
