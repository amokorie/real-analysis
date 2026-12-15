# 5.2 · Combinations of Continuous Functions

<!--PHOTO-->
```{figure} figures/photo_0502.jpg
:alt: A window air-conditioning unit
:width: 59%
:align: center

Photo: Infrogmation of New Orleans, CC BY-SA 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Most models are assembled from simple pieces: constants, powers, exponentials, sines, absolute values, maxima. This section proves that continuity survives the ways pieces are assembled: sums, products, quotients, and composition. Once these rules are in place, the continuity of a complicated model follows from the continuity of its parts, with no new $\varepsilon$–$\delta$ work.

## 5.2.0 Objectives

**You will understand**

- why sums, differences, products and quotients of continuous functions are continuous (with a nonzero denominator);
- why compositions of continuous functions are continuous, and how that covers $|f|$, $\sqrt f$, $\max(f, g)$ and $\min(f, g)$;
- that continuity can survive operations that destroy smoothness, such as taking a positive part.

**You will be able to**

- prove continuity of functions built from known continuous functions by naming the rule used at each step;
- prove the composition theorem with $\varepsilon$–$\delta$;
- write $\max(f, g)$ and $\min(f, g)$ using absolute values;
- build cooling and heating degree days from a continuous seasonal model in Python, and explain why the model total differs from the data total.

## 5.2.1 Motivation: degree days

Energy analysts measure how much cooling a building needs with **cooling degree days**: for each day, the amount by which the mean temperature exceeds a base of $65^\circ$F ($18.33^\circ$C), or $0$ if it does not. As a function of temperature $T$, this is $\operatorname{cdd}(T) = \max\{T - 18.33, 0\}$. If $M(x)$ is a continuous model of the daily mean temperature, then $\operatorname{cdd}(M(x))$ is the model's degree-day curve. Is it continuous? It has a corner where $M(x) = 18.33$, but no jump. The composition theorem in this section proves it is continuous, so it can be integrated, maximized and analysed like any other continuous function.

## 5.2.2 Algebraic combinations

```{prf:theorem} Combinations of continuous functions
:label: thm-continuity-algebra
Let $f, g : A \to \R$ be continuous at $c \in A$, and $b \in \R$. Then

1. $f + g$, $f - g$, $fg$ and $bf$ are continuous at $c$;
2. if $h : A \to \R$ is continuous at $c$ and $h(x) \neq 0$ for all $x \in A$, then $\frac{f}{h}$ is continuous at $c$.
```

*Proof.* If $c$ is isolated in $A$, every function is continuous at $c$. Otherwise $c$ is a cluster point, $\lim_{x \to c} f(x) = f(c)$ and $\lim_{x \to c} g(x) = g(c)$, and {prf:ref}`thm-function-limit-algebra` gives, for example, $\lim_{x \to c} (fg)(x) = f(c) g(c) = (fg)(c)$. $\blacksquare$

As a consequence, every polynomial is continuous on $\R$, every rational function is continuous on its domain, and the seasonal model $M(x) = a + b \cos(\omega x) + d \sin(\omega x)$ of Section 4.2 is continuous on $\R$.

## 5.2.3 Composition

```{prf:theorem} Composition of continuous functions
:label: thm-composition
Let $f : A \to \R$ and $g : B \to \R$ with $f(A) \subseteq B$. If $f$ is continuous at $c \in A$ and $g$ is continuous at $b := f(c)$, then $g \circ f$ is continuous at $c$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Let $\varepsilon > 0$. There is $\eta > 0$ with $|g(y) - g(b)| < \varepsilon$ for $y \in B$, $|y - b| < \eta$. | $g$ continuous at $b$ |
| 2 | There is $\delta > 0$ with $|f(x) - f(c)| < \eta$ for $x \in A$, $|x - c| < \delta$. | $f$ continuous at $c$, with $\eta$ in place of $\varepsilon$ |
| 3 | For such $x$: $y := f(x) \in B$ and $|y - b| < \eta$, so $|g(f(x)) - g(f(c))| < \varepsilon$. | Steps 1–2 |

$\blacksquare$

The order of choices matters: first use $g$ to turn $\varepsilon$ into $\eta$, then use $f$ to turn $\eta$ into $\delta$.

