"""compare_sieve.py -- compare the separately written sieve output with the main program's (allowed-jbar counts per prime are
independent of the choice of S-unit generators, so they must agree exactly)."""
import re, sys

def mine(fn):
    d = {}
    for line in open(fn):
        m = re.match(r"l = (\d+) \(informative places, degrees (\[[^\]]*\]).*?allowed for sigma: (\d+) ?(\[[^\]]*\])?", line)
        if m:
            l = int(m.group(1))
            ctrl = re.findall(r"allowed: (True|False)", line)
            agree = re.findall(r"sigma_0: (True|False|n/a)", line)
            methB = re.findall(r"method B agrees on squarefree jbar: (True|False)", line)
            d[l] = (int(m.group(3)), m.group(4), ctrl, agree, methB)
    return d

def author864(fn):
    d = {}
    for line in open(fn):
        m = re.match(r"l = (\d+) \(degrees of places with 5 \| N\(w\)-1: (\[[^\]]*\])\): allowed for sigma: (\d+) ?(\[[^\]]*\])?; control j = -216 mod l = (\d+) allowed: (\d)", line)
        if m:
            d[int(m.group(1))] = (int(m.group(3)), m.group(4), m.group(6))
    return d

def author96(fn):
    d = {}
    for line in open(fn):
        m = re.match(r"l = (\d+) .*tuple \[2, 3\] -> (\d+) allowed ?(\[[^\]]*\])? tuple \[12, 6\] -> (\d+) allowed ?(\[[^\]]*\])?;", line)
        if m:
            ctrl = re.findall(r"allowed: (\d)", line)
            d[int(m.group(1))] = (int(m.group(4)), m.group(5), ctrl, int(m.group(2)))
    return d

A = author864('output/sieve864a1.out'); M = mine('second-compute/sieve_864a1.out')
print("864a1: primes in both:", len(set(A) & set(M)), "main only:", sorted(set(A) - set(M)), "second only:", sorted(set(M) - set(A)))
bad = 0
for l in sorted(set(A) & set(M)):
    a, m = A[l], M[l]
    same = (a[0] == m[0]) and (a[1] is None or m[1] is None or a[1].replace(' ', '').replace('"', '') == m[1].replace(' ', '').replace("'", ''))
    if not same:
        bad += 1
        print("  DIFFERENT at l =", l, "main", a, "second computation", m)
print("  864a1 allowed-count disagreements:", bad)
print("  second computation: control passes at all primes:", all(all(c == 'True' for c in M[l][2]) for l in M), "; f_T(P0) symbols = sigma_0 symbols:", all(all(x in ('True', 'n/a') for x in M[l][3]) for l in M), "; method B agrees:", all(all(x == 'True' for x in M[l][4]) for l in M))
print("  primes with 0 allowed (second):", [l for l in M if M[l][0] == 0], " (main):", [l for l in A if A[l][0] == 0])

A = author96('output/sieve96.out'); M = mine('second-compute/sieve_96a1.out')
print("96a1: primes in both:", len(set(A) & set(M)), "main only:", sorted(set(A) - set(M)), "second only:", sorted(set(M) - set(A)))
bad = 0
for l in sorted(set(A) & set(M)):
    a, m = A[l], M[l]
    same = (a[0] == m[0]) and (a[1] is None or m[1] is None or a[1].replace(' ', '').replace('"', '') == m[1].replace(' ', '').replace("'", ''))
    if not same:
        bad += 1
        print("  DIFFERENT at l =", l, "main", a, "second computation", m)
print("  96a1 allowed-count disagreements:", bad)
print("  second computation: controls pass at all primes:", all(all(c == 'True' for c in M[l][2]) for l in M), "; f_T(P0) symbols = sigma_0 symbols:", all(all(x in ('True', 'n/a') for x in M[l][3]) for l in M), "; method B agrees:", all(all(x == 'True' for x in M[l][4]) for l in M))
print("  primes with 0 allowed (second):", [l for l in M if M[l][0] == 0], " (main):", [l for l in A if A[l][0] == 0])
