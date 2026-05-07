import sys

next(sys.stdin)

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    parts = line.split(',')
    
    try:
        carrier = parts[1]
        delay = parts[14]
        
        if delay and delay != "":
            print("{}\t{}".format(carrier, delay))
    except (IndexError, ValueError):
        continue