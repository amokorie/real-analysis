# 4.3 · Some Extensions of the Limit Concept

<!--PHOTO-->
```{figure} figures/photo_0403.jpg
:alt: A red shelf price tag that says prices dropped
:width: 53%
:align: center

Photo: Maksym Kozlenko, CC BY-SA 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





The definition of $\lim_{x \to c} f(x)$ uses points on both sides of $c$ and a finite target $L$. Three extensions cover the cases this leaves out: approaching $c$ from one side only, function values that grow without bound, and $x$ itself growing without bound. Each is a small change to the $\varepsilon$–$\delta$ definition. Together they describe jumps in step functions, vertical asymptotes, and long-run behaviour of models.

## 4.3.0 Objectives

**You will understand**

- one-sided limits, and how they detect jumps;
- what $\lim_{x \to c} f(x) = +\infty$ means, and why it is a statement about divergence;
- limits as $x \to +\infty$ or $x \to -\infty$, and their link to limits of sequences.

**You will be able to**

- compute left and right limits of step and piecewise functions, and show that $\lim_{x \to c} f(x)$ exists exactly when both one-sided limits exist and agree;
- prove infinite limits by finding $\delta(\alpha)$ for every bound $\alpha$;
- find limits at infinity of rational functions and exponential decay models;
- describe a monthly data series as a step function in Python, locate its largest jumps, and compute "time until" bounds in a long-run model.

## 4.3.1 Motivation: prices that change only once a month

The CPI is published once per month {cite}`fred_cpiaucsl`. If we treat it as a function of continuous time $t$, holding each month's value until the next month starts, we get a **step function** $S(t)$. At the start of November 2008, $S$ jumps from $216.995$ (October) to $213.153$ (November). Approaching that instant from the left, $S(t)$ is always $216.995$; from the right, always $213.153$. Neither number is "the" limit, so $\lim_{t \to t_0} S(t)$ does not exist. But each one-sided limit does exist, and their difference measures the jump. This is how reporting schedules create discontinuities in quantities that change gradually in reality.

## 4.3.2 One-sided limits

```{prf:definition} One-sided limits
:label: def-one-sided
Let $f : A \to \R$.

1. If $c$ is a cluster point of $A \cap (c, \infty)$, then $L$ is the **right-hand limit** of $f$ at $c$, written $\lim_{x \to c^+} f(x) = L$, if for every $\varepsilon > 0$ there is $\delta > 0$ such that $|f(x) - L| < \varepsilon$ for all $x \in A$ with $c < x < c + \delta$.
2. If $c$ is a cluster point of $A \cap (-\infty, c)$, then $L$ is the **left-hand limit**, $\lim_{x \to c^-} f(x) = L$, if the same holds for $x \in A$ with $c - \delta < x < c$.
```

One-sided limits satisfy one-sided versions of the sequential criterion and of all the limit theorems in Section 4.2, with the same proofs.

```{prf:theorem} Two one-sided limits make a limit
:label: thm-two-sided
Let $c$ be a cluster point of both $A \cap (c, \infty)$ and $A \cap (-\infty, c)$. Then $\lim_{x \to c} f(x) = L$ if and only if $\lim_{x \to c^+} f(x) = L = \lim_{x \to c^-} f(x)$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | ($\Rightarrow$) A $\delta$ that works for $0 < |x - c| < \delta$ works in particular for $c < x < c + \delta$ and for $c - \delta < x < c$. | {prf:ref}`def-function-limit` |
| 2 | ($\Leftarrow$) Given $\varepsilon$, take $\delta_+$ for the right limit and $\delta_-$ for the left limit. | {prf:ref}`def-one-sided` |
| 3 | Let $\delta := \min\{\delta_+, \delta_-\}$. If $0 < |x - c| < \delta$, then $x$ is on one side, and $|f(x) - L| < \varepsilon$. | Step 2 |

$\blacksquare$

```{prf:example} One-sided limits
:label: ex-one-sided
1. $\lim_{x \to 0^+} \operatorname{sgn}(x) = 1$ and $\lim_{x \to 0^-} \operatorname{sgn}(x) = -1$. They differ, so $\lim_{x \to 0} \operatorname{sgn}(x)$ does not exist.
2. For the floor function $\lfloor x \rfloor$ and $n \in \Z$: $\lim_{x \to n^-} \lfloor x \rfloor = n - 1$ and $\lim_{x \to n^+} \lfloor x \rfloor = n$.
3. $\lim_{x \to 0^+} e^{1/x}$ does not exist (the values are unbounded), but $\lim_{x \to 0^-} e^{1/x} = 0$, since $e^{1/x} < \frac{1}{|1/x|} = |x|$ for $x < 0$ (using $e^t > t$ for $t > 0$).
```

