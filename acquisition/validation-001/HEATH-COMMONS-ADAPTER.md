# Heath Commons source adapter

This adapter replaces the failed IA/Google delivery dependency for the exact
1908 three-volume Heath edition with the corresponding Wikimedia Commons
original files. It resolves file URLs from the Commons API at run time rather
than hard-coding mutable upload.wikimedia.org paths.

Run only on the private source-library host:

```bash
export AE_PRIVATE_SOURCE_ROOT="/srv/atomic-estate-private"
python acquisition/tools/acquire_heath_commons.py
```

The adapter:
- requests each Commons file's current API metadata and extmetadata;
- requires an explicit public-domain / CC0 label and PDF MIME type;
- stores the provider metadata and rights evidence beside each downloaded file;
- checks PDF signature, expected byte count and provider SHA-1;
- computes a local SHA-256 for every PDF;
- creates a three-file tarball and streams every member to EOF for integrity;
- writes the private inventory outside GitHub.

This is an automated preliminary rights gate, not legal approval. A human
review must confirm the exact source edition, title page, provenance, license
template and intended jurisdiction before any derivative is promoted.
The adapter does not download Source Library OCR or translations.
