# 2.2 · Absolute Value and the Real Line

<!--PHOTO-->
```{figure} figures/photo_0202.jpg
:alt: A weather forecast map with temperature icons for each region
:width: 60%
:align: center

Photo: Japan Meteorological Agency (気象庁), CC BY 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Order tells us which of two numbers is larger. Analysis also needs to know *how far apart* they are. The absolute value turns order into distance, and its main property, the Triangle Inequality, is the most used inequality in this course. Almost every convergence proof in Chapters 3–5 ends with a chain of triangle inequalities.

## 2.2.0 Objectives

**You will understand**

- that $|a - b|$ is the distance between $a$ and $b$ on the real line;
- why the Triangle Inequality $|a + b| \le |a| + |b|$ holds, and when it is an equality;
- that an $\varepsilon$-neighborhood $V_\varepsilon(a)$ is the set of points within distance $\varepsilon$ of $a$, the basic building block of limits.

**You will be able to**

- use $|x| \le c \iff -c \le x \le c$ to solve absolute-value inequalities;
- prove and apply the Triangle Inequality, its reverse form, and its version for $n$ terms;
- bound an error by splitting it through an intermediate quantity;
- prove that a point belonging to every $\varepsilon$-neighborhood of $a$ equals $a$;
- compute forecast residuals and neighborhood shares in Python on NOAA data, and check the Triangle Inequality on every day.

## 2.2.1 Motivation: how wrong can a forecast be?

Let $T$ be today's observed maximum temperature at Atlanta's airport {cite}`ghcnd_v3`. Two simple forecasts are the **normal** $N$ (the average maximum for this calendar day over 2015–2024) and **persistence** $P$ (yesterday's maximum). The forecast errors are $|T - N|$ and $|T - P|$. Without looking at any data we can say

$$
|T - P| \le |T - N| + |N - P|.
$$

The error of persistence is at most the error of the normal plus the distance between the two forecasts. This is the Triangle Inequality. It holds on every day, for every dataset, because it is a theorem about $\R$. The Python section checks it on 3,652 days.

## 2.2.2 Absolute value

```{prf:definition} Absolute value
:label: def-abs
For $a \in \R$, $\quad |a| := \begin{cases} a & \text{if } a > 0, \\ 0 & \text{if } a = 0, \\ -a & \text{if } a < 0. \end{cases}$
```

```{prf:theorem} Basic properties
:label: thm-abs-basic
For all $a, b, c \in \R$:

1. $|a| \ge 0$, and $|a| = 0$ if and only if $a = 0$.
2. $|-a| = |a|$ and $|ab| = |a|\,|b|$. In particular $|a|^2 = a^2$, so $|a| = \sqrt{a^2}$.
3. If $c \ge 0$, then $|a| \le c$ if and only if $-c \le a \le c$.
4. $-|a| \le a \le |a|$.
```

*Proof of 3.* Suppose $|a| \le c$. If $a \ge 0$, then $a = |a| \le c$, and $-c \le 0 \le a$. If $a < 0$, then $-a = |a| \le c$, so $a \ge -c$, and $a < 0 \le c$. Either way $-c \le a \le c$. Conversely, if $-c \le a \le c$, then $a \le c$ and $-a \le c$. Since $|a|$ is either $a$ or $-a$, we get $|a| \le c$. Part 4 is part 3 with $c = |a|$. Parts 1 and 2 follow by checking the sign cases. $\blacksquare$

## 2.2.3 The Triangle Inequality

```{prf:theorem} Triangle Inequality
:label: thm-triangle
For all $a, b \in \R$, $\quad |a + b| \le |a| + |b|$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | $-|a| \le a \le |a|$ and $-|b| \le b \le |b|$. | {prf:ref}`thm-abs-basic`, part 4 |
| 2 | $-(|a| + |b|) \le a + b \le |a| + |b|$. | Add the inequalities in Step 1 ({prf:ref}`thm-order-rules`) |
| 3 | $|a + b| \le |a| + |b|$. | {prf:ref}`thm-abs-basic`, part 3, with $c = |a| + |b| \ge 0$ |

$\blacksquare$

