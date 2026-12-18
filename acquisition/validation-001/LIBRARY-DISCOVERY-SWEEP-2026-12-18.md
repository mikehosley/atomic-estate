# Library Discovery Sweep — Refined Priorities and New Leads

Checked 2026-12-18. This sweep deliberately does not expand the mathematics bibliography for its own sake. Mathematics is now a sufficiency-and-gap-closure stream; chemistry and broader science are the expansion streams.

## Decision rule: mathematics sufficiency

Do not acquire more mathematics references merely to increase counts. Maintain a compact set of authoritative, complete, well-structured sources. Add a source only when it:
- closes a documented curriculum/objective coverage gap;
- resolves a substantive source or standards conflict;
- supplies missing worked examples, diagrams, exercises, answer material, or teacher guidance;
- provides independent validation for a high-risk mathematical claim; or
- materially improves rights, completeness, provenance, or extraction quality over the selected source.

Cornell's historical math monograph collection contains 576 volumes across 512 titles, but Cornell says the content has been served through HathiTrust since March 2019 and is also available through Project Euclid. Treat Cornell as a discovery/provenance node and deduplicate against those delivery routes rather than treating it as another independent corpus. Source: https://collections.library.cornell.edu/math/about.php

Göttingen Digitization Centre (GDZ) reports more than 15 million digitized pages, with explicit Mathematics, FID Mathematics, History of Science, Zoologica and other collections. Its portal points to ZVDD, a German central directory of more than 1.6 million digitized works. This is a high-value discovery multiplier across mathematics and science. Source: https://gdz.sub.uni-goettingen.de/en/

## Chemistry: high-value collection and harvesting routes

### Science History Institute — Roy G. Neville Historical Chemical Library
The physical collection is roughly 6,000 titles spanning the 15th–20th centuries, especially alchemy, chemistry, mining, metallurgy, dyes, bleaching and pharmaceutical chemistry. Its digital subset is smaller (about 520 records currently displayed). The Institute exposes OAI-PMH metadata at https://digital.sciencehistory.org/oai and paginated Atom feeds by appending .atom to catalogue or collection search URLs. Individual work records expose OAI-DC XML via .xml and richer local JSON via .json. It warns that anti-bot protections may affect automated harvesting; coordinate respectful access with the Institute rather than evading controls. Sources: https://digital.sciencehistory.org/api_docs ; https://digital.sciencehistory.org/collections/1c18dg55j

### Othmer Library of Chemical History
The Science History Institute's wider Othmer Library holds more than 150,000 print volumes, rare books, manuscripts, archival materials, journals and photographs. It is not a bulk digitized source: many reproductions require requests and rights review. It is a high-value discovery and scanning-partnership lead, not an assumed download source. Source: https://www.sciencehistory.org/research/othmer-library/

### Oesper Library, University of Cincinnati
Oesper holds over 21,000 books and more than 6,600 bound journal volumes, including historical chemistry, physics and general science. Only a small rare-book selection is digitized, so classify it as a catalogue/reference and potential reproduction-request lead. Source: https://www.libraries.uc.edu/libraries/science/oesper/collections/library.html

### Chemistry acquisition priority
Start with the Science History Institute's machine-readable metadata and its openly marked, complete digitized works. Use the Neville catalogue and Othmer/Oesper holdings to find further candidates, but do not assume the entire physical collection is digitized or reusable. Its two-volume 2006 annotated Neville catalogue is explicitly in copyright and must be used as a discovery/reference lead only unless permission is obtained:
- https://digital.sciencehistory.org/works/jvpvngs
- https://digital.sciencehistory.org/works/zft4n19

## Science: high-value cross-disciplinary routes

### Wellcome Collection
Catalogue API v2 supports paginated work searches, subject/contributor/language filters, and links digitized works to IIIF resources. The API is open without sign-up. IIIF Image API supports open image collections; rights remain item-specific. For full catalogue discovery, use Wellcome's daily snapshot rather than trying to harvest the entire catalogue through paginated search. Sources:
- https://developers.wellcomecollection.org/api/catalogue
- https://developers.wellcomecollection.org/api/iiif
- https://developers.wellcomecollection.org/docs/catalogue

