# 1.2 · Mathematical Induction

<!--PHOTO-->
```{figure} figures/photo_0102.jpg
:alt: A row of dominoes falling one after another
:width: 60%
:align: center

Photo: Kurt:S, CC BY 2.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Many statements in analysis say that something holds *for every natural number*: a formula for a sum, an inequality between two sequences, a bound on a recursively defined quantity. Checking such a statement for $n = 1, 2, \dots, 1000$ is evidence, never proof, because infinitely many cases remain. Mathematical induction proves all of them at once by proving two finite things: a starting case, and a rule that passes truth from each case to the next.

## 1.2.0 Objectives

**You will understand**

- why the Well-Ordering Property of $\N$ makes induction a valid method of proof;
- the separate roles of the base case and the inductive step, and why neither can be skipped;
- that agreement with data or with many computed cases suggests a pattern but does not prove it.

**You will be able to**

- write a complete induction proof of a summation formula, a divisibility statement, or an inequality;
- choose the right version of induction: ordinary, starting at $n_0$, or strong;
- locate the exact flaw in an incorrect induction argument;
- prove facts about recursively defined quantities, such as running totals and products of growth factors, and check them in Python on CDC data.

## 1.2.1 Motivation: running totals and year-to-year factors

The CDC WONDER national table gives, for each year from 2007 to 2024, the number of infant deaths $d_k$ and the infant mortality rate $r_k$ per 1,000 live births {cite}`cdc_wonder_lbd`. Analysts compute two derived quantities all the time.

- The **running total** $S_n$ of deaths through year $n$ is defined *recursively*: $S_1 := d_1$ and $S_{k+1} := S_k + d_{k+1}$. The claim "$S_n = d_1 + d_2 + \dots + d_n$ for every $n$" sounds obvious. A program, though, computes it one step at a time, and the reason the step-by-step value always matches the full sum is an induction argument.
- The **year-to-year factor** $q_k := r_{k+1}/r_k$ measures change. The claim $r_{n+1} = r_1\, q_1 q_2 \cdots q_n$ is again proved by induction. It is why an average growth factor is a *geometric* mean.

The data also give a warning. The national rate fell in most years between 2007 and 2024, but it rose in 2015, 2021 and 2022. "It went down last year, so it will go down next year" is the inductive step of a *false* induction. A real proof needs an argument that holds for *every* $k$, not a trend.

## 1.2.2 Well-ordering and the principle of induction

We take the following property of $\N$ as a basic fact.

```{prf:axiom} Well-Ordering Property of $\N$
:label: ax-well-ordering
Every nonempty subset of $\N$ has a least element. That is, if $S \subseteq \N$ and $S \neq \varnothing$, then there is $m \in S$ with $m \le k$ for every $k \in S$.
```

The property fails for $\Z$ (the set of negative integers has no least element) and for the positive rationals (the set $\{1/n : n \in \N\}$ has no least element). It is a special feature of the natural numbers, and induction rests on it.

```{prf:theorem} Principle of Mathematical Induction
:label: thm-pmi
Let $S \subseteq \N$ satisfy

1. $1 \in S$, and
2. for every $k \in \N$, if $k \in S$ then $k + 1 \in S$.

Then $S = \N$.
```

The proof is by contradiction: if some natural number were missing from $S$, there would be a *smallest* missing one, and the two hypotheses together rule it out.

| Step | Statement | Reason |
|---|---|---|
| 1 | Suppose $S \neq \N$. | Assumption for contradiction |
| 2 | $\N \setminus S$ is a nonempty subset of $\N$. | Step 1, since $S \subseteq \N$ |
| 3 | $\N \setminus S$ has a least element $m$. | Well-Ordering Property |
| 4 | $m \neq 1$, so $m \ge 2$ and $m - 1 \in \N$. | Hypothesis 1: $1 \in S$ |
| 5 | $m - 1 \in S$. | $m - 1 < m$ and $m$ is the least element *not* in $S$ |
| 6 | $(m - 1) + 1 = m \in S$. | Hypothesis 2 with $k = m - 1$ |
| 7 | Contradiction: $m \in S$ and $m \notin S$. | Steps 3 and 6 |
| 8 | $S = \N$. | Step 1 is false |

$\blacksquare$

In practice we prove a statement $P(n)$ for all $n$ by letting $S := \{n \in \N : P(n) \text{ is true}\}$. The theorem then reads as follows.

```{admonition} Template for an induction proof
:class: important
**Claim.** $P(n)$ is true for every $n \in \N$.

