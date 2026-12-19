# Alternate acquisition route — Walsh and Heath

## Heath / Euclid: direct 1908 scans

The 1908 first-edition three-volume set has a second digitization route through
Wilbour Hall, independent of the Internet Archive download endpoint:

- [Volume I — Introduction and Books I–II](https://www.wilbourhall.org/pdfs/heath_euclid_i.pdf)
- [Volume II — Books III–IX](https://www.wilbourhall.org/pdfs/Heath_Euclid_II.pdf)
- [Volume III — Books X–XIII and Appendix](https://www.wilbourhall.org/pdfs/Heath_Euclid_III.pdf)

The volume title pages identify Cambridge, 1908. Trinity College Dublin's
mathematics department independently lists these three online scans.
Wilbour Hall describes its scan repair process, including comparison across
copies and replacement of illegible or missing pages. This makes it a useful
quality candidate, not automatic proof of completeness or rights.

A separate Zenodo record provides a 69.1 MB PDF for Volume I. Its provider MD5
is recorded in `alternate-source-register.json`; compute a local SHA-256 after
download and compare page quality before selecting the master copy.

Run the direct-PDF fallback in the private source-library environment:

```bash
export AE_PRIVATE_SOURCE_ROOT="/srv/atomic-estate-private"
python acquisition/tools/acquire_alternate_heath.py
```

The utility downloads only the three explicit PDF URLs, checks the PDF header,
computes per-file SHA-256, builds a private tarball, streams every archive
member to completion, and records a private inventory. It does not commit or
upload source files.

## Walsh: Google Books full-view route

Google Books exposes catalogued digitizations with title pages, tables of
contents and indexes:

- [An Elementary Arithmetic (1894), 212 pages](https://books.google.com/books/about/An_Elementary_Arithmetic.html?id=OHz-dJKlweMC)
- [Intermediate Arithmetic (1893), 458 pages](https://books.google.com/books/about/Intermediate_Arithmetic.html?id=oG_Snwr2qakC)
- [Mathematics for Common Schools: A Primary Arithmetic (1900)](https://books.google.com/books?hl=en&id=QLQXAAAAIAAJ)

The 1894 and 1893 records are strong alternate retrieval routes for the
selected Elementary and Intermediate volumes. The 1900 Primary Arithmetic is
a later-edition fallback candidate, not an exact replacement for the selected
1895 item. Compare title pages, contents and edition lineage before changing
the source selection.

Google Books metadata establishes that a full-view record is listed; it does
not prove that a bulk PDF endpoint is available. Use only the platform's
offered download control where present. Do not scrape page images, bypass
access controls, or treat page snippets as a complete acquisition.

The 1895 Walsh *Mathematics for Common Schools: A Manual for Teachings* is
also indexed as a 312-page full-view work with contents and an index. It is a
useful teacher/reference supplement, not a replacement for the pupil-facing
primary arithmetic.

## Acquisition status

This route was discovered and registered in GitHub. Direct downloads were
attempted from this execution environment but failed because DNS resolution is
unavailable. No PDF bytes, tarball, or checksum have therefore been claimed as
acquired. Rights remain provisional pending item-level review.
