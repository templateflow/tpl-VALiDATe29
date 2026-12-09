"""Write the label table of tpl-VALiDATe29's atlas from the authors' label list.

The authors' list, VALiDATe-labels.txt of VALiDATe29.zip (their NITRC project,
https://www.nitrc.org/projects/validate29/), has three sections (Gray Matter, White Matter,
Other) and one label per line: its value, its name and, on most lines, an abbreviation, with a
note in parentheses on some of them. This script writes one row per label with the columns
label, tissue (GM, WM or Other, by section), abbreviation, name and comment (the note), and
n/a where a line has no abbreviation or note. Lines that start with "Not used" become rows
named not_used.

The version of this script committed in December 2021 could not run (it wrote a table `df`
that it never defined), and it split the lines of labels 30 and 41, whose note comes before
the abbreviation, at the wrong places. This version reproduces the table of December 2021,
rows 30 and 41 included, with two corrections. Label 54, which the list names
r_inferior_longitudinal_fasciculus_branch_II with the abbreviation of branch I (ILFI), is the
right twin of label 53 (l_inferior_longitudinal_fasciculus_branch_I); branch II has labels 75
and 76. Labels 96 and 97 (claustrum) have no abbreviation in the list, only the note
"(extend)", which the table of 2021 also gave as their abbreviation: it is now n/a.

Usage: python convert_labels.py VALiDATe-labels.txt tpl-VALiDATe29_atlas-VALiDATe_dseg.tsv
"""

import sys
from pathlib import Path

SECTIONS = {'Gray Matter': 'GM', 'White Matter': 'WM', 'Other': 'Other'}
CORRECTIONS = {54: {'name': 'r_inferior_longitudinal_fasciculus_branch_I'}}
COLUMNS = ('label', 'tissue', 'abbreviation', 'name', 'comment')

src, out = sys.argv[1:3]
rows, tissue = [], None
for line in Path(src).read_text(encoding='utf-8').splitlines():
    text = line.strip()
    if not text:
        continue
    if text in SECTIONS:
        tissue = SECTIONS[text]
        continue
    value, rest = text.split(' ', 1)
    comment = 'n/a'
    if '(' in rest:
        rest, note = rest.split('(', 1)
        note, _, after = note.partition(')')
        comment = note.strip()
        rest = f'{rest} {after.replace(")", "")}'
    words = rest.split()
    if ' '.join(words).lower().startswith('not used'):
        name, abbreviation = 'not_used', 'n/a'
    elif len(words) == 1:
        name, abbreviation = words[0], 'n/a'
    else:
        name, abbreviation = '_'.join(words[:-1]), words[-1]
    row = {'label': int(value), 'tissue': tissue, 'abbreviation': abbreviation, 'name': name,
           'comment': comment}
    row.update(CORRECTIONS.get(row['label'], {}))
    rows.append(row)

with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\t'.join(COLUMNS) + '\n')
    for row in rows:
        f.write('\t'.join(str(row[c]) for c in COLUMNS) + '\n')