1. **Base case.** Show that $P(1)$ is true.
2. **Inductive step.** Let $k \in \N$ be arbitrary and *assume* $P(k)$ is true. This assumption is the **induction hypothesis**. Using it, show that $P(k+1)$ is true.
3. **Conclusion.** By the Principle of Mathematical Induction, $P(n)$ holds for all $n \in \N$.
```

The inductive step proves an *implication*, "$P(k) \Rightarrow P(k+1)$." It does not claim that $P(k)$ is true. For instance, "$n = n + 3$" has a valid inductive step (add 1 to both sides), but it is false for every $n$, because the base case fails. Both parts are needed.

## 1.2.3 Worked examples

```{prf:example} The sum of the first $n$ natural numbers
:label: ex-sum-n
**Claim.** For every $n \in \N$, $\displaystyle 1 + 2 + \dots + n = \frac{n(n+1)}{2}$.

*Base case.* For $n = 1$ the left side is $1$ and the right side is $\frac{1 \cdot 2}{2} = 1$.

*Inductive step.* Assume $1 + \dots + k = \frac{k(k+1)}{2}$. Adding $k + 1$ to both sides,

$$
1 + \dots + k + (k+1) = \frac{k(k+1)}{2} + (k+1) = \frac{(k+1)(k + 2)}{2},
$$

which is the claim for $n = k + 1$. By induction, the formula holds for all $n$. $\blacksquare$
```

```{prf:example} A divisibility statement
:label: ex-divisible
**Claim.** For every $n \in \N$, $6$ divides $7^n - 1$.

*Base case.* $7^1 - 1 = 6$.

*Inductive step.* Assume $7^k - 1 = 6m$ for some integer $m$. Then

$$
7^{k+1} - 1 = 7 \cdot 7^k - 1 = 7(7^k - 1) + 6 = 7 \cdot 6m + 6 = 6(7m + 1),
$$

a multiple of $6$. By induction the claim holds for all $n$. $\blacksquare$

The trick in the display, writing $7^{k+1} - 1$ in terms of $7^k - 1$, is the heart of most divisibility proofs. Look for a way to make the induction hypothesis appear.
```

```{prf:example} Geometric sums
:label: ex-geometric
**Claim.** If $r \in \R$, $r \neq 1$, then for every $n \in \N$, $\displaystyle 1 + r + r^2 + \dots + r^n = \frac{1 - r^{n+1}}{1 - r}$.

*Base case.* $1 + r = \frac{(1 - r)(1 + r)}{1 - r} = \frac{1 - r^2}{1 - r}$.

*Inductive step.* Assume the formula for $n = k$. Then

$$
1 + r + \dots + r^k + r^{k+1} = \frac{1 - r^{k+1}}{1 - r} + r^{k+1} = \frac{1 - r^{k+1} + r^{k+1} - r^{k+2}}{1 - r} = \frac{1 - r^{k+2}}{1 - r}.
$$

$\blacksquare$ Geometric sums return in Section 3.7, where letting $n \to \infty$ produces the first infinite series of the course.
```

## 1.2.4 Induction with a later starting point

Some statements are false for small $n$ and true from some point on.

```{prf:theorem} Induction from a base $n_0$
:label: thm-pmi-n0
Let $n_0 \in \N$ and let $P(n)$ be a statement for each integer $n \ge n_0$. Suppose

1. $P(n_0)$ is true, and
2. for every $k \ge n_0$, $P(k)$ implies $P(k+1)$.

