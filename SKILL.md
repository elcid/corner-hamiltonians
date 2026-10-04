---
name: arxiv-hep-th-math-cond-mat
description: Look up and read papers from arXiv cond-mat (Condensed Matter), hep-th (High Energy Physics — Theory), and math (Mathematics) categories. Fetch structured metadata via the arXiv API, read abstracts and PDFs, browse recent papers by category, and search within cond-mat, hep-th, and math. Use when the user shares an arXiv abstract/PDF/HTML URL or ID from any of these categories, asks to see recent papers, or wants to search within cond-mat, hep-th, or math.
---

# arXiv cond-mat, hep-th, and math Papers

arXiv (arxiv.org) hosts open-access research papers across physics, mathematics, computer science, and related disciplines. This skill focuses on three arXiv families:

- **cond-mat** (Condensed Matter): statistical mechanics, strongly correlated electrons, quantum gases, soft condensed matter, mesoscopic systems, superconductivity.
- **hep-th** (High Energy Physics — Theory): quantum field theory, string theory, gravity, gauge theories, supersymmetry, duality, black hole physics, cosmology.
- **math** (Mathematics): all mathematics subcategories — algebra, geometry, topology, analysis, number theory, dynamical systems, probability, combinatorics, and more.

The arXiv API (`export.arxiv.org`) provides structured Atom XML metadata for all papers. No authentication is required for public endpoints.

## When to Use

- User shares an arXiv abstract URL (e.g. `https://arxiv.org/abs/2505.12345`)
- User shares an arXiv PDF URL (e.g. `https://arxiv.org/pdf/2505.12345`)
- User shares an arXiv HTML URL (e.g. `https://arxiv.org/html/2505.12345`)
- User mentions an arXiv ID (e.g. `2505.12345`, `2505.12345v1`)
- User asks to see recent papers in cond-mat, hep-th, or a math subcategory
- User asks to search, summarize, explain, or analyze a paper from these categories
- User shares a category-specific URL (e.g. `https://arxiv.org/list/cond-mat/new`)

## Parsing the paper ID

Extract the arXiv ID from whatever the user provides:

| Input | Paper ID |
| --- | --- |
| `https://arxiv.org/abs/2505.12345` | `2505.12345` |
| `https://arxiv.org/pdf/2505.12345` | `2505.12345` |
| `https://arxiv.org/html/2505.12345` | `2505.12345` |
| `2505.12345v1` | `2505.12345v1` |
| `2505.12345` | `2505.12345` |

This allows you to use the paper ID with the arXiv API endpoints below.

## arXiv API Endpoints

All queries use the base URL `https://export.arxiv.org/api/query`. The API returns Atom XML. Use `curl` (via `task_shell_start` / `task_shell_wait`) to retrieve it, then parse with a Python script or grep.

### Fetch metadata for a specific paper

```bash
curl -sL "https://export.arxiv.org/api/query?id_list=2505.12345" -o /tmp/arxiv_paper.xml
```

Returns Atom XML with:
- `<title>` — paper title
- `<summary>` — abstract
- `<author><name>` — author list
- `<arxiv:primary_category>` — primary arXiv category (e.g. `cond-mat.stat-mech`, `hep-th`, `math.AG`)
- `<arxiv:comment>` — comments (e.g. page count, references)
- `<link rel="alternate" type="text/html">` — abstract URL
- `<link rel="related" type="text/html" title="pdf">` — PDF URL
- `<published>` — publication date
- `<updated>` — last updated date
- `<arxiv:doi>` — DOI if available

You can pass multiple IDs separated by commas or `&id_list=` parameters:

```bash
curl -sL "https://export.arxiv.org/api/query?id_list=2505.12345,2505.67890" -o /tmp/arxiv_batch.xml
```

Parse the XML response with a Python script or grep:

```bash
# Extract title
grep -oP '(?<=<title>).*?(?=</title>)' /tmp/arxiv_paper.xml

# Extract all authors
grep -oP '(?<=<name>).*?(?=</name>)' /tmp/arxiv_paper.xml

# Extract abstract
grep -oP '(?<=<summary>).*?(?=</summary>)' /tmp/arxiv_paper.xml
```

