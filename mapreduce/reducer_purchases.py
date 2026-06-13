#!/usr/bin/env python3
import sys
current_key = None
total       = 0.0
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t')
    if len(parts) != 2:
        continue
    key, val_str = parts
    try:
        val = float(val_str)
    except ValueError:
        continue
    if current_key and key != current_key:
        print('%s\t%.2f' % (current_key, total))
        total = 0.0
    current_key = key
    total += val
if current_key:
    print('%s\t%.2f' % (current_key, total))