Then $P(n)$ is true for every $n \ge n_0$.
```

*Proof idea.* Apply {prf:ref}`thm-pmi` to the statement $Q(j) := P(n_0 + j - 1)$ for $j \in \N$. The details are Exercise 9. $\blacksquare$

```{prf:example} Powers of 2 eventually beat squares
:label: ex-2n-n2
**Claim.** $2^n > n^2$ for every $n \ge 5$.

For $n = 1, \dots, 6$ the two sides are $(2, 1), (4, 4), (8, 9), (16, 16), (32, 25), (64, 36)$. The inequality holds at $n = 1$, fails for $n = 2, 3, 4$, and holds from $n = 5$ on. So we take $n_0 = 5$.

*Base case.* $2^5 = 32 > 25 = 5^2$.

*Inductive step.* Let $k \ge 5$ and assume $2^k > k^2$. Then $2^{k+1} = 2 \cdot 2^k > 2k^2$. It remains to show $2k^2 \ge (k+1)^2$, that is, $k^2 - 2k - 1 \ge 0$, that is, $(k - 1)^2 \ge 2$. This holds because $k \ge 5$ gives $(k-1)^2 \ge 16$. Hence $2^{k+1} > (k+1)^2$. $\blacksquare$

Notice where the hypothesis $k \ge 5$ was used. In fact any $k \ge 3$ makes $(k-1)^2 \ge 2$, so the inductive step works from $k = 3$ on. The base case is what forces the start at $5$.
```

The next inequality is used repeatedly in Chapters 2 and 3, for example to show that $r^n \to 0$ when $0 < r < 1$.

```{prf:theorem} Bernoulli's inequality
:label: thm-bernoulli
If $x > -1$, then $(1 + x)^n \ge 1 + nx$ for every $n \in \N$.
```

**Proof by induction on $n$.**

| Step | Statement | Reason |
|---|---|---|
| 1 | $(1 + x)^1 = 1 + 1 \cdot x$, so $P(1)$ holds. | Base case |
| 2 | Let $k \in \N$ and assume $(1 + x)^k \ge 1 + kx$. | Induction hypothesis |
| 3 | $1 + x > 0$. | Hypothesis $x > -1$ |
| 4 | $(1 + x)^{k+1} = (1 + x)^k (1 + x) \ge (1 + kx)(1 + x)$. | Multiply Step 2 by the positive number $1 + x$ (Step 3) |
| 5 | $(1 + kx)(1 + x) = 1 + (k+1)x + kx^2$. | Expand |
| 6 | $1 + (k+1)x + kx^2 \ge 1 + (k+1)x$. | $kx^2 \ge 0$ |
| 7 | $(1 + x)^{k+1} \ge 1 + (k+1)x$, which is $P(k+1)$. | Steps 4–6 |
| 8 | $(1 + x)^n \ge 1 + nx$ for all $n \in \N$. | Principle of Mathematical Induction |

$\blacksquare$

Step 4 is the one place where $x > -1$ matters. Multiplying an inequality by a negative number would reverse it.

## 1.2.5 Strong induction

Sometimes the case $k + 1$ depends on several earlier cases, not just on case $k$.

```{prf:theorem} Principle of Strong Induction
:label: thm-strong
Let $S \subseteq \N$ satisfy

1. $1 \in S$, and
2. for every $k \in \N$, if $\{1, 2, \dots, k\} \subseteq S$ then $k + 1 \in S$.

Then $S = \N$.
```

Strong induction is equivalent to ordinary induction. To get it from {prf:ref}`thm-pmi`, apply ordinary induction to the set $T := \{n : \{1, \dots, n\} \subseteq S\}$ (Exercise 10). It is the natural tool for recursively defined sequences, where each term depends on the two before it.

```{prf:example} A two-step recursion
:label: ex-strong-recursion
Define $x_1 := 1$, $x_2 := 5$, and $x_{n+2} := x_{n+1} + 2x_n$ for $n \in \N$. The first terms are $1, 5, 7, 17, 31, 65, \dots$

**Claim.** $x_n = 2^n + (-1)^n$ for every $n \in \N$.

