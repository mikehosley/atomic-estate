#!/usr/bin/env python3
"""Strict CI entry point for K-12 trilingual lesson shells."""
import subprocess,sys
raise SystemExit(subprocess.call([sys.executable,"scripts/lesson_shells.py","validate","--repo","." ]))
