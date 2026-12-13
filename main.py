import os, bisect, sys
x, = os.listdir('/input')
sys.stdout = open('/output/'+x[:-2]+'out', 'w')
for line in list(open('/input/'+x))[2::2]:
    rows = []
    for value in [int(token) for token in line.split()]:
        start = bisect.bisect(rows, value-1)
        rows[start:start + 1] = value,
    print(len(rows))