# Mathematics Validation 001 — acquisition test

**Purpose:** exercise USAS-001 against two complementary, historically significant mathematics source collections before scaling the miner across subjects.

## Selected source packages

### MAT-001A — Walsh graded arithmetic set
- Collection ID: `math-walsh-elementary-1895`
- Planned private archive reference: `SL-MATH-0001`
- Scope: early number representation and numeration, whole-number operations, oral/written exercises, fractions and applied arithmetic. This is a historical instructional source, not a modern Grades 1–6 coverage claim.
- Internet Archive items:
  - `aprimaryarithme00walsgoog` — John Henry Walsh, *A Primary Arithmetic*, D. C. Heath, 1895. [NDLI catalogue record](https://www.ndl.iitkgp.ac.in/ch_document/internet_archive/ia_books/aprimaryarithme00walsgoog)
  - `anelementaryari02walsgoog` — John Henry Walsh, *An Elementary Arithmetic*, D. C. Heath, 1894. [NDLI catalogue record](https://www.ndl.iitkgp.ac.in/ch_document/internet_archive/ia_books/anelementaryari02walsgoog)
  - `intermediateari01walsgoog` — John Henry Walsh, *Intermediate Arithmetic*, D. C. Heath, catalogue record dated 1893. [NDLI catalogue record](https://ndl.iitkgp.ac.in/ch_document/internet_archive/ia_books/intermediateari01walsgoog) · [Google Books indexed contents](https://books.google.com/books/about/Intermediate_Arithmetic.html?id=oG_Snwr2qakC) · [Google Books contents/index record](https://books.google.com/books/about/Intermediate_Arithmetic.html?id=oG_Snwr2qakC)
- Acquisition rationale: complementary primary, elementary and intermediate instructional levels; the intermediate volume has an indexed contents record for fractions, decimals, measures, percentage, area, volume and elementary geometry, full book objects rather than isolated pages, Internet Archive-hosted text resources, and catalogue records identifying Harvard as the holding organization.

### MAT-001B — Heath edition of Euclid
- Collection ID: `math-heath-euclid-1908`
- Planned private archive reference: `SL-MATH-0002`
- Scope: Euclidean definitions, postulates, common notions, constructions, propositions, proof structure, plane geometry and solid geometry.
- Work: Euclid, translated/edited/commented by Thomas Little Heath, *The Thirteen Books of Euclid's Elements*, Cambridge University Press, 1908, three volumes.
- Candidate Internet Archive item identifiers to resolve against each item's own metadata before packaging:
  - `thirteenbookseu02heibgoog`
  - `thirteenbookseu00heibgoog`
  - `thirteenbookseu03heibgoog`
- Bibliographic control: [Open Library edition record](https://openlibrary.org/books/OL7010624M/The_thirteen_books_of_Euclid%27s_Elements) identifies the 1908 edition as three volumes and gives the contents division: I–II, III–IX, X–XIII and appendix. [Wikimedia Commons file record](https://commons.wikimedia.org/wiki/File:The_thirteen_books_of_Euclid%27s_Elements_Volume_I.pdf) identifies the 1908 publication, translator, Internet Archive source and public-domain status of the scan.

## Rights decision — provisional, not a publication authorization

The cited editions are nineteenth-century / 1908 publications. The intermediate-arithmetic catalogue item and Google Books record are separate bibliographic evidence; the printed title page remains the controlling edition/date check. This is strong evidence for U.S. public-domain status: the U.S. Copyright Office states that U.S. copyright in works published or copyrighted before January 1, 1931 has expired. The 1908 Heath edition is also beyond a life-plus-70 term if assessed on Heath's 1940 death date. These findings support a **provisional public-domain candidate** classification, not a universal legal warranty.

Before a public collection manifest can be approved:
1. Inspect the actual title page, copyright page, publisher, publication date and any inserted later material in each downloaded object.
2. Confirm that the three Heath item identifiers correspond to the intended three volumes; the metadata identifiers are not assumed to map in numeric order.
3. Record the applicable jurisdictions and evidence URL, reviewer and date.
4. Check that no later editorial matter, annotations, replacement scans or separately copyrighted additions have been silently bundled.
5. Create the immutable private tarball and compute its SHA-256 over the exact archive bytes.

NDLI labels the Walsh items as open-access resources and provides their bibliographic metadata; this is access evidence, not by itself a complete legal rights determination. The Walsh items remain rights-review pending until title/copyright pages and jurisdictional basis are checked.

## Acquisition execution

The intake utility at `acquisition/tools/ia_collection_intake.py` retrieves Internet Archive item metadata and eligible original scan/OCR/index files, preserves each item in its own directory, builds a private `.tar.gz`, and computes SHA-256. Run it only in the private source-library environment. It does not upload source binaries to GitHub.

```bash
python acquisition/tools/ia_collection_intake.py \
  --collection math-walsh-elementary-1895 \
  --items aprimaryarithme00walsgoog anelementaryari02walsgoog intermediateari01walsgoog \
  --output /private/source-library/incoming
```

The Heath package is run separately after checking each item's metadata and volume identity. No public collection manifest is emitted by the downloader: the manifest is created only after the archive hash and rights review are complete.

## Curriculum and Atomization boundary

These source collections are reference substrates, not Cambridge standards and not a ready-made Grades 1–6 curriculum. The next pass will inventory their contents and index, map candidate mathematical concepts against verified curriculum objectives, identify omissions and historical conventions, and author or adapt canonical Atomic Estate atoms only after each source locator and rights path is recorded. Heath is a geometry/reasoning source; it is not treated as a general arithmetic source.