## 4.3.3 Infinite limits

```{prf:definition} Infinite limits
:label: def-infinite-limit
Let $c$ be a cluster point of $A$ and $f : A \to \R$.

1. $\lim_{x \to c} f(x) = +\infty$ if for every $\alpha \in \R$ there is $\delta > 0$ such that $f(x) > \alpha$ for all $x \in A$ with $0 < |x - c| < \delta$.
2. $\lim_{x \to c} f(x) = -\infty$ if for every $\beta \in \R$ there is $\delta > 0$ such that $f(x) < \beta$ for all $x \in A$ with $0 < |x - c| < \delta$.
```

As for sequences (Section 3.6), a function with an infinite limit has *no* limit in $\R$; the notation records the way it fails.

```{prf:example} Infinite limits
:label: ex-infinite-limit
1. $\lim_{x \to 0} \frac{1}{x^2} = +\infty$. Given $\alpha > 0$, take $\delta := \frac{1}{\sqrt\alpha}$. If $0 < |x| < \delta$, then $x^2 < \frac1\alpha$, so $\frac{1}{x^2} > \alpha$.
2. $\frac1x$ has no infinite limit at $0$: it is positive and unbounded on the right, negative and unbounded on the left. One-sided versions apply: $\lim_{x \to 0^+} \frac1x = +\infty$ and $\lim_{x \to 0^-} \frac1x = -\infty$.
```

## 4.3.4 Limits at infinity

```{prf:definition} Limits at infinity
:label: def-limit-at-infinity
Let $f : A \to \R$ where $(a, \infty) \subseteq A$ for some $a$. Then $\lim_{x \to \infty} f(x) = L$ if for every $\varepsilon > 0$ there is $K > a$ such that $|f(x) - L| < \varepsilon$ for all $x > K$. The definitions of $\lim_{x \to -\infty} f(x) = L$, and of $\lim_{x \to \pm\infty} f(x) = \pm\infty$, are similar.
```

The sequential criterion holds here too: $\lim_{x \to \infty} f(x) = L$ if and only if $f(x_n) \to L$ for every sequence $x_n \to +\infty$ in $(a, \infty)$. In particular, if $\lim_{x \to \infty} f(x) = L$, then $\lim_{n \to \infty} f(n) = L$. The converse fails: $\sin(\pi x)$ has no limit as $x \to \infty$, but $\sin(\pi n) = 0$ for every $n$.

```{prf:example} Rational functions at infinity
:label: ex-rational-infinity
$\lim_{x \to \infty} \dfrac{3x^2 + x}{x^2 + 1} = 3$: divide by $x^2$ to get $\dfrac{3 + 1/x}{1 + 1/x^2}$ and use $\lim_{x \to \infty} \frac1x = 0$ with the limit theorems. In general, for a ratio of polynomials of the same degree the limit is the ratio of leading coefficients, if the numerator has lower degree it is $0$, and if higher, the limit is $\pm\infty$.
```

```{prf:example} Exponential decay
:label: ex-exp-decay
For $g > 0$, $\lim_{t \to \infty} e^{-gt} = 0$. Given $0 < \varepsilon < 1$, take $K := \frac{\ln(1/\varepsilon)}{g}$: for $t > K$, $e^{-gt} < e^{-gK} = \varepsilon$. In a constant-inflation model with log growth rate $g$, $e^{-gt}$ is the value of an initial dollar after $t$ years, so its purchasing power tends to $0$.
```

## 4.3.5 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Treating $\pm\infty$ as a value.** $\lim_{x \to 0} \frac{1}{x^2} = +\infty$ says the limit does not exist in $\R$, in a particular way. Do not substitute $\infty$ into the limit theorems.

**Ignoring one side.** Before writing $\lim_{x \to c} f(x)$, check that both one-sided limits exist and agree. Piecewise definitions, absolute values and step functions are where they most often differ.

**Concluding a function limit from integer values.** $f(n) \to L$ does not imply $\lim_{x \to \infty} f(x) = L$; the function may oscillate between integers.

