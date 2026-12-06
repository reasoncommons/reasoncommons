import csv
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

work, target, pdf = map(Path, sys.argv[1:])
images = target / 'images'
source = target / 'source'
images.mkdir(parents=True, exist_ok=True)
source.mkdir(exist_ok=True)
shutil.copyfile(pdf, source / 'pyramid-principle-minto.pdf')

sections = [
    ('00-front-matter', 'Front matter', list(range(1, 21)), 'Cover, preface, contents, and introduction to Part One'),
    ('01-why-a-pyramid-structure', '1. Why a Pyramid Structure?', range(1, 12), '1–11'),
    ('02-substructures-within-the-pyramid', '2. The Substructures Within the Pyramid', range(12, 21), '12–20'),
    ('03-how-to-build-a-pyramid-structure', '3. How to Build a Pyramid Structure', range(21, 34), '21–33'),
    ('04-fine-points-of-introductions', '4. Fine Points of Introductions', range(34, 60), '34–59'),
    ('05-deduction-and-induction', '5. Deduction and Induction: The Difference', range(60, 73), '60–72'),
    ('06-introduction-to-part-two', 'Part Two. Logic in Thinking', range(73, 75), '73–74'),
    ('07-imposing-logical-order', '6. Imposing Logical Order', range(75, 94), '75–93'),
    ('08-summarizing-grouped-ideas', '7. Summarizing Grouped Ideas', range(94, 119), '94–118'),
    ('09-introduction-to-part-three', 'Part Three. Logic in Problem Solving', range(119, 121), '119–120'),
    ('10-defining-the-problem', '8. Defining the Problem', range(121, 140), '121–139'),
    ('11-structuring-the-analysis', '9. Structuring the Analysis of the Problem', range(140, 168), '140–167'),
    ('12-introduction-to-part-four', 'Part Four. Logic in Presentation', range(168, 170), '168–169'),
    ('13-reflecting-the-pyramid-on-the-page', '10. Reflecting the Pyramid on the Page', range(170, 189), '170–188'),
    ('14-reflecting-the-pyramid-on-a-screen', '11. Reflecting the Pyramid on a Screen', range(189, 203), '189–202'),
    ('15-reflecting-the-pyramid-in-prose', '12. Reflecting the Pyramid in Prose', range(203, 210), '203–209'),
    ('16-appendix-a', 'Appendix A. Problem Solving in Structureless Situations', range(210, 216), '210–215'),
    ('17-appendix-b', 'Appendix B. Examples of Introductory Structures', range(216, 235), '216–234'),
    ('18-appendix-c', 'Appendix C. Summary of Key Points Mentioned in the Text', range(235, 240), '235–239'),
    ('19-back-matter', 'Back matter', [*range(240, 247), 254], '240–246, 254'),
]

# The scan omits pp. 34–35 and places pp. 164–167 after p. 254.
def pdf_page(page):
    if page <= 33:
        return page + 20
    if page <= 72:
        return page + 18
    if page <= 118:
        return page + 20
    if page <= 163:
        return page + 22
    if page <= 167:
        return page + 110
    return page + 19

# Chapter titles are supplied by the contents. Correct visibly misread drop caps
# on their opening pages and omit the duplicated display type above them.
openers = {
    1: (1, 'T. person', 'The person'),
    12: (1, 'A. Chapter', 'As Chapter'),
    21: (1, 'I. problem', 'The problem'),
    60: (2, 'A. we', 'As we'),
    73: (3, 'A. you', 'As you'),
    75: (2, 'I. second', 'The second'),
    94: (2, 'W. come', 'We come'),
    119: (4, 'Y. will', 'You will'),
    121: (3, 'W.. you', 'When you'),
    140: (1, 'roblem analysis', 'Problem analysis'),
    168: (3, '©... you', 'Once you'),
    170: (2, '. actual', 'In actual'),
    189: (2, 'G... a', 'Given a'),
    203: (1, 'Y. will recall [', 'You will recall I'),
    210: (2, 'CC roe 8', 'Chapter 8'),
    216: (2, 'Y. do', 'You do'),
}

figure_pages = {
    2, 4, 9, 13, 15, 16, 22, 24, 25, 27, 30, 37, 38, 39, 41, 46, 50, 53,
    61, 62, 63, 65, 67, 69, 70, 76, 82, 89, 96, 97, 98, 101, 110,
    121, 123, 126, 132, 137, 138, 144, 145, 146, 147, 148, 149, 151, 152,
    140, 153, 155, 157, 158, 162, 164, 165, 171, 172, 173, 176, 178, 182,
    184, 193, 195, 196, 197, 198, 200, 201, 202, 212, 215, 217, 222,
    223, 228, 231, 232, *range(235, 247),
}
blank_scan_pages = {4, 16, 20, 92, 140, 278}
bullet = re.compile(r'^[•▪●■➤]\s*')
list_start = re.compile(r'^(?:[-–•▪●■➤]|\d{1,2}[.)])\s+')
caption = re.compile(r'^Exhibit\s+(?:[ABC][-–])?\d+[.:]?\s+', re.I)

