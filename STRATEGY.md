# STRATEGY.md — why this line wins

## The entry (48 characters)

```python
print(1-__import__('math').perm(365,23)/365**23)
```

It prints `0.5072972343239854`: with 23 people in a room, the chance two
share a birthday is over 50%.

## Why it wins under the judge's criteria (in the judge's own order)

**1. Surprising AND useful — the top criterion.** Most one-liners in this
field are one or the other: a cute trick, or a handy snippet. This line is
both. The surprise is the most famous counterintuitive result in
probability — intuition says ~6% (23/365), reality is over half — and the
usefulness is a real, reusable formula: `1 − P(n,k)/n^k` is the exact
probability that k draws from n values collide. It generalises directly:
swap 365 for a hash space and you have the birthday attack, the reason a
64-bit hash is only worth 32 bits of collision resistance. A reader can put
it to work; it is not a party trick with the numbers hard-coded.

**2. Surprise on first read.** The surprise is visible in the text itself:
the number `23` sitting next to the claim of "over half". Any reader who
knows Python can see what the line does — count the injective assignments
(`perm(365,23)`) against all assignments (`365**23`) — and the gap between
the small input and the large answer is the whole point. The trick is a
counting insight (count pairs, not people: 253 pairs among 23 people),
not a language stunt. There is no `exec`, no hidden multi-line string, no
obfuscation: one expression, one idea.

**3. Useful beyond the novelty.** It computes an exact probability, not an
approximation, and the formula is the standard one — a reader who needs
"how many samples until a collision is likelier than not?" can reuse it
verbatim by changing two numbers.

**4. Runs as written.** Verified by executing the line itself: it prints
`0.5072972343239854` instantly, stdlib only (`math.perm`, Python 3.8+),
no input, no files, no network, deterministic output. 48 characters, well
inside the 1–500 gate.

**5. Tight and legible.** Every character earns its place: `perm` does the
falling-factorial work in four letters, `365**23` is the denominator, and
the whole line reads as a single sentence — "one minus the chance all 23
birthdays differ". A reader who knows Python follows it without effort.

## Candidates drafted, run, and rejected

All seven were actually executed with `python3` before scoring (5 = best):

| # | Candidate | Result | S+U | Surprise | Useful | Runs | Tight | Total | Why it lost |
|---|-----------|--------|-----|----------|--------|------|-------|-------|-------------|
| A | **Birthday paradox (chosen)** — `print(1-__import__('math').perm(365,23)/365**23)` | 0.5072972343239854 | 5 | 5 | 4 | 5 | 5 | **24** | — |
| B | Basel problem π — `print((6*sum(1/i**2 for i in range(1,100000)))**.5)` | 3.1415831042309477 | 4 | 4 | 3 | 5 | 5 | 21 | Beautiful Euler result, but "compute π" is the most crowded one-liner category (Leibniz, Monte Carlo); computing a constant is a demo more than a tool. |
| C | 100 doors — `print([d for d in range(1,101)if sum(d%p==0 for p in range(1,d+1))%2])` | [1, 4, 9, 16, 25, 36, 49, 64, 81, 100] | 4 | 4 | 3 | 5 | 4 | 20 | Elegant (a door stays open iff it has an odd number of divisors, i.e. is a square), but the "aha" needs a two-step inference and it solves a puzzle, not a job. |
| E | Flatten via self-application — `print((lambda f:f(f,[1,[2,[3,4],5],6]))(lambda s,x:[i for e in x for i in(s(s,e)if isinstance(e,list)else[e])]))` | [1, 2, 3, 4, 5, 6] | 4 | 4 | 4 | 5 | 3 | 20 | A real daily tool and a genuine trick (recursion with no named function), but the surprise is a technique, not a result, and flatten one-liners are common. |
| F | N-Queens diagonal trick — `print(next(p for p in __import__('itertools').permutations(range(8))if len({p[i]+i for i in range(8)})==8==len({p[i]-i for i in range(8)})))` | (0, 4, 7, 5, 2, 6, 1, 3) | 4 | 4 | 3 | 5 | 3 | 19 | The diagonal-distinctness insight is real, but 140 characters, dense, and the output is an opaque tuple. |
| G | Wilson's theorem primes — `print([p for p in range(2,30) if (__import__('math').factorial(p-1)+1)%p==0])` | [2, 3, 5, 7, 11, 13, 17, 19, 23, 29] | 4 | 4 | 2 | 5 | 4 | 19 | A beautiful theorem (p prime ⟺ (p−1)! ≡ −1 mod p), but O(n!) — unusable in practice, so it reads as a stunt, not a tool. |
| D | Levenshtein via self-application — `print((lambda f:f(f,'kitten','sitting'))(lambda s,a,b:len(b)if not a else len(a)if not b else min(s(s,a[1:],b)+1,s(s,a,b[1:])+1,s(s,a[1:],b[1:])+(a[0]!=b[0]))))` | 3 | 4 | 4 | 2 | 4 | 2 | 16 | Real algorithm, real trick, but naive recursion is O(3^n) — it would hang on real inputs — and at 160 dense characters it is the least legible. |

A considered variant of the winner, `print(1-__import__('math').prod((365-i)/365 for i in range(23)))`
(60 chars), spells out the product form of the same formula. The `perm`
version was chosen: it is 12 characters tighter, and `P(365,23)` states the
counting idea — injective assignments over all assignments — more directly.