Equality holds exactly when $a$ and $b$ do not have opposite signs, that is, when $ab \ge 0$ (Exercise 9).

```{prf:corollary} Consequences of the Triangle Inequality
:label: cor-triangle
For all $a, b, c, a_1, \dots, a_n \in \R$:

1. (**Reverse Triangle Inequality**) $\big|\,|a| - |b|\,\big| \le |a - b|$.
2. $|a - b| \le |a| + |b|$.
3. (**Splitting a distance**) $|a - c| \le |a - b| + |b - c|$.
4. $|a_1 + a_2 + \dots + a_n| \le |a_1| + |a_2| + \dots + |a_n|$.
```

**Proof of 1.**

| Step | Statement | Reason |
|---|---|---|
| 1 | $|a| = |(a - b) + b| \le |a - b| + |b|$. | {prf:ref}`thm-triangle` |
| 2 | $|a| - |b| \le |a - b|$. | Subtract $|b|$ from Step 1 |
| 3 | $|b| - |a| \le |b - a| = |a - b|$. | Steps 1–2 with $a$ and $b$ swapped; {prf:ref}`thm-abs-basic`, part 2 |
| 4 | $-|a - b| \le |a| - |b| \le |a - b|$. | Steps 2 and 3 |
| 5 | $\big|\,|a| - |b|\,\big| \le |a - b|$. | {prf:ref}`thm-abs-basic`, part 3 |

$\blacksquare$

Part 3 is the Triangle Inequality applied to $(a - b) + (b - c)$. It is the version used most often: **to bound the distance from $a$ to $c$, go through a convenient point $b$.** Part 4 follows from the theorem by induction on $n$ (Exercise 7).

```{prf:example} Bounding a function on an interval
:label: ex-bound-function
Let $f(x) := \dfrac{2x^2 - 3x + 1}{2x - 1}$ for $2 \le x \le 3$. We want a constant $M$ with $|f(x)| \le M$ on this interval. A crude but honest bound comes from bounding the numerator above and the denominator below:

- $|2x^2 - 3x + 1| \le 2|x|^2 + 3|x| + 1 \le 2(9) + 3(3) + 1 = 28$, by part 4 and $|x| \le 3$;
- $|2x - 1| = 2x - 1 \ge 3$, since $x \ge 2$.

Hence $|f(x)| \le \frac{28}{3}$ on $[2, 3]$. (Factoring shows $f(x) = x - 1$ for $x \neq \tfrac12$, so the true maximum is $2$. The Triangle Inequality gives *a* bound quickly, which is often all a proof needs.)
```

## 2.2.4 The real line and neighborhoods

The distance between $a$ and $b$ is $|a - b|$. Picture $\R$ as a line: $|a - b|$ is the length of the segment between $a$ and $b$.

```{prf:definition} $\varepsilon$-neighborhood
:label: def-neighborhood
Let $a \in \R$ and $\varepsilon > 0$. The **$\varepsilon$-neighborhood** of $a$ is

$$
V_\varepsilon(a) := \{x \in \R : |x - a| < \varepsilon\} = (a - \varepsilon,\ a + \varepsilon).
$$
```

The equality of the two descriptions is {prf:ref}`thm-abs-basic`, part 3, with strict inequalities.

```{prf:theorem} A point in every neighborhood
:label: thm-every-nbhd
If $x \in V_\varepsilon(a)$ for every $\varepsilon > 0$, then $x = a$.
```

*Proof.* The hypothesis says $0 \le |x - a| < \varepsilon$ for every $\varepsilon > 0$. By {prf:ref}`thm-less-than-eps`, $|x - a| = 0$, so $x = a$ by {prf:ref}`thm-abs-basic`, part 1. $\blacksquare$

```{prf:example} Neighborhoods inside a set
:label: ex-nbhd-inside
1. Let $U := (0, 1)$ and $a \in U$. Put $\varepsilon := \min\{a, 1 - a\} > 0$. Then $V_\varepsilon(a) \subseteq U$: if $|x - a| < \varepsilon$, then $x > a - \varepsilon \ge 0$ and $x < a + \varepsilon \le 1$. Every point of an open interval has some room around it inside the interval.
2. Let $I := [0, 1]$. For $a = 0$, *no* $V_\varepsilon(0)$ is contained in $I$, because $-\varepsilon/2 \in V_\varepsilon(0)$ but $-\varepsilon/2 \notin I$. Endpoints of a closed interval have no room on one side.
```

