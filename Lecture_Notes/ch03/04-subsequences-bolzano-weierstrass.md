# 3.4 · Subsequences and the Bolzano–Weierstrass Theorem

<!--PHOTO-->
```{figure} figures/photo_0304.jpg
:alt: The same tree in winter, spring, autumn and summer
:width: 53%
:align: center

Photo: jois, CC BY-SA 4.0, via Wikimedia Commons.
```
<!--/PHOTO-->





Daily temperatures go up and down with the seasons and never settle to a limit. Yet if we look only at July 15 of each year, or only at January 15, we see two different, much steadier sequences. Picking out terms like this produces a **subsequence**. This section shows that subsequences detect divergence, that every sequence contains a monotone subsequence, and that every *bounded* sequence has a convergent subsequence: the Bolzano–Weierstrass Theorem.

## 3.4.0 Objectives

**You will understand**

- what a subsequence is, and why its indices must strictly increase;
- why every subsequence of a convergent sequence has the same limit;
- the idea of a "peak," and why every sequence has a monotone subsequence;
- the Bolzano–Weierstrass Theorem, and the limit superior and limit inferior of a bounded sequence.

**You will be able to**

- prove that a sequence diverges by finding two subsequences with different limits, or one unbounded subsequence;
- prove the Bolzano–Weierstrass Theorem from the Monotone Subsequence Theorem;
- find $\limsup$ and $\liminf$ of simple sequences;
- extract seasonal subsequences, peaks and long monotone subsequences from daily data in Python.

## 3.4.1 Motivation: a seasonal sequence

The daily maximum temperature at Atlanta's airport from 2015 to 2024 is a sequence of 3,653 terms. It swings between winter and summer, so a model of it as an infinite sequence would not converge. But its January 15 values average about $12.9^\circ$C and its July 15 values about $33.1^\circ$C {cite}`ghcnd_v3`. If two "slices" of a sequence settle near different values, the whole sequence cannot have a limit. That is the first use of subsequences. The second is the reverse: even a sequence that does not converge may have slices that do.

## 3.4.2 Subsequences

```{prf:definition} Subsequence
:label: def-subsequence
Let $X = (x_n)$ be a sequence and let $n_1 < n_2 < \cdots < n_k < \cdots$ be a strictly increasing sequence of natural numbers. The sequence $X' = (x_{n_k} : k \in \N)$ is a **subsequence** of $X$.
```

By induction, $n_k \ge k$ for every $k$. Examples of subsequences of $(\frac1n)$ are $(\frac{1}{2k})$, $(\frac{1}{k!})$ and any tail. The sequence $(\frac12, \frac11, \frac14, \frac13, \ldots)$ is *not* a subsequence, because the indices are out of order.

```{prf:theorem} Subsequences of a convergent sequence
:label: thm-subseq-limit
If $x_n \to x$, then every subsequence of $(x_n)$ also converges to $x$.
```

*Proof.* Given $\varepsilon > 0$, choose $K$ with $|x_n - x| < \varepsilon$ for $n \ge K$. If $k \ge K$, then $n_k \ge k \ge K$, so $|x_{n_k} - x| < \varepsilon$. $\blacksquare$

## 3.4.3 Divergence criteria

```{prf:theorem} Divergence criteria
:label: thm-divergence-criteria
A sequence $(x_n)$ diverges if either of the following holds:

1. it has two convergent subsequences with different limits;
2. it is unbounded.
```

Part 1 follows from {prf:ref}`thm-subseq-limit` and uniqueness of limits, and part 2 from {prf:ref}`thm-conv-bounded`.

```{prf:example} Divergence by subsequences
:label: ex-diverge-subseq
For $x_n = (-1)^n + \frac1n$, the even-indexed terms $1 + \frac{1}{2k} \to 1$ and the odd-indexed terms $-1 + \frac{1}{2k-1} \to -1$. So $(x_n)$ diverges.
```

