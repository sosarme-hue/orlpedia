"""Añade un enlace [PubMed] a cada referencia de revista sin enlace (búsqueda por título, primer autor y año)."""
import glob, re, sys, urllib.parse
ART = re.compile(r'^(\d+\.\s+)(.+?)\.\s+(.+?)[.?]\s+\*([^*]+)\*\.?\s*(\d{4})')
stats = {"art": 0, "skip": 0}
def fix(path, head):
    s = open(path).read(); i = s.find(head)
    if i < 0: return
    a, b = s[:i], s[i:]; out = []; ch = False
    for l in b.split("\n"):
        m = ART.match(l)
        if re.match(r"\d+\.", l) and "http" not in l and m:
            authors, title, year = m.group(2), m.group(3), m.group(5)
            first = re.split(r"[ ,]", authors.strip())[0]
            title = re.sub(r"[*_\[\]]", "", title)
            q = f"{title} {first} {year}"
            url = "https://pubmed.ncbi.nlm.nih.gov/?term=" + urllib.parse.quote_plus(q)
            l = l.rstrip() + f" [PubMed]({url})"; ch = True; stats["art"] += 1
        elif re.match(r"\d+\.", l) and "http" not in l:
            stats["skip"] += 1
        out.append(l)
    if ch: open(path, "w").write(a + "\n".join(out))
for f in glob.glob("src/es/*/*.md") + glob.glob("src/blog/es/*.md"): fix(f, "## Fuentes")
for f in glob.glob("src/en/*/*.md") + glob.glob("src/blog/en/*.md"): fix(f, "## Sources")
print(stats)