*Base cases.* $2^1 + (-1)^1 = 1 = x_1$ and $2^2 + (-1)^2 = 5 = x_2$. Two base cases are needed because the recursion only starts working at $n = 3$.

*Inductive step.* Let $k \ge 2$ and assume the formula for every index $\le k$, in particular for $k$ and $k - 1$. Then

$$
x_{k+1} = x_k + 2x_{k-1} = \big(2^k + (-1)^k\big) + 2\big(2^{k-1} + (-1)^{k-1}\big) = 2^{k+1} + (-1)^{k-1}\big(-1 + 2\big) = 2^{k+1} + (-1)^{k+1}.
$$

By strong induction the formula holds for all $n$. $\blacksquare$
```

## 1.2.6 Recursion in data: running totals and products of factors

```{prf:theorem} Running totals and telescoping products
:label: thm-running
Let $a_1, a_2, \dots$ be real numbers.

1. If $S_1 := a_1$ and $S_{k+1} := S_k + a_{k+1}$, then $S_n = a_1 + a_2 + \dots + a_n$ for every $n$.
2. If every $a_k \neq 0$ and $q_k := a_{k+1}/a_k$, then $a_{n+1} = a_1\, q_1 q_2 \cdots q_n$ for every $n$.
```

*Proof of 2.* For $n = 1$: $a_1 q_1 = a_1 \cdot \frac{a_2}{a_1} = a_2$. If $a_{k+1} = a_1 q_1 \cdots q_k$, then multiplying by $q_{k+1} = \frac{a_{k+2}}{a_{k+1}}$ gives $a_1 q_1 \cdots q_{k+1} = a_{k+1} \cdot \frac{a_{k+2}}{a_{k+1}} = a_{k+2}$. Part 1 is Exercise 3. $\blacksquare$

Part 2 explains the **average annual factor**. Over $m$ one-year steps, the factors multiply to $a_{m+1}/a_1$. The single constant factor $\bar q$ that gives the same overall change satisfies $\bar q^{\,m} = a_{m+1}/a_1$, so $\bar q = (a_{m+1}/a_1)^{1/m}$. This is a geometric mean, not an arithmetic one.

## 1.2.7 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Skipping the base case.** The inductive step for "$n = n + 3$" is valid, yet the statement is never true. Without a base case, the chain has no first link.

**Assuming what you want to prove.** The induction hypothesis is $P(k)$ for one arbitrary $k$, not "$P(n)$ for all $n$." Writing "assume the formula holds for all $n$" assumes the conclusion.

**Working backward from $P(k+1)$.** Starting with the equation $P(k+1)$ and simplifying it until you reach a true statement proves nothing unless every step can be reversed. Start from $P(k)$ (or from one side of $P(k+1)$) and move forward.

**An inductive step that secretly needs a larger $k$.** The "all horses are the same colour" argument (Exercise 11) has a step that works for $k \ge 2$ but fails at $k = 1$. Check that your step is valid for *every* $k$ from the base onward.

**Trusting a pattern.** $n^2 - n + 41$ is prime for $n = 1, \dots, 40$ and composite at $n = 41$. Computing many cases is evidence. It is not a proof.
```

## 1.2.8 Quick Check

1. In an induction proof, what exactly is assumed in the inductive step, and what is proved?
2. The statement $P(n)$: "$n^2 + n$ is even." Verify $P(1)$, and write the induction hypothesis in words.
3. Which version of induction would you use for a sequence defined by $y_{n+2} = 3y_{n+1} - y_n$?
4. True or false: if $P(k) \Rightarrow P(k+1)$ for every $k \in \N$ and $P(5)$ is true, then $P(n)$ is true for every $n \in \N$.

````{admonition} Answers to Quick Checks
:class: dropdown
1. We assume $P(k)$ for an arbitrary but fixed $k$ (in the base-$n_0$ version, $k \ge n_0$). We prove $P(k+1)$.
2. $1^2 + 1 = 2$ is even. Induction hypothesis: "$k^2 + k$ is even for this particular $k$."
3. Strong induction with two base cases, because each term uses the two before it.
4. False. We only get $P(n)$ for $n \ge 5$. For example, "$n \ge 5$" satisfies both hypotheses but fails at $n = 1$.
````