### Browse recent papers by category

List the most recent submissions in a category:

```bash
# Recent cond-mat papers (latest 10)
curl -sL "https://export.arxiv.org/api/query?search_query=cat:cond-mat.*&start=0&max_results=10&sortBy=submittedDate&sortOrder=descending"

# Recent hep-th papers (latest 10)
curl -sL "https://export.arxiv.org/api/query?search_query=cat:hep-th&start=0&max_results=10&sortBy=submittedDate&sortOrder=descending"

# Recent math papers (latest 10)
curl -sL "https://export.arxiv.org/api/query?search_query=cat:math.*&start=0&max_results=10&sortBy=submittedDate&sortOrder=descending"
```

Supported category prefixes for `cat:` queries:

| Category | Examples |
| --- | --- |
| `cond-mat.*` | All condensed matter (use `cat:cond-mat.stat-mech` for statistical mechanics, `cat:cond-mat.str-el` for strongly correlated electrons, `cat:cond-mat.mes-hall` for mesoscopic systems, `cat:cond-mat.soft` for soft matter, `cat:cond-mat.quant-gas` for quantum gases) |
| `hep-th` | High Energy Physics — Theory |
| `math.*` | All mathematics (use `cat:math.AG` for algebraic geometry, `cat:math.NT` for number theory, `cat:math.DG` for differential geometry, `cat:math.GT` for geometric topology, `cat:math.QA` for quantum algebra, `cat:math.PR` for probability, `cat:math.CO` for combinatorics, `cat:math.SG` for symplectic geometry, etc.) |
| `gr-qc` | General Relativity and Quantum Cosmology (often overlaps with hep-th) |
| `math-ph` | Mathematical Physics |
| `hep-lat` | Lattice Field Theory (often relevant to CTM / statistical mechanics) |

### Search papers within categories

Search by title, abstract, or author within a category:

```bash
# Search cond-mat for papers about "corner transfer matrix"
curl -sL "https://export.arxiv.org/api/query?search_query=cat:cond-mat.*+AND+all:corner+transfer+matrix&start=0&max_results=10&sortBy=relevance&sortOrder=descending"

# Search cond-mat.stat-mech for papers about "integrable model"
curl -sL "https://export.arxiv.org/api/query?search_query=cat:cond-mat.stat-mech+AND+all:integrable+model&start=0&max_results=10&sortBy=submittedDate&sortOrder=descending"

# Search hep-th for papers about "black hole"
curl -sL "https://export.arxiv.org/api/query?search_query=cat:hep-th+AND+all:black+hole&start=0&max_results=10&sortBy=relevance&sortOrder=descending"

# Search math for papers about "Riemann hypothesis"
curl -sL "https://export.arxiv.org/api/query?search_query=cat:math.*+AND+all:Riemann+hypothesis&start=0&max_results=10&sortBy=relevance&sortOrder=descending"

# Search by author in cond-mat
curl -sL "https://export.arxiv.org/api/query?search_query=cat:cond-mat.*+AND+au:Baxter&start=0&max_results=10"
```

Search field prefixes:

| Prefix | Searches |
| --- | --- |
| `all:` | All fields (title, abstract, authors) |
| `ti:` | Title only |
| `au:` | Author |
| `abs:` | Abstract |
| `cat:` | arXiv category |

Combine with `AND`, `OR`, `ANDNOT`. Use parentheses for grouping.

### Pagination

The arXiv API uses `start` and `max_results` parameters:

| Parameter | Default | Max |
| --- | --- | --- |
| `start` | 0 | — |
| `max_results` | 10 | 3000 (for most queries) |

```bash
# Second page of recent cond-mat papers
curl -sL "https://export.arxiv.org/api/query?search_query=cat:cond-mat.*&start=10&max_results=10&sortBy=submittedDate&sortOrder=descending"
```

## Reading paper body content

The arXiv API itself only returns metadata (title, abstract, authors). For the full paper body:

### Abstract page (reliable, always available)

```bash
curl -sL "https://arxiv.org/abs/2505.12345"
```