## 3.4.4 Monotone subsequences and Bolzano–Weierstrass

```{prf:definition} Peak
:label: def-peak
The term $x_m$ is a **peak** of $(x_n)$ if $x_m \ge x_n$ for every $n \ge m$: no later term is larger.
```

```{prf:theorem} Monotone Subsequence Theorem
:label: thm-monotone-subseq
Every sequence of real numbers has a monotone subsequence.
```

| Step | Statement | Reason |
|---|---|---|
| 1 | **Case 1:** $(x_n)$ has infinitely many peaks, at indices $m_1 < m_2 < \cdots$. | Assumption |
| 2 | $x_{m_1} \ge x_{m_2} \ge \cdots$, so $(x_{m_k})$ is a decreasing subsequence. | Each $x_{m_k}$ is a peak and $m_{k+1} > m_k$ |
| 3 | **Case 2:** there are finitely many peaks, all at indices less than some $s_1$. | Assumption |
| 4 | $x_{s_1}$ is not a peak, so some $s_2 > s_1$ has $x_{s_2} > x_{s_1}$. | Definition of peak |
| 5 | Repeating, we get $s_1 < s_2 < \cdots$ with $x_{s_1} < x_{s_2} < \cdots$, an increasing subsequence. | Induction: no $x_{s_k}$ is a peak |

$\blacksquare$

```{prf:theorem} Bolzano–Weierstrass Theorem
:label: thm-bolzano-weierstrass
Every bounded sequence of real numbers has a convergent subsequence.
```

*Proof.* By {prf:ref}`thm-monotone-subseq`, the bounded sequence has a monotone subsequence. That subsequence is bounded, so it converges by the Monotone Convergence Theorem. $\blacksquare$

A second proof uses the Nested Intervals Property of Section 2.5: halve an interval containing all terms, keep a half that contains infinitely many terms, and pick one term from each successive interval. Both proofs rely on completeness.

```{prf:theorem} Convergence through subsequences
:label: thm-all-subseq
Let $(x_n)$ be bounded. If every convergent subsequence of $(x_n)$ has the same limit $x$, then $x_n \to x$.
```

*Proof sketch.* If not, there is $\varepsilon_0 > 0$ and a subsequence that stays at distance at least $\varepsilon_0$ from $x$. That subsequence is bounded, so by Bolzano–Weierstrass it has a convergent sub-subsequence, whose limit is at distance at least $\varepsilon_0$ from $x$, a contradiction. $\blacksquare$

## 3.4.5 Limit superior and limit inferior

For a bounded sequence $(x_n)$, the tail suprema $u_m := \sup\{x_n : n \ge m\}$ form a decreasing bounded sequence, and the tail infima $w_m := \inf\{x_n : n \ge m\}$ form an increasing bounded sequence. Both converge by the Monotone Convergence Theorem.

```{prf:definition} Limit superior and inferior
:label: def-limsup
For a bounded sequence $(x_n)$,

$$
\limsup x_n := \lim_{m \to \infty} \sup\{x_n : n \ge m\}, \qquad \liminf x_n := \lim_{m \to \infty} \inf\{x_n : n \ge m\}.
$$
```

One can show that $\limsup x_n$ is the largest limit of a convergent subsequence, and $\liminf x_n$ is the smallest. A bounded sequence converges if and only if $\limsup x_n = \liminf x_n$, and then both equal the limit. For $x_n = (-1)^n + \frac1n$, $\limsup x_n = 1$ and $\liminf x_n = -1$.

## 3.4.6 Common mistakes