def paragraphs(scan, printed):
    path = work / f'p-{scan:03}.tsv'
    lines = defaultdict(list)
    with path.open(newline='') as stream:
        for row in csv.DictReader(stream, delimiter='\t', quoting=csv.QUOTE_NONE):
            if row['level'] == '5' and row['text'].strip():
                key = tuple(int(row[x]) for x in ('block_num', 'par_num', 'line_num'))
                lines[key].append(row)
    result = []
    sizes = [int(w['height']) for words in lines.values() for w in words]
    typical = median(sizes) if sizes else 1
    current = ''
    previous = None
    for (block, para, _), words in lines.items():
        line = ' '.join(w['text'].strip() for w in words).strip()
        top = min(int(w['top']) for w in words)
        left = min(int(w['left']) for w in words)
        height = median(int(w['height']) for w in words)
        number = line.translate(str.maketrans('lIOo', '1100'))
        if printed and (top < 270 or top > 2120) and number == str(printed):
            continue
        heading = (len(line.split()) >= 2 and len(line) < 100 and line.isupper()
                   and sum(c.isalpha() for c in line) > 5 and height >= typical
                   and not re.search(r'[.!?]$', line))
        exhibit = caption.match(line) is not None
        new_item = bool(list_start.match(line) or bullet.match(line))
        group = (block, para)
        if current and (previous != group or new_item or heading or exhibit):
            result.append(current)
            current = ''
        if heading:
            result.append('## ' + line)
        elif exhibit:
            current = '**' + line + '**'
        elif not current:
            current = bullet.sub('- ', line)
        elif re.search(r'[a-z]-$', current) and re.match(r'[a-z]', line):
            current = current[:-1] + line
        else:
            current += ' ' + line
        previous = group
    if current:
        result.append(current)
    return result

def embed(scan, label):
    name = f'{label}.jpg'
    shutil.copyfile(work / f'p-{scan:03}.jpg', images / name)
    return f'![Source scan, {label.replace("-", " ")}](images/{name})'

for slug, title, pages, _ in sections:
    out = [f'# {title}', '[Contents](README.md)']
    for page in pages:
        front = slug == '00-front-matter'
        if not front and page in {34, 35}:
            if page == 34:
                out.append('> Printed pages 34–35 are missing from the Zotero scan. Chapter 4 resumes mid-paragraph on page 36.')
            continue
        scan = page if front else pdf_page(page)
        if scan in blank_scan_pages:
            continue
        if not front and page == 240:
            out.append('## List of exhibits')
        if not front and page == 244:
            out.append('## References')
        if not front and page == 254:
            out.append('## About the author')
        if front and scan == 17:
            out.append('## Part One. Logic in Writing')
        label = f'PDF page {scan}' if front else f'Printed page {page}'
        out.append(f'<a id="p{page:03}"></a>\n\n_{label}_')
        lines = paragraphs(scan, None if front else page)
        if not lines:
            raise RuntimeError(f'No OCR text for {label} (PDF page {scan})')
        if not front and page in openers:
            skip, bad, good = openers[page]
            assert lines[skip].startswith(bad), (label, lines[:skip + 1])
            lines = lines[skip:]
            lines[0] = good + lines[0][len(bad):]
        if not front and page == 2:
            lines = [line.replace('Te the mind', 'That the mind', 1) if line.startswith('Te the mind') else line for line in lines]
        out.extend(lines)
        if (front and scan in {1, 2, 6, 10, 11, 12, 13, 14, 15}) or (not front and page in figure_pages):
            out.append(embed(scan, f'pdf-{scan:03}' if front else f'page-{page:03}'))
    rendered = '\n\n'.join(out) + '\n'
    (target / f'{slug}.md').write_text(rendered)

rows = '\n'.join(f'| [{title}]({slug}.md) | {pages} |' for slug, title, _, pages in sections)
(target / 'README.md').write_text(f'''# The Minto Pyramid Principle

Barbara Minto, *The Minto Pyramid Principle: Logic in Writing, Thinking and Problem Solving* (Minto International, 2010).

Private Markdown reading copy from the [Zotero attachment](zotero://open-pdf/library/items/WQN49Z83). The [source PDF](source/pyramid-principle-minto.pdf) preserves the scan in its original order. Markdown is organized by printed page, with images for exhibits and layout-heavy material.

## Contents

| Section | Pages |
| --- | --- |
{rows}

## Scan and transcription notes

- The scan skips printed pages 34–35. Chapter 4 marks the gap at the point where it occurs.
- Printed pages 164–167 were scanned after page 254. Chapter 9 restores them to reading order.
- Fresh OCR was reflowed using its paragraph boundaries. The printed page markers preserve lookup, and a paragraph that spans a page break may still be split. Drop caps, tables, marginal labels, and exhibits may need checking against the scan. Exhibit images preserve the original placement of labels and connections.
- The printed index (pp. 247–253) is available in the source PDF. Use text search across the Markdown files for digital lookup.
''')