```{prf:corollary} Absolute value, roots, max and min
:label: cor-abs-max
Let $f, g : A \to \R$ be continuous at $c$.

1. $|f|$ is continuous at $c$ (compose with $x \mapsto |x|$).
2. If $f(x) \ge 0$ on $A$, then $\sqrt f$ is continuous at $c$ (compose with $x \mapsto \sqrt x$).
3. $\max\{f, g\} = \frac12\left(f + g + |f - g|\right)$ and $\min\{f, g\} = \frac12\left(f + g - |f - g|\right)$ are continuous at $c$.
```

In particular, the positive part $f^+ := \max\{f, 0\}$ is continuous wherever $f$ is. Cooling degree days are $\operatorname{cdd}(M(x)) = (M(x) - 18.33)^+$, so they are continuous on $\R$.

```{prf:example} Building a model step by step
:label: ex-build-model
$F(x) := \sqrt{1 + \sin^2 x} + \max\{x^2 - 1, 0\}$ is continuous on $\R$: $\sin$ is continuous; $\sin^2 = \sin \cdot \sin$ (product); $1 + \sin^2 x \ge 1$ (sum, and nonnegative); its square root (composition); $x^2 - 1$ (polynomial); $\max\{\cdot, 0\}$ ({prf:ref}`cor-abs-max`); and the final sum.
```

Continuity is not always preserved in the other direction. If $f + g$ is continuous, $f$ and $g$ need not be: $\operatorname{sgn} + (-\operatorname{sgn}) = 0$.

## 5.2.4 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Dividing by a function that vanishes.** $\frac{f}{h}$ is continuous only where $h \neq 0$. For $\frac{\sin x}{x}$, the theorem gives continuity on $\R \setminus \{0\}$ only; the value at $0$ needs a separate argument.

**Composing in the wrong order.** In $g \circ f$, continuity of $g$ is needed at $f(c)$, not at $c$.

**Assuming composition of discontinuous functions is discontinuous.** If $g$ is constant, $g \circ f$ is continuous for every $f$.

**Confusing continuity with smoothness.** $\max\{x, 0\}$ is continuous but has a corner at $0$. Corners matter for derivatives (next course), not for continuity.
```

## 5.2.5 Quick Check

1. Where is $f(x) = \dfrac{x^2 + 1}{x^2 - 4}$ continuous?
2. Is $f(x) = |x^3 - 2x|$ continuous on $\R$? Which rules did you use?
3. Write $\max\{x, x^2\}$ without "max".
4. If $f$ is continuous and $f(x) \ne 0$ for all $x$, is $\frac{1}{f}$ continuous?

````{admonition} Answers to Quick Checks
:class: dropdown
1. On $\R \setminus \{-2, 2\}$.
2. Yes: polynomial, then composition with $|\cdot|$.
3. $\frac12\left(x + x^2 + |x - x^2|\right)$.
4. Yes, by the quotient rule with numerator $1$.
````

## 5.2.6 Now do it in Python

```python
import math
import numpy as np
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
d["Tmean"] = (d.TMAX_C + d.TMIN_C) / 2
t = np.arange(1, len(d) + 1, dtype=float)
w = 2 * math.pi / 365.25
X = np.column_stack([np.ones_like(t), np.cos(w * t), np.sin(w * t)])
coef, *_ = np.linalg.lstsq(X, d.Tmean.to_numpy(), rcond=None)
a, b, c = (float(v) for v in coef)
M = lambda s: a + b * math.cos(w * s) + c * math.sin(w * s)       # continuous: sums/products of continuous
base = (65 - 32) * 5 / 9                                            # 65 F in C = 18.333...
cdd = lambda T: max(T - base, 0.0)                                  # continuous: max(g, 0) = (g + |g|)/2
hdd = lambda T: max(base - T, 0.0)
print(f"model for daily mean temperature: {a:.3f} {b:+.3f} cos(wx) {c:+.3f} sin(wx); base 65 F = {base:.4f} C")

# The composition cdd(M(x)) is continuous; compare its yearly integral with degree days from the data
grid = np.linspace(0, 365.25, 365 * 24 + 1)
vals = np.array([cdd(M(s)) for s in grid])
model_cdd = float(np.sum((vals[1:] + vals[:-1]) / 2 * np.diff(grid)))
vals_h = np.array([hdd(M(s)) for s in grid])
model_hdd = float(np.sum((vals_h[1:] + vals_h[:-1]) / 2 * np.diff(grid)))
d["year"] = d.Date.dt.year
data = d.groupby("year").Tmean.agg(lambda s: pd.Series([cdd(v) for v in s]).sum()).round(1)
data_h = d.groupby("year").Tmean.agg(lambda s: pd.Series([hdd(v) for v in s]).sum()).round(1)
print(f"model: cooling degree days per year (C-days) = {model_cdd:.1f}, heating = {model_hdd:.1f}")
print("data, cooling degree days by year:", data.to_dict())
print("data, heating degree days by year:", data_h.to_dict())
print(f"data means 2015-2024: cooling {data.mean():.1f}, heating {data_h.mean():.1f}")

