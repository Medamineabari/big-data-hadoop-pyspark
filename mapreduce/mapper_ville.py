#!/usr/bin/env python3
import sys
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t')
    if len(parts) != 6:
        continue
    try:
        ville   = parts[2].strip()
        montant = float(parts[4])
        print('%s\t%.2f' % (ville, montant))
    except (ValueError, IndexError):
        continue
