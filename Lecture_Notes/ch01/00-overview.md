# Chapter 1 · Preliminaries

Every later chapter is written in the language of sets and functions, and every later proof uses the habits this chapter builds: say exactly what must be shown, then show it one justified step at a time.

**Sections**

- **Section 1.1, Sets and Functions.** Set operations, De Morgan's laws, functions as sets of ordered pairs, direct and inverse images, injective, surjective and bijective functions, inverses, composition, and restriction.
- **Section 1.2, Mathematical Induction.** The Well-Ordering Property of $\N$ and proof by induction, in its ordinary and strong forms.
- **Section 1.3, Finite and Infinite Sets.** Counting with bijections: finite, countable and uncountable sets, and why $\Q$ is countable.

**Data thread.** This chapter uses CDC WONDER Linked Birth / Infant Death records. A public-health table is a function: each key (year, group) goes to a number, and some keys are missing or suppressed. Seeing the table this way makes precise ideas out of things analysts do every day, such as filtering (an inverse image), listing distinct values (a direct image), and checking for duplicate keys (testing whether a relation is a function).

## Chapter objectives

**You will understand**

- why a definition in analysis must be exact, and how a set equality or a property of a function is proved from its definition;
- that a function is determined by its domain and its set of ordered pairs, not by a formula;
- how counting infinite sets differs from counting finite ones.

**You will be able to**

- prove set identities by showing two inclusions, in two-column and paragraph form;
- compute direct and inverse images, and decide whether a function is injective, surjective or bijective;
- write a correct induction proof, including the base case and the inductive step;
- build a bijection to show that two sets have the same cardinality;
- treat a data table as a function in Python, and explain how missing or reclassified keys change its domain.