## 1.2.9 Now do it in Python

The dataset `data/cdc_wonder_infant_national_by_year_2007_2024.xlsx` holds U.S. national infant deaths, live births, and the rate per 1,000 live births for each year from 2007 to 2024, downloaded from CDC WONDER on 14 December 2026 {cite}`cdc_wonder_lbd`.

```python
import math
import pandas as pd
import sympy as sp

d = pd.read_excel("data/cdc_wonder_infant_national_by_year_2007_2024.xlsx",
                  sheet_name="national_by_year")
deaths = d["Deaths"].tolist()
rates = d["RatePer1000"].tolist()
n = len(deaths)

# 1. A running total defined recursively: S_1 = d_1, S_{k+1} = S_k + d_{k+1}
S = [deaths[0]]
for k in range(1, n):
    S.append(S[-1] + deaths[k])
print("S_n by recursion:", S[-1], "| by sum():", sum(deaths), "| equal:", S[-1] == sum(deaths))

# 2. Telescoping product: rate_n = rate_1 * q_1 * ... * q_{n-1}, where q_k = rate_{k+1}/rate_k
q = [rates[k + 1] / rates[k] for k in range(n - 1)]
print("rate_2024 =", rates[-1], "| rate_2007 * prod(q) =", round(rates[0] * math.prod(q), 10))

# 3. Years in which the rate went UP (q_k > 1)
up = [int(d["Year"][k + 1]) for k in range(n - 1) if q[k] > 1]
print("Years with an increase:", up)

# 4. Average annual factor and Bernoulli's inequality (1 + x)^m >= 1 + m x
m = n - 1                                  # 17 one-year steps, 2007 -> 2024
qbar = (rates[-1] / rates[0]) ** (1 / m)
x = qbar - 1
print("average annual factor:", round(qbar, 5), "| x =", round(x, 5))
print("(1+x)^17 =", round((1 + x) ** m, 5), ">= 1 + 17x =", round(1 + m * x, 5))

# 5. Evidence is not proof: n^2 - n + 41
first_fail = next(k for k in range(1, 100) if not sp.isprime(k * k - k + 41))
print("n^2 - n + 41 is prime for n = 1..", first_fail - 1, "; fails at n =", first_fail,
      "where the value is", first_fail**2 - first_fail + 41, "=", sp.factorint(first_fail**2 - first_fail + 41))

# 6. Checking a formula for many n is evidence; induction is proof
ok = all(sum(k * k for k in range(1, N + 1)) == N * (N + 1) * (2 * N + 1) // 6 for N in range(1, 2001))
print("sum of squares formula holds for N = 1..2000:", ok)
```

Output:

```text
S_n by recursion: 414194 | by sum(): 414194 | equal: True
rate_2024 = 5.52 | rate_2007 * prod(q) = 5.52
Years with an increase: [2015, 2021, 2022]
average annual factor: 0.98824 | x = -0.01176
(1+x)^17 = 0.81778 >= 1 + 17x = 0.80002
n^2 - n + 41 is prime for n = 1.. 40 ; fails at n = 41 where the value is 1681 = {41: 2}
sum of squares formula holds for N = 1..2000: True
```

**Reading the output.**

- The loop and `sum()` agree: 414,194 infant deaths in the United States from 2007 through 2024. {prf:ref}`thm-running` part 1 guarantees they *must* agree for any data, not just these.
- Multiplying the 17 year-to-year factors recovers the 2024 rate exactly, as part 2 of the theorem says.
- The rate rose in 2015, 2021 and 2022. Any claim that "the rate decreases every year" is false, and no inductive step could prove it.
- The geometric-mean factor is $\bar q \approx 0.98824$, a decline of about $1.18\%$ per year. With $x = \bar q - 1 \approx -0.01176 > -1$, Bernoulli's inequality predicts $(1 + x)^{17} \ge 1 + 17x$, and the numbers are $0.81778 \ge 0.80002$. The linear bound underestimates the compounded factor, and Bernoulli's inequality says it always will.
- The last two lines show the difference between evidence and proof. A formula can pass 2,000 checks and still need a proof. A polynomial can produce 40 primes in a row and then fail.