## 2.2.5 Common mistakes

```{admonition} Common Mistakes
:class: warning
**"$|a + b| = |a| + |b|$."** Only "$\le$" holds in general. For example, $|3 + (-5)| = 2 < 8$.

**"$|a - b| \le |a| - |b|$."** The correct inequality goes the other way: $\big||a| - |b|\big| \le |a - b|$.

**Dropping absolute values in the wrong direction.** $|x - 2| < 1$ means $1 < x < 3$, not $x - 2 < 1$ alone. Both sides of the two-sided inequality are needed.

**Using $\varepsilon$ as a fixed small number.** In "for every $\varepsilon > 0$," the number $\varepsilon$ is arbitrary. A proof that works only for $\varepsilon = 0.01$ proves nothing about $\varepsilon = 0.001$.

**Confusing $V_\varepsilon(a)$ with $[a - \varepsilon, a + \varepsilon]$.** The neighborhood is open: its endpoints are not included.
```

## 2.2.6 Quick Check

1. Solve $|2x + 3| < 7$.
2. Write $V_{0.5}(4)$ as an interval.
3. If $|x - 5| < 0.1$ and $|y - 5| < 0.1$, how large can $|x - y|$ be?
4. Give numbers $a, b$ with $|a + b| < |a| + |b|$.

````{admonition} Answers to Quick Checks
:class: dropdown
1. $-7 < 2x + 3 < 7$, so $-10 < 2x < 4$, so $-5 < x < 2$.
2. $(3.5, 4.5)$.
3. $|x - y| \le |x - 5| + |5 - y| < 0.2$. Values close to $0.2$ occur, for example $x = 5.099$ and $y = 4.901$.
4. Any $a, b$ of opposite signs, for example $a = 1$, $b = -1$.
````

## 2.2.7 Now do it in Python

The normal $N$ for a calendar day is the average maximum temperature on that day of the year over 2015–2024. Leap years shift the day-of-year numbering by one after 28 February, which slightly blurs the normal for March to December. We accept this because the point is the inequality, not the forecast.

```python
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
d["doy"] = d["Date"].dt.day_of_year
T = d["TMAX_C"]
N = d.groupby("doy")["TMAX_C"].transform("mean")       # 10-year day-of-year normal
P = T.shift(1)                                          # persistence forecast: yesterday's TMAX
ok = P.notna()

# 1. Data integrity: is TMAX >= TMIN every day?  (|TMAX - TMIN| = TMAX - TMIN then)
print("days with TMAX < TMIN:", int((d.TMAX_C < d.TMIN_C).sum()), "of", len(d))

# 2. Triangle inequality |T - P| <= |T - N| + |N - P|
lhs = (T - P).abs()[ok]
rhs = ((T - N).abs() + (N - P).abs())[ok]
print("triangle inequality holds on all", int(ok.sum()), "days:", bool((lhs <= rhs + 1e-12).all()))
print("days with equality (up to 1e-9):", int(((rhs - lhs).abs() < 1e-9).sum()))

# 3. Reverse triangle inequality ||a| - |b|| <= |a - b| with a = T - N, b = P - N
a, b = (T - N)[ok], (P - N)[ok]
print("reverse triangle inequality holds:", bool(((a.abs() - b.abs()).abs() <= (a - b).abs() + 1e-12).all()))

# 4. Mean absolute error of the two forecasts
print(f"MAE persistence: {lhs.mean():.3f} C | MAE normal: {(T - N).abs()[ok].mean():.3f} C")

# 5. epsilon-neighborhoods of the normal: share of days with |T - N| < eps
for eps in [1, 2, 5, 10]:
    print(f"eps = {eps:>2} C: share of days in V_eps(normal) = {((T - N).abs() < eps).mean():.3f}")
```

Output:

```text
days with TMAX < TMIN: 0 of 3653
triangle inequality holds on all 3652 days: True
days with equality (up to 1e-9): 997
reverse triangle inequality holds: True
MAE persistence: 2.541 C | MAE normal: 3.000 C
eps =  1 C: share of days in V_eps(normal) = 0.237
eps =  2 C: share of days in V_eps(normal) = 0.442
eps =  5 C: share of days in V_eps(normal) = 0.802
eps = 10 C: share of days in V_eps(normal) = 0.985
```

**Reading the output.**

- The data pass a basic integrity check: the daily maximum is never below the daily minimum, so the diurnal range $|\text{TMAX} - \text{TMIN}|$ equals $\text{TMAX} - \text{TMIN}$.
- The Triangle Inequality holds on all 3,652 days that have a previous day. Equality holds on 997 days. Those are the days on which $T - N$ and $N - P$ have the same sign (or one is zero), which is the equality condition of {prf:ref}`thm-triangle`. On those days the normal lies between yesterday's and today's temperature.
- The reverse inequality holds too, as it must.
- Persistence beat the normal on average over this period: a mean absolute error of $2.541^\circ$C against $3.000^\circ$C.
- The neighborhood $V_\varepsilon(N)$ contains the observed maximum on 23.7% of days for $\varepsilon = 1^\circ$C, rising to 98.5% for $\varepsilon = 10^\circ$C. No finite $\varepsilon$ captures 100% of days *for sure* in the future. That is a statement about weather, not about $\R$.

```{admonition} Data Science Connection
:class: tip
**Error metrics are absolute values.** Mean absolute error, the $L^1$ loss, and tolerance checks such as `abs(x - y) < tol` are all built from $|\cdot|$. Because $|a - c| \le |a - b| + |b - c|$, errors can be bounded by going through a reference point: if a model is within 2 units of a benchmark, and the benchmark is within 3 units of the truth, the model is within 5 units of the truth. This is why "distance to a baseline" is a meaningful thing to report. Comparing to a simple baseline such as persistence or the normal is the *Modeling* practice of judging a model against something simple before trusting it.
```

```{admonition} Looking Ahead
:class: seealso
In Section 3.1 a sequence $(x_n)$ converges to $x$ when, for every $\varepsilon > 0$, the terms are eventually inside $V_\varepsilon(x)$. Every limit proof in Chapter 3 bounds $|x_n - x|$, usually by splitting it through an intermediate quantity as in {prf:ref}`cor-triangle`, part 3.
```

## 2.2.8 Exercises

### Quick Check

1. Solve $|x - 4| \le 2$ and $|x + 1| > 3$.
2. Describe $\{x : |x - 1| < |x + 1|\}$. *(Hint: compare distances to $1$ and to $-1$.)*

````{admonition} Answers
:class: dropdown
1. $[2, 6]$; and $(-\infty, -4) \cup (2, \infty)$. 2. Points closer to $1$ than to $-1$: $(0, \infty)$. Algebraically, squaring both nonnegative sides gives $-2x + 1 < 2x + 1$, so $x > 0$.
````

### Basic Practice

3. Solve $|x - 1| + |x - 2| > 3$. *(Hint: consider $x < 1$, $1 \le x \le 2$, $x > 2$ separately.)*
4. Show that $|x - a| < \varepsilon$ if and only if $a - \varepsilon < x < a + \varepsilon$.
5. If $a < x < b$ and $a < y < b$, show that $|x - y| < b - a$. Interpret this geometrically.
6. Find a bound $M$ with $\left|\dfrac{x^2 + 3x - 1}{x + 4}\right| \le M$ for all $x \in [-1, 2]$.

````{admonition} Solution to Exercise 3
:class: dropdown
If $x < 1$: $(1 - x) + (2 - x) = 3 - 2x > 3$ gives $x < 0$. If $1 \le x \le 2$: the sum is $(x - 1) + (2 - x) = 1$, never $> 3$. If $x > 2$: $(x - 1) + (x - 2) = 2x - 3 > 3$ gives $x > 3$. Answer: $(-\infty, 0) \cup (3, \infty)$.
````

### Intermediate Practice

