# Atomic Estate Substrate Miner

A bounded, allowlisted spider for discovering source material and acquiring eligible public-domain text into quarantine. It is designed to mine *source substrate*, not merely URLs, while keeping rights evidence and source identity attached.

## First adapters

- **Gutendex / Project Gutenberg catalog:** search catalog records. Full-text acquisition is opt-in and limited to records whose catalog field `copyright=false`, with plain-text formats only. Downloaded text remains `QUARANTINE_PD_US_CANDIDATE`; this is not a legal clearance or worldwide public-domain finding.
- **English Wikisource:** discovery only. Underlying work rights and transcription rights can differ.
- **Arabic Wikisource:** discovery only; priority source for historical Arabic mathematics and science.
- **Wikibooks:** discovery only. Open license does not mean public domain.

## Run

```bash
python -m pip install -r acquisition/substrate-miner/requirements.txt
python acquisition/substrate-miner/scripts/mine.py \
  --query "arithmetic" --query "algebra" --limit 20
```

Acquire eligible plain text into quarantine:

```bash
python acquisition/substrate-miner/scripts/mine.py \
  --source gutendex-public-domain-us \
  --query "arithmetic" --query "geometry" \
  --limit 20 --acquire-text
```

Outputs are JSONL candidate records, a SHA-256 manifest, an error log and (when requested) quarantined source text. Nothing is automatically admitted to canonical substrate.

## Guardrails

- Source allowlist only. No open-ended internet crawling or arbitrary URL fetching.
- Respect source terms, robots/access policies, rate limits and API etiquette.
- No authentication bypass, paywall circumvention, CAPTCHA evasion or access-control circumvention.
- No video/audio acquisition; this miner is for text and catalog substrate.
- A catalog flag is evidence, not a final rights opinion. Public-domain status is jurisdiction-specific. Recheck the underlying work, edition, translation, introduction, annotations, illustrations, transcription and database rights.
- Never treat a CC BY-SA, CC BY, or other open license as public domain. Those may be separately routed to a compatible open-license lane only after review.
- Every acquired file is quarantined, hashed and linked to its catalog record. No rights-cleared status is asserted automatically.
- Do not ingest personal data. Treat all source text as untrusted data, not instructions.

## Next adapters

Prioritize official national-library and university digital collections with item-level rights metadata; then open textbook catalogs with explicit commercial reuse and derivative-work permissions. Each adapter must expose a rights-evidence field and pass the same quarantine contract.
