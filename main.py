import os
import sys
import bisect
t, = os.listdir('/input')
sys.stdout = open(f'/output/{t[:-2]}out', 'w')
for line in list(open(f'/input/{t}'))[2::2]:
    rows = []
    for number in [int(token) for token in line.split()]:
        start = bisect.bisect(rows, number - 1)
        rows[start:start + 1] = number,
    print(len(rows))