```{admonition} Common Mistakes
:class: warning
**Indices out of order.** A subsequence keeps the original order; the indices strictly increase. Rearranging terms does not give a subsequence.

**One convergent subsequence proves nothing about the sequence.** $((-1)^n)$ has the constant subsequence $1, 1, 1, \ldots$, but diverges.

**Bolzano–Weierstrass needs boundedness.** $(n)$ has no convergent subsequence.

**Confusing $\limsup$ with $\sup$.** For $x_n = \frac1n$, $\sup\{x_n\} = 1$ but $\limsup x_n = 0$. The $\limsup$ ignores any finite number of terms.

**Thinking peaks must be "local maxima."** A peak must be at least as large as *every* later term, not only its neighbours.
```

## 3.4.7 Quick Check

1. Is $(x_{k^2})$ a subsequence of $(x_n)$? Is $(x_{\lfloor k/2 \rfloor + 1})$?
2. Find two subsequences of $x_n = \cos\left(\frac{n\pi}{2}\right)$ with different limits.
3. Find $\limsup$ and $\liminf$ of $x_n = (-1)^n \frac{n}{n + 1}$.
4. What are the peaks of $x_n = \frac1n$? Of $x_n = n$?

````{admonition} Answers to Quick Checks
:class: dropdown
1. Yes ($k^2$ is strictly increasing). No: the index $\lfloor k/2 \rfloor + 1$ takes the values $1, 2, 2, 3, 3, \ldots$, which repeat.
2. $x_{4k} = 1$ and $x_{4k+2} = -1$ (also $x_{2k+1} = 0$).
3. $1$ and $-1$.
4. Every term of $\frac1n$ is a peak. $(n)$ has no peaks.
````

## 3.4.8 Now do it in Python

```python
import bisect, math
import pandas as pd

d = pd.read_excel("data/noaa_ghcnd_atlanta_USW00013874.xlsx", sheet_name="daily_2015_2024")
T = d.TMAX_C.tolist()
n = len(T)

# 1. Two subsequences of the daily TMAX sequence: January 15 and July 15 of each year
jan = d[(d.Date.dt.month == 1) & (d.Date.dt.day == 15)].TMAX_C.tolist()
jul = d[(d.Date.dt.month == 7) & (d.Date.dt.day == 15)].TMAX_C.tolist()
print("Jan 15 subsequence:", jan, "| mean", round(sum(jan) / len(jan), 2))
print("Jul 15 subsequence:", jul, "| mean", round(sum(jul) / len(jul), 2))

# 2. Peaks: x_m is a peak if x_m >= x_k for every k > m
peaks, best = [], -math.inf
for m in range(n - 1, -1, -1):
    if T[m] >= best:
        peaks.append(m)
        best = T[m]
peaks.reverse()
print("number of peaks:", len(peaks), "| first peak:", d.Date[peaks[0]].date(), T[peaks[0]],
      "| peak values (non-increasing):", [T[m] for m in peaks][:8], "...")

# 3. Longest non-decreasing and non-increasing subsequences (patience sorting)
def longest_nondecreasing(seq):
    tails = []
    for v in seq:
        i = bisect.bisect_right(tails, v)
        tails[i:i + 1] = [v]
    return len(tails)
up, down = longest_nondecreasing(T), longest_nondecreasing([-v for v in T])
print(f"n = {n}, sqrt(n) = {math.sqrt(n):.1f}, longest non-decreasing subsequence: {up}, longest non-increasing: {down}")

# 4. Subsequential limits of x_n = (-1)^n + 1/n and of sin(n)
x = lambda k: (-1) ** k + 1 / k
print("x_(2k) at k = 10, 1000:", [round(x(2 * k), 6) for k in (10, 1000)], "| x_(2k-1):", [round(x(2 * k - 1), 6) for k in (10, 1000)])
record, hits = -2.0, []
for k in range(1, 400000):
    s = math.sin(k)
    if s > record:
        record = s
        hits.append((k, f"{1 - s:.2e}"))
print("indices where sin(k) sets a new high (k, 1 - sin k):", hits[-6:])
```

Output:

```text
Jan 15 subsequence: [3.9, 10.6, 22.8, 9.4, 7.8, 22.2, 13.3, 8.3, 14.4, 16.1] | mean 12.88
Jul 15 subsequence: [31.7, 33.3, 32.2, 32.2, 34.4, 32.8, 32.2, 32.8, 33.9, 35.6] | mean 33.11
number of peaks: 19 | first peak: 2016-06-25 37.8 | peak values (non-increasing): [37.8, 37.8, 37.8, 36.7, 36.1, 35.6, 33.9, 30.6] ...
n = 3653, sqrt(n) = 60.4, longest non-decreasing subsequence: 208, longest non-increasing: 206
x_(2k) at k = 10, 1000: [1.05, 1.0005] | x_(2k-1): [-0.947368, -0.9995]
indices where sin(k) sets a new high (k, 1 - sin k): [(49689, '2.11e-08'), (50399, '1.05e-08'), (51109, '3.61e-09'), (51819, '3.03e-10'), (156522, '1.36e-10'), (260515, '3.40e-12')]
```

**Reading the output.**

- The January 15 and July 15 subsequences have means of about $12.9^\circ$C and $33.1^\circ$C. The July values stay in a narrow range ($31.7$ to $35.6$), while the January values vary much more. In a model of the daily series as an infinite sequence, subsequences that settle at different levels force divergence ({prf:ref}`thm-divergence-criteria`).
- Over the finite record, there are 19 peaks. The first is 2016-06-25 at $37.8^\circ$C, and the peak values decrease, as in Case 1 of {prf:ref}`thm-monotone-subseq`. In a finite sequence the last term is always a peak, so the infinite-case argument applies only to models.
- The longest non-decreasing subsequence has 208 terms and the longest non-increasing has 206. A theorem of Erdős and Szekeres guarantees a monotone subsequence of length at least about $\sqrt n \approx 60$ in *any* sequence of $n$ terms. The seasonal cycle gives much longer ones.
- For $\sin k$, the indices at which a new high is set give an increasing subsequence whose distance from $1$ falls to $3.4 \times 10^{-12}$ by $k = 260{,}515$. This is consistent with $\limsup \sin k = 1$, which is true but needs a proof that uses the irrationality of $\pi$ (not covered here).

```{admonition} Data Science Connection
:class: tip
**Slicing a series.** Taking every 7th day, every January, or every 12th month are subsequences. Analysts slice seasonal data this way to compare like with like, for example "same month last year" comparisons in sales or prices.

**Sub-sampling and convergence.** In machine learning, training methods produce sequences of parameter estimates. Even when the full sequence does not converge (for example, it cycles), a bounded sequence has convergent subsequences, which is the starting point of many convergence proofs for stochastic algorithms.

**Peaks are "all-time-ahead highs."** A day is a peak if no later day in the record is hotter. Peaks are the reverse-time version of records.
```

```{admonition} Looking Ahead
:class: seealso
Section 3.5 uses Bolzano–Weierstrass to prove the Cauchy Criterion: a sequence converges exactly when its terms get close to *each other*. Bolzano–Weierstrass returns in Chapter 5, in the proof that a continuous function on a closed bounded interval attains a maximum.
```

## 3.4.9 Exercises

### Quick Check

1. Show that $x_n = \sin\left(\frac{n\pi}{4}\right)$ diverges.
2. Find a subsequence of $x_n = n(-1)^n$ that tends to $+\infty$ and one that tends to $-\infty$ (as in Section 3.6).

````{admonition} Answers
:class: dropdown
1. $x_{8k} = 0$ and $x_{8k+2} = 1$ for all $k$, so two subsequences have limits $0$ and $1$. 2. $x_{2k} = 2k$ and $x_{2k-1} = -(2k - 1)$.
````

### Basic Practice