# The kink: cdd(T) is continuous at T = base but its slope jumps from 0 to 1
for h in [0.1, 0.01, 0.001]:
    print(f"h = {h}: cdd(base - h) = {cdd(base - h):.4f}, cdd(base) = {cdd(base):.4f}, cdd(base + h) = {cdd(base + h):.4f}")
```

Output:

```text
model for daily mean temperature: 18.491 -9.261 cos(wx) -2.894 sin(wx); base 65 F = 18.3333 C
model: cooling degree days per year (C-days) = 1156.9, heating = 1099.5
data, cooling degree days by year: {2015: 1164.0, 2016: 1395.6, 2017: 1173.8, 2018: 1329.8, 2019: 1442.1, 2020: 1148.3, 2021: 1101.7, 2022: 1203.8, 2023: 1208.6, 2024: 1374.0}
data, heating degree days by year: {2015: 1242.0, 2016: 1220.1, 2017: 1092.9, 2018: 1434.7, 2019: 1197.4, 2020: 1186.0, 2021: 1174.7, 2022: 1277.3, 2023: 1024.7, 2024: 1121.9}
data means 2015-2024: cooling 1254.2, heating 1197.2
h = 0.1: cdd(base - h) = 0.0000, cdd(base) = 0.0000, cdd(base + h) = 0.1000
h = 0.01: cdd(base - h) = 0.0000, cdd(base) = 0.0000, cdd(base + h) = 0.0100
h = 0.001: cdd(base - h) = 0.0000, cdd(base) = 0.0000, cdd(base + h) = 0.0010
```

**Reading the output.**

- The fitted model of the daily *mean* temperature (the average of TMAX and TMIN) has a yearly mean of $18.49^\circ$C, just above the $18.33^\circ$C base. The model is continuous by {prf:ref}`thm-continuity-algebra`, and $\operatorname{cdd}(M(x))$ is continuous by {prf:ref}`cor-abs-max` and {prf:ref}`thm-composition`.
- Integrating the model's degree-day curve over one year gives about $1{,}157$ cooling and $1{,}100$ heating degree days (in $^\circ$C-days). The data give averages of about $1{,}254$ and $1{,}197$ over 2015–2024, roughly $100$ more of each. The reason is that $T \mapsto \max\{T - 18.33, 0\}$ is convex: day-to-day swings above and below the smooth seasonal curve add degree days on warm days but cannot subtract below $0$ on cool days. Averaging first and then applying the function underestimates the average of the function.
- At the base temperature, $\operatorname{cdd}$ moves continuously from $0$: one-sided values at distance $h$ are $0$ and $h$. The function has a corner, not a jump.

```{admonition} Data Science Connection
:class: tip
**Feature engineering preserves continuity.** Common transformations, such as sums, products, ratios, absolute values, positive parts (the "ReLU" of neural networks, $\max\{x, 0\}$), clipping and compositions, all preserve continuity. A model built from them is continuous wherever no denominator vanishes.

