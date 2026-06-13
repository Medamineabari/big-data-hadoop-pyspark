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
        categorie = parts[3].strip()
        montant   = float(parts[4])
        print('%s\t%.2f' % (categorie, montant))
    except (ValueError, IndexError):
        continue