**Confusing the data with the model.** "The value of a 1947 dollar tends to $0$" is a statement about a model with constant inflation. The data show only that it has fallen to about $0.064$ by 2026.
```

## 4.3.6 Quick Check

1. Find $\lim_{x \to 2^-} \lfloor x \rfloor$ and $\lim_{x \to 2^+} \lfloor x \rfloor$.
2. Find $\lim_{x \to 1^+} \dfrac{1}{x - 1}$ and $\lim_{x \to 1^-} \dfrac{1}{x - 1}$.
3. Find $\lim_{x \to \infty} \dfrac{2x - 5}{\sqrt{x^2 + 1}}$ and $\lim_{x \to -\infty} \dfrac{2x - 5}{\sqrt{x^2 + 1}}$.
4. Does $\lim_{x \to \infty} \frac{\sin x}{x}$ exist?

````{admonition} Answers to Quick Checks
:class: dropdown
1. $1$ and $2$.
2. $+\infty$ and $-\infty$.
3. $2$ and $-2$ (for $x < 0$, $\sqrt{x^2 + 1} = |x|\sqrt{1 + 1/x^2}$ and $|x| = -x$).
4. Yes, it is $0$: $\left|\frac{\sin x}{x}\right| \le \frac1x$ for $x > 0$.
````

## 4.3.7 Now do it in Python

```python
import math
import pandas as pd

c = pd.read_excel("data/fred_cpiaucsl_1947_2026.xlsx", sheet_name="cpi_monthly").dropna().reset_index(drop=True)
# S(t) = CPI of the month containing time t (t in years; month m of year y covers [y + (m-1)/12, y + m/12))
c["start"] = [int(m[:4]) + (int(m[5:]) - 1) / 12 for m in c.Month]
def S(t):
    k = c.start.searchsorted(t, side="right") - 1
    return float(c.CPI[k])
t0 = float(c.start[c.Month == "2008-11"].iloc[0])
for h in [0.01, 0.001, 1e-6]:
    print(f"h = {h:g}: S(t0 - h) = {S(t0 - h)}, S(t0 + h) = {S(t0 + h)}   (t0 = start of 2008-11)")
c["jump"] = c.CPI.diff()
big = c.loc[c.jump.abs().nlargest(3).index, ["Month", "jump"]]
print("largest jumps S(t0+) - S(t0-) at month starts:", [(m, round(float(j), 3)) for m, j in big.values])
c["rel"] = c.CPI.pct_change()
bigr = c.loc[c.rel.abs().nlargest(3).index, ["Month", "rel"]]
print("largest relative jumps:", [(m, f"{100 * float(r):+.2f}%") for m, r in bigr.values])

# Infinite limit: 1/x^2 -> +infinity as x -> 0;  least delta with 1/x^2 > alpha for 0 < |x| < delta
for alpha in [100, 1e6]:
    print(f"alpha = {alpha:g}: delta = 1/sqrt(alpha) = {1 / math.sqrt(alpha):g}; 1/(delta/2)^2 = {1 / (0.5 / math.sqrt(alpha)) ** 2:g}")

# Limit at infinity: model value of a January-1947 dollar, P(t) = e^(-g t), g = average log growth per year
g = math.log(c.CPI.iloc[-1] / c.CPI[0]) / (c.start.iloc[-1] - c.start[0])
print(f"average log growth g = {g:.5f} per year")
for eps in [0.1, 0.05, 0.01]:
    T = math.log(1 / eps) / g
    print(f"eps = {eps}: P(t) < eps for every t > {T:.1f} years after Jan 1947, i.e. after about {1947 + T:.0f}")
