# 2.1 · The Algebraic and Order Properties of $\R$

<!--PHOTO-->
```{figure} figures/photo_0201.jpg
:alt: Drawing of Celsius and Fahrenheit thermometers side by side marking the boiling and freezing points of water
:width: 30%
:align: center

Photo: Pearson Scott Foresman, public domain, via Wikimedia Commons.
```
<!--/PHOTO-->





What does it take to *prove* that $1 > 0$, or that multiplying an inequality by a negative number reverses it? In this course nothing about $\R$ is assumed except a short list of basic properties, the axioms. Everything else, including familiar facts from algebra, must be derived from them. This section states the algebraic and order axioms and derives the working rules for equations and inequalities that the rest of the course uses constantly.

## 2.1.0 Objectives

**You will understand**

- that the familiar rules of algebra and inequalities follow from a short list of field and order axioms;
- why $\Q$ satisfies all of these axioms but still has "holes," such as the missing $\sqrt{2}$;
- why multiplying an inequality by a negative number reverses it, and where that fact comes from.

**You will be able to**

- prove simple algebraic facts, such as $a \cdot 0 = 0$, directly from the axioms;
- prove that $\sqrt 2$ is irrational by contradiction;
- prove and use the rule "if $0 \le a < \varepsilon$ for every $\varepsilon > 0$, then $a = 0$";
- solve inequalities, describe the solution as a set, and use the arithmetic–geometric mean inequality;
- check in Python that a unit conversion preserves order and that a threshold filter is the solution set of an inequality.

## 2.1.1 Motivation: does changing units change the answer?

NOAA records Atlanta's daily maximum temperature in tenths of a degree Celsius {cite}`ghcnd_v3`. A news report gives it in Fahrenheit, $F = \tfrac95 C + 32$. Two questions sound trivial but are really about order:

- Is the hottest day in Celsius also the hottest day in Fahrenheit? Yes, because $x \mapsto \tfrac95 x + 32$ **preserves order**. The reason is that $\tfrac95 > 0$.
- "Days at or above $90^\circ$F" and "days at or above $c^*\,^\circ$C" are the same filter exactly when $c^*$ solves $\tfrac95 c^* + 32 = 90$. Solving an inequality is computing a set.

Both answers depend on rules such as "if $a < b$ and $c > 0$ then $ac < bc$." This section proves those rules from the axioms.

## 2.1.2 The algebraic properties

```{prf:axiom} Field axioms for $\R$
:label: ax-field
There are operations $+$ and $\cdot$ on $\R$ such that for all $a, b, c \in \R$:

| | Addition | Multiplication |
|---|---|---|
| Commutative | (A1) $a + b = b + a$ | (M1) $a \cdot b = b \cdot a$ |
| Associative | (A2) $(a + b) + c = a + (b + c)$ | (M2) $(a \cdot b) \cdot c = a \cdot (b \cdot c)$ |
| Identity | (A3) there is $0$ with $0 + a = a$ | (M3) there is $1 \neq 0$ with $1 \cdot a = a$ |
| Inverse | (A4) there is $-a$ with $a + (-a) = 0$ | (M4) if $a \neq 0$, there is $1/a$ with $a \cdot (1/a) = 1$ |

(D) **Distributive:** $a \cdot (b + c) = a \cdot b + a \cdot c$.
```

Any set with operations satisfying these nine properties is called a **field**. $\Q$ is a field and so is $\R$. Subtraction and division are defined by $a - b := a + (-b)$ and $a / b := a \cdot (1/b)$ for $b \neq 0$.

```{prf:theorem} First consequences
:label: thm-field-basic
For all $a, b \in \R$:

1. If $z + a = a$, then $z = 0$. If $u \cdot b = b$ and $b \neq 0$, then $u = 1$. (The identities are unique.)
2. $a \cdot 0 = 0$.
3. $-a = (-1) \cdot a$, and $(-1)(-1) = 1$.
4. If $a \cdot b = 0$, then $a = 0$ or $b = 0$.
```

**Proof of 2.** The statement "$a \cdot 0 = 0$" is not an axiom. It must be proved.