3. Prove that if $(x_{2k})$ and $(x_{2k-1})$ both converge to $x$, then $x_n \to x$.
4. Show that $x_n = \left(1 + \frac{1}{n^2}\right)^{n^2}$ converges, and find its limit, using {prf:ref}`thm-subseq-limit`.
5. Let $x_n = n^{(-1)^n}$. Is $(x_n)$ bounded? Find a convergent subsequence.
6. Find $\limsup$ and $\liminf$ of $x_n = \frac{1 + (-1)^n n}{n}$.

````{admonition} Solution to Exercise 4
:class: dropdown
$(x_n)$ is the subsequence $(e_{n^2})$ of $e_m = (1 + \frac1m)^m$, with indices $m = n^2$ strictly increasing. Since $e_m \to e$ (Section 3.3), $x_n \to e$.
````

### Intermediate Practice

7. Give the nested-intervals proof of the Bolzano–Weierstrass Theorem in full.
8. Prove that a bounded sequence $(x_n)$ converges if and only if $\limsup x_n = \liminf x_n$.
9. Let $(x_n)$ be bounded and $s := \sup\{x_n\}$. If $s \notin \{x_n\}$, show that some subsequence converges to $s$.
10. Prove {prf:ref}`thm-all-subseq` in full.

### Valid or invalid argument?

11. *"Claim: $x_n = \sin n$ converges. Proof: $(x_n)$ is bounded by 1, so by Bolzano–Weierstrass it converges."* Valid?

````{admonition} Solution to Exercise 11
:class: dropdown
**Invalid.** Bolzano–Weierstrass gives a convergent *subsequence*, not convergence of the whole sequence. In fact $(\sin n)$ diverges.
````

### Counterexample hunt

12. Find a sequence with a subsequence converging to each of $0$, $1$ and $2$, and no other subsequential limits. Then find a sequence with a subsequence converging to every number in $[0, 1]$.

### Is it true?

13. Decide, and prove or disprove: (a) an unbounded sequence has no convergent subsequence; (b) if every subsequence of $(x_n)$ has a convergent subsequence, then $(x_n)$ is bounded; (c) $\limsup (x_n + y_n) = \limsup x_n + \limsup y_n$ for bounded sequences.

### Python Practice

14. For the daily TMAX series, compute the subsequence for the 15th of each month across all years. Group it by month and report each month's mean. Which months behave like "different limits"?
15. Write a function that computes the tail suprema $u_m = \max\{x_n : m \le n \le N\}$ of a finite sequence in one backward pass. Apply it to daily TMAX and explain why the result is a decreasing sequence.

### Challenge

16. Prove that $\limsup x_n$ is the largest subsequential limit of a bounded sequence $(x_n)$.
17. Show that every real sequence has a monotone subsequence that either converges or tends to $\pm\infty$.

## 3.4.10 Say it out loud

```{admonition} Say it out loud
:class: note
Explain to a classmate why the January 15 and July 15 temperatures, viewed as two subsequences, show that the daily temperature does not have a limit. Then explain the "peak" idea in the proof that every sequence has a monotone subsequence, using a picture of a mountain range seen from the right.
```

## 3.4.11 Summary

A subsequence takes terms in their original order with strictly increasing indices. Every subsequence of a convergent sequence has the same limit, so two subsequences with different limits, or an unbounded sequence, prove divergence. Using peaks, every sequence has a monotone subsequence, and so every bounded sequence has a convergent subsequence (Bolzano–Weierstrass). The $\limsup$ and $\liminf$ of a bounded sequence are its largest and smallest subsequential limits, and they agree exactly when the sequence converges. In data, slicing a series by season gives subsequences.

*Parallel reading:* Bartle & Sherbert, *Introduction to Real Analysis*, 4th ed., §3.4, "Subsequences and the Bolzano–Weierstrass Theorem," pp. 78–85 {cite}`bartle_sherbert_2011`. Davidson & Donsig, *Real Analysis with Real Applications*, §2.6, "Subsequences," pp. 51–55, including the Bolzano–Weierstrass Theorem (2.6.4) {cite}`davidson_donsig_2002`.
