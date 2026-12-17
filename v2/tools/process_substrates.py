#!/usr/bin/env python3
"""Rights-gated, provenance-preserving substrate processing pipeline.

Purgatory is the fail-closed holding state. Only explicit human adjudication
can release a volume. The tool does not make legal determinations.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from substrate_extractors import extract_blocks

SUPPORTED = {".txt", ".md", ".rst", ".html", ".htm", ".pdf", ".docx", ".xlsx", ".xlsm", ".pptx", ".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}
APPROVED = {"JUDGED_APPROVED", "JUDGED_CONDITIONAL"}
RESTRICTED = {"JUDGED_RESTRICTED"}
VALID = APPROVED | RESTRICTED
TOKEN = re.compile(r"[a-z0-9][a-z0-9'-]{1,}", re.I)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract(path: Path) -> list[dict]:
    return extract_blocks(path)