7. Prove part 4 of {prf:ref}`cor-triangle` by induction on $n$.
8. Prove that $|a + b + c| \le |a| + |b| + |c|$ directly from {prf:ref}`thm-triangle`, without induction.
9. Prove that $|a + b| = |a| + |b|$ if and only if $ab \ge 0$.
10. Let $U := \{x : 0 < x < 1\}$ and $a := 0.9$. Find the largest $\varepsilon$ such that $V_\varepsilon(a) \subseteq U$.

### Valid or invalid argument?

11. *"Claim: if $|x - 3| < 1$ then $|x^2 - 9| < 1$. Proof: $|x^2 - 9| = |x - 3|\,|x + 3| < 1 \cdot |x + 3|$, and this is less than 1."* Valid? If not, find the error and fix the claim with a correct bound.

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** The last step needs $|x + 3| \le 1$, which is false: for $2 < x < 4$, $|x + 3|$ is between $5$ and $7$. What we can say is $|x^2 - 9| = |x - 3|\,|x + 3| < 1 \cdot 7 = 7$. For a bound $|x^2 - 9| < 1$, require $|x - 3| < \frac17$; then $|x + 3| < 7$ still holds, and $|x^2 - 9| < \frac17 \cdot 7 = 1$. This "control the other factor" step is the standard move in limit proofs (Chapter 4).
````

### Counterexample hunt

12. Find $a, b$ such that (a) $|a - b| > |a| - |b|$; (b) $|a| \le |b|$ but $a > b$; (c) $|a + b| = |a| + |b|$ with $a \ne 0$, $b \neq 0$.

### Is it true?

13. Decide, and prove or disprove: (a) $|x| < \varepsilon$ for all $\varepsilon > 0$ implies $x = 0$. (b) If $|x - y| < \varepsilon$ and $|y - z| < \varepsilon$, then $|x - z| < \varepsilon$.

### Python Practice

14. Compute the mean absolute error of a third forecast, the average of the normal and persistence, $\tfrac12(N + P)$. Prove that its absolute error is at most the average of the other two errors on every day. Then confirm this in Python.
15. Find the smallest $\varepsilon$, to $0.1^\circ$C, for which $V_\varepsilon(N)$ contains the observed maximum on at least 95% of days.

### Challenge

16. Prove that $\max\{a, b\} = \frac12\big(a + b + |a - b|\big)$ and $\min\{a, b\} = \frac12\big(a + b - |a - b|\big)$.
17. Prove that if $a < b$, there is $\varepsilon > 0$ with $V_\varepsilon(a) \cap V_\varepsilon(b) = \varnothing$. Find the largest such $\varepsilon$. *(This says distinct points can be separated, an idea used to prove that limits are unique.)*

## 2.2.9 Say it out loud

```{admonition} Say it out loud
:class: note
A friend says, "Model A is within 2 degrees of the official forecast, and the official forecast is usually within 3 degrees of the truth, so Model A is usually within 5 degrees." Explain which inequality makes this reasoning correct, and what the word "usually" quietly changes. Then explain in one sentence what $V_\varepsilon(a)$ means without using symbols.
```

## 2.2.10 Summary

The absolute value $|a|$ is $a$ or $-a$, whichever is nonnegative. It satisfies $|ab| = |a||b|$ and $|a| = \sqrt{a^2}$, and $|a| \le c$ exactly when $-c \le a \le c$. The Triangle Inequality $|a + b| \le |a| + |b|$ holds for all reals, with equality exactly when $ab \ge 0$. It extends to $n$ terms, implies the reverse form $\big||a| - |b|\big| \le |a - b|$, and gives the splitting rule $|a - c| \le |a - b| + |b - c|$. The distance between $a$ and $b$ is $|a - b|$, and $V_\varepsilon(a) = (a - \varepsilon, a + \varepsilon)$. A point in every $\varepsilon$-neighborhood of $a$ equals $a$. In data, absolute errors and tolerance checks are built from $|\cdot|$, and the Triangle Inequality bounds one forecast's error through another's. On Atlanta data it held on all 3,652 days, with equality on 997.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §2.2, "Absolute Value and the Real Line," pp. 32–36 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.1, "An Overview of the Real Numbers," pp. 31–34 {cite}`davidson_donsig_2002`.