**Order of operations matters for non-linear functions.** Applying a non-linear function to an average is not the same as averaging the function. Degree days computed from a smooth seasonal curve miss the contribution of daily variability. This is Jensen's inequality for convex functions, a topic for a probability course.
```

```{admonition} Looking Ahead
:class: seealso
Section 5.3 proves what continuity buys on a closed bounded interval: the degree-day curve, or any continuous model, attains a maximum and a minimum there, and takes every value in between.
```

## 5.2.7 Exercises

### Quick Check

1. Prove that $f(x) = \sqrt{x^2 + 1}$ is continuous on $\R$.
2. Where is $f(x) = \dfrac{\sqrt{x}}{\sin x}$ continuous?

````{admonition} Answers
:class: dropdown
1. $x^2 + 1$ is a positive polynomial; compose with $\sqrt{\cdot}$. 2. On $\{x > 0 : \sin x \neq 0\} = (0, \infty) \setminus \{k\pi : k \in \N\}$.
````

### Basic Practice

3. Prove that $\max\{f, g\}$ is continuous wherever $f$ and $g$ are, using the formula in {prf:ref}`cor-abs-max`. Verify the formula by considering $f \ge g$ and $f < g$.
4. Let $f$ be continuous on $\R$. Show that $x \mapsto f(x^2 + 1)$ and $x \mapsto f(x)^2 + 1$ are continuous.
5. Show that $f(x) := x \sin\frac1x$, $f(0) := 0$, is continuous on $\R$. Which part needs the Squeeze Theorem?
6. Give an example of continuous $f$ and discontinuous $g$ such that $g \circ f$ is continuous, and one where $f \circ g$ is continuous.

````{admonition} Solution to Exercise 6
:class: dropdown
$f(x) = x^2 + 1 \ge 1$ and $g = \operatorname{sgn}$: $g(f(x)) = 1$ for all $x$, continuous. For $f \circ g$, take $f(x) = x^2$ and $g = \operatorname{sgn}$ on $\R \setminus \{0\}$ extended by $g(0) = 1$: then $f(g(x)) = 1$ for all $x$.
````

### Intermediate Practice

7. Let $f, g$ be continuous on $\R$. Prove that $\{x : f(x) < g(x)\}$ contains a neighbourhood of each of its points.
8. Prove that if $f$ is continuous at $c$ and $f(c) \neq 0$, then $\frac1f$ is defined on a neighbourhood of $c$ and continuous at $c$.
9. Let $g$ be continuous on $\R$ and $g(x + y) = g(x) g(y)$ for all $x, y$, with $g(1) = a > 0$. Show $g(r) = a^r$ for rational $r$. (Continuity then determines $g$ on $\R$.)
10. Let $f : \R \to \R$ be continuous and $f(x) = f(2x)$ for all $x$. Prove that $f$ is constant.

### Valid or invalid argument?

11. *"Claim: $h(x) = \sqrt{x - 1} + \sqrt{1 - x}$ is not continuous anywhere. Proof: each square root is defined only on half the line, so $h$ has no interval to be continuous on."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The domain of $h$ is $\{1\}$, an isolated point, so $h$ is continuous on its domain (trivially). The argument confuses "not defined on an interval" with "not continuous."
````

### Counterexample hunt

12. Find functions $f, g : \R \to \R$, both discontinuous at every point, such that $f + g$ and $fg$ are both continuous.

### Is it true?

13. Decide, and prove or disprove: (a) if $|f|$ is continuous at $c$ and $f(c) = 0$, then $f$ is continuous at $c$; (b) if $f^2$ is continuous, then $f$ is continuous; (c) if $f$ and $g$ are continuous and $f \le h \le g$, then $h$ is continuous.

### Python Practice

14. Repeat the degree-day comparison with a base of $70^\circ$F. Does the gap between model and data grow or shrink? Explain using the shape of $\max\{T - \text{base}, 0\}$.
15. Fit the seasonal model separately to each year 2015–2024 and compute model cooling degree days per year. Which years show the largest gap from the data, and why might that be?

### Challenge

16. Let $f : [0, 1] \to \R$ be continuous. Prove that $g(x) := \max\{f(t) : 0 \le t \le x\}$ is continuous on $[0, 1]$. (Assume the maximum exists; it does, by Section 5.3.)
17. Show that the composition of Thomae's function $h$ with a continuous function can be discontinuous everywhere.

## 5.2.8 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate how you would convince a skeptic that the cooling-degree-day curve of a seasonal model is continuous, naming each rule you use. Then explain why computing degree days from a smooth average curve gives fewer degree days than computing them from the actual daily temperatures.
```

## 5.2.9 Summary

Sums, differences, constant multiples and products of continuous functions are continuous, and so are quotients where the denominator is nonzero. If $f$ is continuous at $c$ and $g$ is continuous at $f(c)$, then $g \circ f$ is continuous at $c$. Consequently $|f|$, $\sqrt f$ (for $f \ge 0$), $\max\{f, g\}$, $\min\{f, g\}$ and the positive part $f^+$ are continuous wherever $f$ and $g$ are. Polynomials, rational functions, trigonometric models and engineered features such as degree days are continuous on their domains. Applying a non-linear continuous function to an average is different from averaging the function.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §5.2, "Combinations of Continuous Functions," pp. 130–134 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §5.3, "Properties of Continuous Functions," pp. 120–124 {cite}`davidson_donsig_2002`.