| Step | Statement | Reason |
|---|---|---|
| 1 | $0 + 0 = 0$ | (A3) with $a = 0$ |
| 2 | $a \cdot (0 + 0) = a \cdot 0$ | Multiply both sides of Step 1 by $a$ |
| 3 | $a \cdot 0 + a \cdot 0 = a \cdot 0$ | (D) applied to the left side |
| 4 | $a \cdot 0 + a \cdot 0 + \big(-(a \cdot 0)\big) = a \cdot 0 + \big(-(a \cdot 0)\big)$ | Add $-(a \cdot 0)$ to both sides, by (A4) |
| 5 | $a \cdot 0 + 0 = 0$ | (A2), then (A4), on both sides |
| 6 | $a \cdot 0 = 0$ | (A3) and (A1) |

$\blacksquare$

**Proof of 4.** Suppose $ab = 0$ and $a \neq 0$. Then $b = 1 \cdot b = \big(\tfrac1a \cdot a\big) b = \tfrac1a (ab) = \tfrac1a \cdot 0 = 0$, using (M3), (M4), (M2) and part 2. Parts 1 and 3 are Exercise 4. $\blacksquare$

Since $\Q$ is also a field, these axioms cannot tell $\Q$ and $\R$ apart. The next theorem shows that $\Q$ is missing something.

```{prf:theorem} $\sqrt 2$ is not rational
:label: thm-sqrt2-irrational
There is no rational number $r$ with $r^2 = 2$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $r = p/q$ with $p, q \in \N$ and $r^2 = 2$. | Assumption for contradiction (we may take $r > 0$, since $(-r)^2 = r^2$) |
| 2 | We may assume $p$ and $q$ have no common factor other than $1$. | Cancel common factors |
| 3 | $p^2 = 2q^2$, so $p^2$ is even. | Multiply $r^2 = 2$ by $q^2$ |
| 4 | $p$ is even, say $p = 2m$. | If $p$ were odd, $p = 2k - 1$ and $p^2 = 4k^2 - 4k + 1$ would be odd |
| 5 | $4m^2 = 2q^2$, so $q^2 = 2m^2$ is even. | Substitute Step 4 into Step 3 |
| 6 | $q$ is even. | Same argument as Step 4 |
| 7 | $2$ divides both $p$ and $q$. | Steps 4 and 6 |
| 8 | Contradiction with Step 2. | |

$\blacksquare$

## 2.1.3 The order properties

```{prf:axiom} Order axioms for $\R$
:label: ax-order
There is a nonempty set $P \subseteq \R$, the **positive real numbers**, such that:

1. if $a, b \in P$, then $a + b \in P$;
2. if $a, b \in P$, then $ab \in P$;
3. (**Trichotomy**) for each $a \in \R$, exactly one of $a \in P$, $a = 0$, $-a \in P$ holds.
```

```{prf:definition} Inequalities
:label: def-inequalities
We write $a > b$ (or $b < a$) when $a - b \in P$, and $a \ge b$ (or $b \le a$) when $a - b \in P \cup \{0\}$. So $a > 0$ means $a \in P$, and $a < 0$ means $-a \in P$.
```

By trichotomy, for any $a, b$ exactly one of $a > b$, $a = b$, $a < b$ holds.

```{prf:theorem} Rules for inequalities
:label: thm-order-rules
Let $a, b, c \in \R$.