```{admonition} Data Science Connection
:class: tip
Recursion is how data pipelines are written: running totals, cumulative products of returns, exponential smoothing, and the update step of every iterative algorithm. Induction is how you *prove* such a pipeline does what it claims for inputs of any length, which no amount of testing can do. Also, a rate that "kept falling" in past data is a trend, not a theorem. The 2021–2022 increase in the national infant mortality rate is a reminder that public-health gains are not automatic and need to be monitored, which is the *Ethics* and *Communication* side of the AUC Data Science and Analytics Framework {cite}`auc_dsa_framework`.
```

```{admonition} Looking Ahead
:class: seealso
Section 1.3 uses induction to prove facts about finite sets, for example that a set with $n$ elements cannot be matched one-to-one with a set of $m \neq n$ elements. In Chapter 3, induction proves that sequences defined recursively are bounded or monotone, which is the input the Monotone Convergence Theorem needs.
```

## 1.2.10 Exercises

### Quick Check

1. Prove by induction that $1 + 4 + 7 + \dots + (3n - 2) = \dfrac{n(3n - 1)}{2}$ for all $n \in \N$.
2. Prove that $8$ divides $9^n - 1$ for every $n \in \N$.

````{admonition} Solution to Exercise 1
:class: dropdown
*Base:* $1 = \frac{1 \cdot 2}{2}$. *Step:* if the sum to $k$ terms is $\frac{k(3k-1)}{2}$, then adding $3(k+1) - 2 = 3k + 1$ gives $\frac{k(3k-1) + 2(3k+1)}{2} = \frac{3k^2 + 5k + 2}{2} = \frac{(k+1)(3k+2)}{2} = \frac{(k+1)(3(k+1) - 1)}{2}$.
````

### Basic Practice

3. Prove part 1 of {prf:ref}`thm-running`: the recursively defined $S_n$ equals $a_1 + \dots + a_n$.
4. Prove that $1 \cdot 1! + 2 \cdot 2! + \dots + n \cdot n! = (n+1)! - 1$ for all $n \in \N$. *(Hint: $(k+1)! \,(k+2) - (k+1)! = (k+1)\,(k+1)!$.)*
5. Find the smallest $n_0$ such that $n! > 3^n$ for all $n \ge n_0$, and prove your answer.

````{admonition} Solution to Exercise 5
:class: dropdown
Compute: $6! = 720 < 729 = 3^6$ and $7! = 5040 > 2187 = 3^7$, so $n_0 = 7$ (and $n! \le 3^n$ for $n \le 6$). *Step:* if $k \ge 7$ and $k! > 3^k$, then $(k+1)! = (k+1)\,k! > (k+1)\,3^k \ge 8 \cdot 3^k > 3^{k+1}$.
````

### Intermediate Practice

6. Prove that $n^3 - n$ is divisible by $6$ for all $n \in \N$.
7. Every integer $n \ge 12$ can be written as $n = 4a + 5b$ with integers $a, b \ge 0$. Prove this with strong induction. *(Hint: handle $n = 12, 13, 14, 15$ directly, then write $n + 1 = (n - 3) + 4$.)* Show also that $11$ cannot be written this way.
8. Let $z_1 := 1$ and $z_{n+1} := 2z_n + 1$. Guess a formula for $z_n$ from the first five terms, then prove it by induction.

### Proof practice

9. Prove {prf:ref}`thm-pmi-n0` from {prf:ref}`thm-pmi`.
10. Prove {prf:ref}`thm-strong` from {prf:ref}`thm-pmi` by applying ordinary induction to $T := \{n \in \N : \{1, \dots, n\} \subseteq S\}$.

### Valid or invalid argument?