print(f"data: actual value of a Jan-1947 dollar in {c.Month.iloc[-1]} = {c.CPI[0] / c.CPI.iloc[-1]:.4f}; model P = {math.exp(-g * (c.start.iloc[-1] - c.start[0])):.4f}")
# rational function at infinity
f = lambda x: (3 * x**2 + x) / (x**2 + 1)
print("f(x) = (3x^2 + x)/(x^2 + 1) at x = 10, 1e3, 1e6:", [round(f(x), 8) for x in (10, 1e3, 1e6)])
```

Output:

```text
h = 0.01: S(t0 - h) = 216.995, S(t0 + h) = 213.153   (t0 = start of 2008-11)
h = 0.001: S(t0 - h) = 216.995, S(t0 + h) = 213.153   (t0 = start of 2008-11)
h = 1e-06: S(t0 - h) = 216.995, S(t0 + h) = 213.153   (t0 = start of 2008-11)
largest jumps S(t0+) - S(t0-) at month starts: [('2008-11', -3.842), ('2022-06', 3.659), ('2022-03', 3.174)]
largest relative jumps: [('1947-09', '+1.96%'), ('1973-08', '+1.81%'), ('1951-02', '+1.77%')]
alpha = 100: delta = 1/sqrt(alpha) = 0.1; 1/(delta/2)^2 = 400
alpha = 1e+06: delta = 1/sqrt(alpha) = 0.001; 1/(delta/2)^2 = 4e+06
average log growth g = 0.03449 per year
eps = 0.1: P(t) < eps for every t > 66.8 years after Jan 1947, i.e. after about 2014
eps = 0.05: P(t) < eps for every t > 86.9 years after Jan 1947, i.e. after about 2034
eps = 0.01: P(t) < eps for every t > 133.5 years after Jan 1947, i.e. after about 2081
data: actual value of a Jan-1947 dollar in 2026-11 = 0.0637; model P = 0.0637
f(x) = (3x^2 + x)/(x^2 + 1) at x = 10, 1e3, 1e6: [3.06930693, 3.000997, 3.000001]
```

**Reading the output.**

- Treating the CPI as a step function $S(t)$ of continuous time, the values just left and right of the start of November 2008 are $216.995$ and $213.153$, whatever $h$ is used. The one-sided limits exist and differ, so $S$ has a jump of $-3.842$ there and no two-sided limit.
- The largest jumps in index points are in November 2008 (down) and in March and June 2022 (up). In relative terms, the largest month-to-month changes were in 1947, 1973 and 1951. The step function is an artifact of monthly reporting; actual prices change at many different times.
- For $\frac{1}{x^2}$, $\delta = \frac{1}{\sqrt\alpha}$ is the largest workable $\delta$: halving it pushes the value at $\frac\delta2$ to $4\alpha$.
- The average log growth of the CPI from January 1947 to November 2026 is $g \approx 0.0345$ per year. In the model $P(t) = e^{-gt}$ for the value of a January-1947 dollar, $P$ drops below $0.1$ after about 66.8 years, below $0.05$ after about 87 years, and below $0.01$ after about 134 years. The model matches the data at the end point ($0.0637$) by construction, since $g$ was computed from the end points.
- The rational function approaches $3$ as $x \to \infty$, with error about $\frac1x$.

```{admonition} Data Science Connection
:class: tip
**Reporting cutoffs create jumps.** Monthly, quarterly and annual statistics are step functions of time. A "jump" at a reporting date may reflect accumulated change over the whole period, a policy change at the cutoff, or a change in method. One-sided limits are the language for comparing "just before" and "just after."

**Regression discontinuity.** Some causal-inference designs compare outcomes just left and just right of a cutoff (an eligibility age, a test-score threshold). The estimate is the difference of one-sided limits of a fitted function at the cutoff.