1. If $a > b$ and $b > c$, then $a > c$.
2. If $a > b$, then $a + c > b + c$.
3. If $a > b$ and $c > 0$, then $ca > cb$.
4. If $a > b$ and $c < 0$, then $ca < cb$.
5. If $a \neq 0$, then $a^2 > 0$. In particular, $1 > 0$.
6. If $a > 0$ then $1/a > 0$, and if $a < 0$ then $1/a < 0$.
```

**Proof of 4.**

| Step | Statement | Reason |
|---|---|---|
| 1 | $a - b \in P$ and $-c \in P$. | $a > b$ and $c < 0$, by {prf:ref}`def-inequalities` |
| 2 | $(-c)(a - b) \in P$. | Order axiom 2 |
| 3 | $(-c)(a - b) = cb - ca$. | (D) and {prf:ref}`thm-field-basic`, part 3 |
| 4 | $cb - ca \in P$, that is, $cb > ca$. | Steps 2–3; {prf:ref}`def-inequalities` |

$\blacksquare$

*Proof of 5.* If $a > 0$, then $a^2 = a \cdot a \in P$ by order axiom 2. If $a < 0$, then $-a \in P$, and $a^2 = (-a)(-a) \in P$ by {prf:ref}`thm-field-basic`, part 3. Since $1 = 1^2$ and $1 \ne 0$, we get $1 > 0$. The other parts are Exercise 5. $\blacksquare$

The next result is small but very important. It is how analysts prove that two numbers are equal: by showing that their distance is smaller than every positive number.

```{prf:theorem} Nonnegative and smaller than every positive number
:label: thm-less-than-eps
If $a \in \R$ satisfies $0 \le a < \varepsilon$ for every $\varepsilon > 0$, then $a = 0$.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $a > 0$. | Assumption for contradiction (the only alternative to $a = 0$, since $a \ge 0$) |
| 2 | Let $\varepsilon_0 := a/2$. Then $\varepsilon_0 > 0$. | $\tfrac12 > 0$ by {prf:ref}`thm-order-rules`, parts 5–6, and order axiom 2 |
| 3 | $0 < \varepsilon_0 < a$. | $a - \tfrac a2 = \tfrac a2 > 0$ |
| 4 | The hypothesis with $\varepsilon = \varepsilon_0$ gives $a < \varepsilon_0$. | Hypothesis |
| 5 | Contradiction between Steps 3 and 4. | Trichotomy |
| 6 | $a = 0$. | |

$\blacksquare$

## 2.1.4 Inequalities in practice

Solving an inequality means describing a set exactly.

```{prf:example} Solution sets
:label: ex-solve-ineq
1. $\{x \in \R : 3x - 5 \le 7\}$. Add $5$, then multiply by $\tfrac13 > 0$: $x \le 4$. The set is $(-\infty, 4]$.
2. $\{x \in \R : x^2 - x - 6 > 0\}$. Factor: $(x - 3)(x + 2) > 0$. A product is positive exactly when both factors have the same sign. Both positive means $x > 3$. Both negative means $x < -2$. The set is $(-\infty, -2) \cup (3, \infty)$.
3. $\left\{x \in \R \setminus \{1\} : \dfrac{2x}{x - 1} < 1\right\}$. Do **not** multiply by $x - 1$, whose sign is unknown. Instead, $\frac{2x}{x-1} - 1 = \frac{x + 1}{x - 1} < 0$, so the numerator and denominator have opposite signs: $-1 < x < 1$. The set is $(-1, 1)$.
```

```{prf:theorem} Arithmetic–geometric mean inequality
:label: thm-amgm
If $a, b \ge 0$, then $\sqrt{ab} \le \dfrac{a + b}{2}$, with equality if and only if $a = b$.
```

*Proof.* $\big(\sqrt a - \sqrt b\big)^2 \ge 0$ by {prf:ref}`thm-order-rules`, part 5. Expanding gives $a - 2\sqrt{ab} + b \ge 0$, which rearranges to the claim. Equality holds exactly when $\sqrt a - \sqrt b = 0$, that is, $a = b$. $\blacksquare$

Bernoulli's inequality, $(1 + x)^n \ge 1 + nx$ for $x > -1$, was proved in Section 1.2 ({prf:ref}`thm-bernoulli`) using exactly these order rules.

## 2.1.5 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Multiplying by an expression of unknown sign.** In $\frac{2x}{x - 1} < 1$, multiplying by $x - 1$ is wrong when $x < 1$. Move everything to one side and study signs instead.

**"$a^2 > 0$ for every $a$."** It fails for $a = 0$. The correct statement is $a^2 \ge 0$, with equality only for $a = 0$.