11. *"Claim: in any group of $n$ horses, all horses have the same colour. Proof: true for $n = 1$. Assume it for groups of $k$ horses. Given $k + 1$ horses, remove horse A; the other $k$ share a colour. Put A back and remove horse B; again the remaining $k$ share a colour. The two groups overlap, so all $k + 1$ horses share a colour."* Find the exact value of $k$ at which the inductive step fails, and explain why.

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid** at $k = 1$, the step from $1$ horse to $2$. With $k + 1 = 2$ horses, removing A leaves $\{B\}$ and removing B leaves $\{A\}$. These two groups do **not** overlap, so nothing links A's colour to B's. For $k \ge 2$ the overlap argument is fine, but the chain is broken at its first link, so the conclusion does not follow.
````

### Counterexample hunt

12. Each statement below is true for several small $n$ but not for all. Find the first failure. (a) $n^2 + n + 41$ is prime. (b) $2^n \ge n^2$ for all $n \in \N$. (c) $n! \le 2^n \cdot n$ for all $n$.

````{admonition} Answers
:class: dropdown
(a) $n = 40$: $40^2 + 40 + 41 = 1681 = 41^2$. (b) $n = 3$: $8 < 9$. (c) $n = 6$: $720 > 2^6 \cdot 6 = 384$. (For $n \le 5$: $1 \le 2$, $2 \le 8$, $6 \le 24$, $24 \le 64$, $120 \le 160$.)
````

### Is it true?

13. Decide, and prove or disprove: (a) $3^n \ge 2^n + n$ for all $n \in \N$. (b) $n^2 \le 2^n$ for all $n \ge 4$.

### Python Practice

14. Using `national_by_year`, compute the running total of **births** two ways (a loop implementing the recursion, and `cumsum()`), and confirm they agree for every year.
15. Compute the arithmetic mean of the 17 factors $q_k$ and compare $r_1 \cdot (\text{arithmetic mean})^{17}$ with $r_{18}$. Explain, using {prf:ref}`thm-running`, why the geometric mean is the right "average factor."

### Challenge

16. Let $x_1 := 1$, $x_2 := 2$ and $x_{n+2} := \frac{x_{n+1} + 2x_n}{3}$. Use strong induction to prove $1 \le x_n \le 2$ for all $n$.
17. Prove that every natural number $n \ge 2$ is a product of one or more primes. Which version of induction do you need, and why?

````{admonition} Hint for Exercise 17
:class: dropdown
Strong induction. If $k + 1$ is not prime, then $k + 1 = ab$ with $2 \le a, b \le k$. You need the statement for $a$ and $b$, which are generally not equal to $k$.
````

## 1.2.11 Say it out loud

```{admonition} Say it out loud
:class: note
Explain induction to a classmate using a line of dominoes, and then explain what *each* of the following would mean in the domino picture: a missing base case; an inductive step that fails at only one value of $k$; and "the rate fell three years in a row, so it will keep falling." Finish by saying, in one sentence, why checking 2,000 cases on a computer is not a proof.
```

## 1.2.12 Summary

The Well-Ordering Property of $\N$ says every nonempty set of natural numbers has a least element. From it follows the Principle of Mathematical Induction: if $1 \in S$ and $k \in S$ implies $k + 1 \in S$, then $S = \N$. An induction proof has a base case and an inductive step, and the step proves the *implication* $P(k) \Rightarrow P(k+1)$ for arbitrary $k$. Induction can start at any $n_0$. Strong induction, which assumes all earlier cases, is equivalent to ordinary induction and suits recursions that look back more than one step. Bernoulli's inequality, $(1 + x)^n \ge 1 + nx$ for $x > -1$, is proved by induction and will be used often. Running totals and products of growth factors are recursive definitions, and induction proves they equal the closed forms. Applied to CDC data, the average annual factor of the national infant mortality rate from 2007 to 2024 is a geometric mean, about $0.988$. Finite data or many computed cases can suggest a pattern, but only a proof establishes it.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §1.2, "Mathematical Induction," pp. 12–16 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §1.5, "The Role of Proofs," pp. 19–25, which includes induction {cite}`davidson_donsig_2002`.
