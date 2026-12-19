"""Deterministic narration identity; no implicit approval or synthesis."""
import hashlib
import json

def narration_key(*, text, model_digest, pronunciation_revision, prosody_revision):
    fields = dict(text=text, model_digest=model_digest,
                  pronunciation_revision=pronunciation_revision,
                  prosody_revision=prosody_revision)
    if any(not isinstance(v, str) or not v.strip() for v in fields.values()):
        raise ValueError("all narration identity fields required")
    if len(model_digest) != 64 or any(c not in "0123456789abcdef" for c in model_digest):
        raise ValueError("model SHA256 required")
    return hashlib.sha256(json.dumps(fields, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode("utf-8")).hexdigest()