**Using a fact you have not yet earned.** In this section, "$1 > 0$" and "$a \cdot 0 = 0$" are theorems. When a problem says "prove from the axioms," cite an axiom or an earlier theorem at every step.

**Reversing only part of an inequality.** Multiplying $a < x < b$ by $-1$ gives $-b < -x < -a$. Both ends swap places.

**Confusing $\sqrt{x^2}$ with $x$.** $\sqrt{x^2} = |x|$ (Section 2.2), not $x$.
```

## 2.1.6 Quick Check

1. Which axiom shows that $\Q$ is closed under subtraction? Which shows $\N$ is *not* a field?
2. Solve $-2x + 7 > 1$ and write the answer as an interval.
3. If $0 < a < b$, show that $a^2 < b^2$.
4. True or false: if $ab > 0$ and $a < 0$, then $b < 0$.

````{admonition} Answers to Quick Checks
:class: dropdown
1. (A4) and (A1)–(A3): $a - b = a + (-b)$ with $-b \in \Q$. $\N$ has no additive identity $0$ and no additive inverses, so (A3) and (A4) fail.
2. Subtract $7$: $-2x > -6$. Multiply by $-\tfrac12 < 0$, which reverses the inequality: $x < 3$. The answer is $(-\infty, 3)$.
3. $b^2 - a^2 = (b - a)(b + a)$, and both factors are positive.
4. True. If $b \ge 0$, then $ab \le 0$ because $a < 0$ (and $ab = 0$ when $b = 0$), contradicting $ab > 0$.
````

## 2.1.7 Now do it in Python

The dataset `data/noaa_ghcnd_atlanta_USW00013874.xlsx` holds NOAA GHCN-Daily records for station USW00013874, Atlanta Hartsfield–Jackson International Airport {cite}`ghcnd_v3`. Sheet `daily_2015_2024` has every day from 1 January 2015 to 31 December 2024 (3,653 days) with the maximum and minimum temperature in $^\circ$C, precipitation in mm, and NOAA's quality flag for each value. A blank flag means the value passed NOAA's checks. Sheet `annual_1930_2024` has yearly summaries.

```python
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
C = d["TMAX_C"]
F = 9 / 5 * C + 32                       # positive slope: order preserved
N = -C                                   # negative slope: order reversed

# 1. Order is preserved by x -> 9x/5 + 32 and reversed by x -> -x
argmax = lambda s: set(s.index[s == s.max()])          # the SET of days attaining the maximum
print("max TMAX:", C.max(), "C =", round(F.max(), 2), "F on", sorted(d.Date[list(argmax(C))].dt.date.astype(str)))
print("min TMAX:", C.min(), "C =", round(F.min(), 2), "F on", sorted(d.Date[list(argmax(-C))].dt.date.astype(str)))
print("argmax F == argmax C:", argmax(F) == argmax(C), "| argmax(-C) == argmin(C):", argmax(N) == set(C.index[C == C.min()]))

# 2. Solving 9C/5 + 32 >= 90  <=>  C >= 290/9 ; the solution set is a filter
c_star = (90 - 32) * 5 / 9
hot_F = set(d.index[F >= 90])
hot_C = set(d.index[C >= c_star])
print("threshold C* =", round(c_star, 4), "| days with TMAX >= 90 F:", len(hot_F), "| same set:", hot_F == hot_C)

# 3. Order and products: a <= b does not give a*c <= b*c when c < 0
a, b, c = 2.0, 5.0, -3.0
print("a<=b:", a <= b, "| a*c <= b*c with c<0:", a * c <= b * c)

# 4. Arithmetic-geometric mean inequality sqrt(ab) <= (a+b)/2 on (TMAX, TMIN) in Kelvin
K1, K2 = d["TMAX_C"] + 273.15, d["TMIN_C"] + 273.15
gap = (K1 + K2) / 2 - (K1 * K2) ** 0.5
print("AM-GM gap >= 0 on all", len(d), "days:", bool((gap >= 0).all()), "| zero only when TMAX = TMIN:",
      bool(((gap == 0) == (K1 == K2)).all()))
