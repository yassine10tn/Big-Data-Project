import sys

current_carrier = None
total_delay = 0.0
count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    parts = line.split('\t')
    if len(parts) != 2:
        continue
    
    carrier, delay = parts[0], parts[1]
    
    if current_carrier == carrier:
        total_delay += float(delay)
        count += 1
    else:
        if current_carrier:
            avg_delay = total_delay / count
            print("{}\t{:.2f}".format(current_carrier, avg_delay))
        
        current_carrier = carrier
        total_delay = float(delay)
        count = 1

if current_carrier:
    avg_delay = total_delay / count
    print("{}\t{:.2f}".format(current_carrier, avg_delay))