**Long-run models.** Limits at infinity describe a model's long-run behaviour, such as decay to $0$ or approach to a ceiling. The answer depends on model assumptions, here a constant growth rate, which should be stated.
```

```{admonition} Looking Ahead
:class: seealso
Chapter 5 defines continuity: $\lim_{x \to c} f(x) = f(c)$. One-sided limits classify discontinuities (jumps versus worse), and Section 5.6 shows that a monotone function, such as a running record or a cumulative total, can only have jump discontinuities.
```

## 4.3.8 Exercises

### Quick Check

1. Find $\lim_{x \to 0^+} \frac{|x|}{x}$ and $\lim_{x \to 0^-} \frac{|x|}{x}$.
2. Find $\lim_{x \to \infty} \left(\sqrt{x + 1} - \sqrt x\right)$.

````{admonition} Answers
:class: dropdown
1. $1$ and $-1$. 2. $\sqrt{x+1} - \sqrt x = \frac{1}{\sqrt{x+1} + \sqrt x} \to 0$.
````

### Basic Practice

3. Prove from the definition that $\lim_{x \to 0^+} \sqrt x = 0$, and that $\lim_{x \to 0^+} \frac{1}{\sqrt x} = +\infty$.
4. Find the one-sided limits at $x = 1$ of $f(x) := x^2$ for $x < 1$, $f(x) := 2x + 1$ for $x \ge 1$. Does $\lim_{x \to 1} f(x)$ exist?
5. Prove that $\lim_{x \to \infty} \frac{1}{x^p} = 0$ for every $p > 0$.
6. Find $\lim_{x \to \infty} \dfrac{x^3 - 2x}{4x^3 + 7}$, $\lim_{x \to \infty} \dfrac{x^2}{x^3 + 1}$ and $\lim_{x \to \infty} \dfrac{x^3}{x^2 + 1}$.

````{admonition} Solution to Exercise 4
:class: dropdown
$\lim_{x \to 1^-} x^2 = 1$ and $\lim_{x \to 1^+} (2x + 1) = 3$. They differ, so by {prf:ref}`thm-two-sided` the limit does not exist. The jump is $3 - 1 = 2$.
````

### Intermediate Practice

7. Prove the sequential criterion for $\lim_{x \to \infty} f(x) = L$.
8. Let $f(x) > 0$ near $c$. Prove that $\lim_{x \to c} f(x) = 0$ if and only if $\lim_{x \to c} \frac{1}{f(x)} = +\infty$.
9. Suppose $\lim_{x \to c} f(x) = L > 0$ and $\lim_{x \to c} g(x) = +\infty$. Prove $\lim_{x \to c} f(x) g(x) = +\infty$. What if $L = 0$?
10. Let $f$ be increasing on $(a, b)$ and bounded. Prove that $\lim_{x \to b^-} f(x)$ exists and equals $\sup\{f(x) : a < x < b\}$.

### Valid or invalid argument?

11. *"Claim: $\lim_{x \to \infty} \sin(2\pi x) = 0$. Proof: $\sin(2\pi n) = 0$ for every $n \in \N$, and $n \to \infty$."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** One sequence going to $\infty$ is not enough; the sequential criterion needs every sequence $x_n \to \infty$. Along $x_n = n + \frac14$, $\sin(2\pi x_n) = 1$. The limit does not exist.
````

### Counterexample hunt

12. Find $f$ such that $\lim_{x \to c^+} f(x)$ exists, $\lim_{x \to c^-} f(x)$ does not, and $f(c)$ is defined.

### Is it true?

13. Decide, and prove or disprove: (a) if $\lim_{x \to \infty} f(x) = L$, then $\lim_{x \to 0^+} f\left(\frac1x\right) = L$; (b) if $\lim_{x \to c} f(x) = +\infty$ and $\lim_{x \to c} g(x) = -\infty$, then $\lim_{x \to c}(f + g)(x) = 0$; (c) a step function on $\R$ with finitely many steps has one-sided limits at every point.

### Python Practice

14. Represent the national infant mortality rate (Chapter 3 data) as a step function of time, constant over each calendar year. List the one-sided limits at each January 1 from 2008 to 2024 and the jump sizes. Which jump is largest in absolute value?
15. Instead of a step function, connect the monthly CPI values by straight lines (linear interpolation). Does the interpolated function have jumps? Compute its one-sided limits at the start of November 2008 and compare with the step function.

### Challenge

16. Let $f : (0, \infty) \to \R$. Prove that $\lim_{x \to \infty} f(x) = L$ if and only if $\lim_{x \to 0^+} f\left(\frac1x\right) = L$.
17. Prove that a monotone function $f : (a, b) \to \R$ has one-sided limits at every point, and that $\lim_{x \to c^-} f(x) \le \lim_{x \to c^+} f(x)$ if $f$ is increasing.

## 4.3.9 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why the monthly CPI, viewed as a function of continuous time, has a jump at the start of every month in which the index changes, even though prices do not all change at midnight on the 1st. Then explain the difference between "$\frac{1}{x^2}$ tends to infinity as $x \to 0$" and "the limit of $\frac{1}{x^2}$ at $0$ is a very large number."
```

## 4.3.10 Summary

One-sided limits restrict $x$ to one side of $c$; a two-sided limit exists exactly when both one-sided limits exist and agree, and different one-sided limits describe a jump. An infinite limit at $c$ means the values eventually exceed (or fall below) every bound near $c$; it is a form of divergence. A limit as $x \to \infty$ means the values are eventually within $\varepsilon$ of $L$ for all large $x$, and it implies, but is not implied by, the limit along the integers. Monthly or yearly reporting turns gradual change into step functions with jumps, and long-run model behaviour is described by limits at infinity.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §4.3, "Some Extensions of the Limit Concept," pp. 116–123 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §5.2, "Discontinuous Functions," pp. 114–120, including one-sided limits (Definition 5.2.3) and infinite limits (Definition 5.2.5) {cite}`davidson_donsig_2002`.