### Smithsonian Open Access
Smithsonian exposes an API and a GitHub repository of JSON collection data. Public-domain underlying works can have CC0 metadata and image-file URLs; objects with copyright or other restrictions may expose metadata without media. Its broader Enterprise Data Access Network and natural-history data are additional leads. Sources:
- https://www.si.edu/openaccess/devtools
- https://www.si.edu/openaccess/faq

### Biodiversity Heritage Library
Use API v3, not v2. The official documentation says v2 retires December 31, 2026. BHL metadata is CC0; content images and OCR must be evaluated under item/provider-specific terms. BHL also offers OAI-PMH, data exports, AWS open data and partner repositories. Sources:
- https://www.biodiversitylibrary.org/docs/api3.html
- https://about.biodiversitylibrary.org/tools-and-services/developer-and-data-tools/

### Qatar Digital Library
QDL includes Arabic scientific manuscripts in mathematics, astronomy, medicine and engineering, with manuscript images, contextual records and downloadable PDFs for some works. Specific records demonstrate unusually rich content: one mathematical compendium records 136 folios and treatises in astronomy, arithmetic, algebra and geometry; another Arabic codex has 428 listed items and a Persian table of contents. Treat each manuscript as a distinct work with item-level rights and completeness checks. Sources:
- https://qdl.qa/about
- https://www.qdl.qa/en/archive/81055/vdc_100023676611.0x000001
- https://www.qdl.qa/download/pdf/81055_vdc_100022582060.0x000001_en.pdf

### Europeana and Deutsche Digitale Bibliothek
Europeana is a multilingual aggregator for millions of digitized objects from thousands of institutions, including books, manuscripts, newspapers and natural-history collections. Use its API for discovery and follow each record to the contributing institution for acquisition and rights. Deutsche Digitale Bibliothek is another national aggregator and partner network for German cultural and scientific heritage. Sources:
- https://www.europeana.eu/eu/apis
- https://www.deutsche-digitale-bibliothek.de/

### Physics and astronomy
The American Institute of Physics' Niels Bohr Library & Archives holds more than 30,000 published materials, including textbooks, monographs and rare books from the 1500s onward, plus archives and oral histories. Treat as a specialist discovery and reproduction lead; digitization and rights must be checked per object. Source: https://history.aip.org/

## Corrected Harvard corpus restriction
Harvard's Public Domain Corpus is a powerful metadata/discovery source, but its corpus terms currently restrict use to nonprofit, educational and research purposes. Do not treat it as a commercial bulk source for Atomic Estate absent a separate permission. Harvard bibliographic metadata is CC0; use that for discovery and locate independently obtainable public-domain copies elsewhere. Source: https://library.harvard.edu/services-tools/harvard-library-datasets

## Operational ranking

1. Science History Institute OAI-PMH + Atom feeds: first chemistry metadata harvesting pilot.
2. GDZ + ZVDD: high-leverage mathematics/science collection and partner discovery.
3. Wellcome catalogue snapshot + API/IIIF: broad science discovery with explicit item-level license filters.
4. Smithsonian API + natural-history data: broad science and structured datasets.
5. BHL API v3 + OAI-PMH/AWS: biology, botany, zoology and natural history; avoid v2 retirement risk.
6. Qatar Digital Library: rich Arabic scientific manuscript acquisition candidates.
7. Europeana + Deutsche Digitale Bibliothek: federated discovery and institution-following.
8. AIP, Othmer and Oesper: specialist catalogues and reproduction/scanning partnership leads.

## Status and evidence discipline
This is a researched route inventory, not an executed bulk harvest or acquired source package. A lead becomes `verified_route` only after endpoint behavior is tested. An object becomes `acquired_verified` only after bytes are stored privately, file/page completeness is checked, checksums are recorded, and rights for intended use are documented. Never infer commercial reuse from free online viewing, public-domain metadata, or an aggregator's access label.
