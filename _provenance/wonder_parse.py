"""Parse a WONDER response XML data-table into CSV rows (carrying forward row-spanned labels)."""
import re, sys, csv
t = open(sys.argv[1]).read()
tab = t[t.find("<data-table"):t.find("</data-table>")]
rows = re.findall(r"<r>(.*?)</r>", tab, re.S)
ncols = int(sys.argv[3])  # number of grouping columns
w = csv.writer(open(sys.argv[2], "w", newline=""))
carry = [None]*ncols; spans = [0]*ncols
for r in rows:
    cells = re.findall(r"<c ([^/]*)/>", r)
    if any('c="' in c for c in cells) or any('dt="' in c for c in cells):
        continue  # totals rows
    labs = []; vals = []
    for c in cells:
        l = re.search(r'l="([^"]*)"', c); v = re.search(r'\bv="([^"]*)"', c); rs = re.search(r'\br="(\d+)"', c)
        if l: labs.append((l.group(1), int(rs.group(1)) if rs else 1))
        elif v: vals.append(v.group(1))
    k = ncols - len(labs)
    for i, (lab, span) in enumerate(labs):
        carry[k+i] = lab
    w.writerow(carry + vals)
print("rows", len(rows))
