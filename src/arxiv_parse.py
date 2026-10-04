import re, sys

fname = sys.argv[1]
with open(fname) as f: xml = f.read()
entries = xml.split('<entry>')[1:]
for i, e in enumerate(entries, 1):
    title = re.search(r'<title>(.*?)</title>', e, re.DOTALL)
    authors = re.findall(r'<name>(.*?)</name>', e)
    year = re.search(r'<published>(\d{4})', e)
    abstract = re.search(r'<summary>(.*?)</summary>', e, re.DOTALL)
    aid = re.search(r'<id>.*?abs/([^<]+)', e)
    print(f'--- {i} ---')
    print(f'ID: {aid.group(1) if aid else "?"}')
    print(f'Year: {year.group(1) if year else "?"}')
    print(f'Title: {title.group(1).strip() if title else "?"}')
    print(f'Authors: {", ".join(authors[:5])}{"..." if len(authors) > 5 else ""}')
    abstract_text = abstract.group(1).strip() if abstract else ''
    print(f'Abstract: {abstract_text[:500]}...' if len(abstract_text)>500 else f'Abstract: {abstract_text}')
    print()
print(f'Total entries: {len(entries)}')