Returns an HTML abstract page. Use `fetch_url` to retrieve and convert to readable text.

### HTML version (when available)

```bash
curl -sL "https://arxiv.org/html/2505.12345"
```

Some arXiv papers (especially newer ones) have an HTML5 version. Not all papers have this — hep-th and math papers often do not. If it returns a 404, fall back to the abstract page or PDF.

### PDF (always available)

```bash
curl -sL "https://arxiv.org/pdf/2505.12345" -o /tmp/arxiv.pdf
```

Access the PDF. Use `read_file` with PDF support to extract text.

### Listing page for a category

Browse new submissions for a category on a given date:

```bash
curl -sL "https://arxiv.org/list/cond-mat/new"
curl -sL "https://arxiv.org/list/hep-th/new"
curl -sL "https://arxiv.org/list/math/new"
```

This lists papers announced in the most recent update. Each entry links to the abstract, PDF, and other formats.

```bash
# Recent announcements (past 5 days)
curl -sL "https://arxiv.org/list/cond-mat/pastweek?skip=0&show=25"
curl -sL "https://arxiv.org/list/hep-th/pastweek?skip=0&show=25"
curl -sL "https://arxiv.org/list/math/pastweek?skip=0&show=25"
```

## Error Handling

- **arXiv API returns empty**: the paper ID may be invalid or the server may be rate-limiting. arXiv rate-limits to ~1 request per 3 seconds. Use delays between multiple rapid queries.
- **404 on abstract page**: the paper ID is likely malformed or not yet published.
- **404 on HTML version**: the paper does not have an HTML5 conversion. Fall back to the abstract page or PDF.
- **404 on PDF**: the paper ID is invalid.
- **301 redirect on HTTP**: Always use `https://export.arxiv.org/api/query` (not `http://`). The HTTP endpoint redirects.
- **Shell access needed**: arXiv API queries require `curl`, which in codewhale requires shell access (`allow_shell = true` or auto-approve mode). Use `task_shell_start` and `task_shell_wait` for async queries.

### Fallbacks

If the arXiv API is unavailable or the response is incomplete:

- Check the abstract page at `https://arxiv.org/abs/{PAPER_ID}`
- Download the PDF at `https://arxiv.org/pdf/{PAPER_ID}` and read it with `read_file`
- Browse the category listing at `https://arxiv.org/list/cond-mat/new`

## cond-mat Subcategories

For precise searches, these are the main cond-mat subcategories:

| Subcategory | Description |
| --- | --- |
| `cond-mat.stat-mech` | Statistical Mechanics |
| `cond-mat.str-el` | Strongly Correlated Electrons |
| `cond-mat.mes-hall` | Mesoscopic Systems and Quantum Hall Effect |
| `cond-mat.mtrl-sci` | Materials Science |
| `cond-mat.soft` | Soft Condensed Matter |
| `cond-mat.quant-gas` | Quantum Gases |
| `cond-mat.supr-con` | Superconductivity |
| `cond-mat.dis-nn` | Disordered Systems and Neural Networks |
| `cond-mat.other` | Other Condensed Matter |

## Notes

- No authentication is required for any arXiv API or page access.
- The arXiv API returns **Atom XML**, not JSON. Parse with `grep`, `sed`, `xmlstarlet`, or a small Python script (see the companion `arxiv_parse.py` for a reusable parser).
- arXiv rate-limits API requests. Space out bulk queries by at least 3 seconds.
- For recent papers, use `sortBy=submittedDate&sortOrder=descending`. For relevance, use `sortBy=relevance&sortOrder=descending`.
- The `cat:` search prefix accepts wildcards: `cat:math.*` matches all math subcategories, `cat:cond-mat.*` matches all condensed matter subcategories, `cat:math.AG` matches only algebraic geometry.
- hep-th papers are also often cross-listed to `gr-qc`, `math-ph`, `hep-lat`, or `astro-ph`.
- cond-mat papers (especially `cond-mat.stat-mech`) are often cross-listed to `hep-th`, `math-ph`, or `nlin` (nonlinear sciences). When searching for CTM / integrable models / statistical mechanics, always search cond-mat AND hep-th.