```

Output:

```text
max TMAX: 37.8 C = 100.04 F on ['2016-06-25', '2019-08-13', '2024-06-26']
min TMAX: -2.7 C = 27.14 F on ['2018-01-17', '2022-12-24']
argmax F == argmax C: True | argmax(-C) == argmin(C): True
threshold C* = 32.2222 | days with TMAX >= 90 F: 486 | same set: True
a<=b: True | a*c <= b*c with c<0: False
AM-GM gap >= 0 on all 3653 days: True | zero only when TMAX = TMIN: True
```

**Reading the output.**

- The largest daily maximum, $37.8^\circ$C ($100.04^\circ$F), was reached on **three** days. The maximum of a finite set is a single number, but the set of days where it occurs can have several elements.
- The same days are hottest in either unit, because $x \mapsto \tfrac95 x + 32$ has positive slope. Negating ($x \mapsto -x$) turns the coldest days into the "largest" ones. This is part 4 of {prf:ref}`thm-order-rules`, seen in data.
- Solving $\tfrac95 C + 32 \ge 90$ gives $C \ge \tfrac{290}{9} \approx 32.22$. Filtering by either inequality selects the same 486 days.
- The product rule fails when multiplying by $c = -3$: $2 \le 5$ but $-6 > -15$.
- On every day, the geometric mean of the two temperatures in kelvin is at most their arithmetic mean, with equality only on days when the two are equal. This is {prf:ref}`thm-amgm`. We used kelvin so that both numbers are nonnegative, which the theorem requires.

```{admonition} Data Science Connection
:class: tip
Ranking, sorting, thresholds and "top-$k$" queries depend only on order. They give the same answer after any change of units with positive slope, such as Celsius to Fahrenheit or dollars to euros. They can flip under a change with negative slope, such as turning a "cost" into a "score." Many data errors come from a sign convention nobody checked. Also, a statement like "the hottest day was 25 June 2016" can be misleading when the maximum is tied: the honest answer is a *set* of days.
```

```{admonition} Looking Ahead
:class: seealso
Section 2.2 introduces the absolute value, which turns order into distance. {prf:ref}`thm-less-than-eps` then becomes the standard way to prove two numbers are equal: show that $|a - b| < \varepsilon$ for every $\varepsilon > 0$.
```

## 2.1.8 Exercises

### Quick Check

1. Solve $\{x : 5 - 3x \ge -4\}$.
2. Solve $\{x : x^2 < 4x\}$.

````{admonition} Answers
:class: dropdown
1. $-3x \ge -9$, so $x \le 3$: the set is $(-\infty, 3]$. 2. $x(x - 4) < 0$, so the factors have opposite signs: $(0, 4)$.
````

### Basic Practice

3. Prove from the axioms that if $a + b = 0$, then $b = -a$. (Additive inverses are unique.)
4. Prove parts 1 and 3 of {prf:ref}`thm-field-basic`.
5. Prove parts 1, 2, 3 and 6 of {prf:ref}`thm-order-rules`.
6. Solve and write as a union of intervals: (a) $\dfrac{1}{x} < x$; (b) $(x - 1)(x + 2)(x - 4) \ge 0$.

````{admonition} Solution to Exercise 6(a)
:class: dropdown
For $x \neq 0$: $x - \frac1x = \frac{x^2 - 1}{x} = \frac{(x-1)(x+1)}{x} > 0$. Track the signs of $x - 1$, $x + 1$ and $x$ on the intervals cut out by $-1, 0, 1$. The expression is positive on $(-1, 0)$ and on $(1, \infty)$. Answer: $(-1, 0) \cup (1, \infty)$.
````

### Intermediate Practice

7. Prove that $\sqrt 3$ is irrational. *(Hint: if $3$ divides $p^2$, then $3$ divides $p$. Prove this by checking the remainders $p = 3k$, $3k+1$, $3k+2$.)*
8. Prove that if $0 \le a < b$, then $\sqrt a < \sqrt b$.
9. Let $a, b > 0$. Prove that $\dfrac{2ab}{a + b} \le \sqrt{ab}$. (The harmonic mean is at most the geometric mean.)

### Valid or invalid argument?

10. *"Claim: if $a < b$ then $\frac1a > \frac1b$. Proof: multiply $a < b$ by $\frac{1}{ab}$."* Is it valid? If not, give a counterexample and state the correct theorem.

````{admonition} Solution to Exercise 10
:class: dropdown
**Invalid** when $ab < 0$, because then $\frac{1}{ab} < 0$ and the inequality reverses. Counterexample: $a = -1$, $b = 2$ gives $\frac1a = -1 < \frac12 = \frac1b$. Correct statement: if $0 < a < b$, or if $a < b < 0$, then $\frac1a > \frac1b$.
````

### Counterexample hunt

11. Find real numbers showing that each statement can fail: (a) $a < b$ and $c < d$ imply $ac < bd$; (b) $a < b$ implies $a^2 < b^2$; (c) $a^2 = b^2$ implies $a = b$.

### Is it true?

12. Decide, and prove or disprove: (a) If $a \le b + \varepsilon$ for every $\varepsilon > 0$, then $a \le b$. (b) If $a < b + \varepsilon$ for every $\varepsilon > 0$, then $a < b$.

````{admonition} Solution to Exercise 12
:class: dropdown
(a) **True.** If $a > b$, take $\varepsilon := \frac{a - b}{2} > 0$. Then $b + \varepsilon = \frac{a + b}{2} < a$, contradicting the hypothesis. (b) **False.** Take $a = b$: then $a < b + \varepsilon$ for every $\varepsilon > 0$, but $a < b$ fails. Strict inequalities can become non-strict "in the limit," a theme that returns throughout Chapter 3.
````

### Python Practice

13. Count the days in 2015–2024 with TMIN below freezing ($0^\circ$C). Then solve $\tfrac95 C + 32 < 32$ by hand and confirm that the Fahrenheit filter selects the same days.
14. For each year, compute the mean of TMAX in $^\circ$C and in $^\circ$F. Verify numerically that $\text{mean}(\tfrac95 C + 32) = \tfrac95\,\text{mean}(C) + 32$, and prove this identity using the field axioms.

### Challenge

15. Prove the arithmetic–geometric mean inequality for four numbers, $\sqrt[4]{abcd} \le \frac{a + b + c + d}{4}$ for $a, b, c, d \ge 0$, by applying {prf:ref}`thm-amgm` twice.
16. Let $F := \{0, 1\}$ with addition and multiplication "mod 2." Show that $F$ is a field. Then show that no set $P \subseteq F$ can satisfy the order axioms. *(Hint: $1 + 1 = 0$.)*

## 2.1.9 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why "the hottest day" is the same in Celsius and Fahrenheit but "the day with the most negative temperature anomaly" can flip if someone accidentally multiplies by $-1$. Use the words *order-preserving* and *order-reversing*, and name the axiom that is ultimately responsible.
```

## 2.1.10 Summary

$\R$ is a field: addition and multiplication satisfy commutative, associative, identity, inverse and distributive laws, and facts such as $a \cdot 0 = 0$ and $(-1)(-1) = 1$ are theorems derived from them. $\Q$ is also a field, but $\sqrt 2 \notin \Q$. The order axioms give a set $P$ of positive numbers that is closed under $+$ and $\cdot$ and satisfies trichotomy. From these follow the rules for inequalities: adding preserves order, multiplying by a positive number preserves it, multiplying by a negative number reverses it, $a^2 > 0$ for $a \neq 0$, and $1 > 0$. If $0 \le a < \varepsilon$ for every $\varepsilon > 0$, then $a = 0$. Inequalities are solved as sets, and the arithmetic–geometric mean inequality $\sqrt{ab} \le \frac{a+b}{2}$ follows from $(\sqrt a - \sqrt b)^2 \ge 0$. In data, unit changes with positive slope preserve rankings and threshold filters, and extremes of a finite record can be attained on several days.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §2.1, "The Algebraic and Order Properties of $\R$," pp. 23–32 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.1, "An Overview of the Real Numbers," pp. 31–34 {cite}`davidson_donsig_2002`.
