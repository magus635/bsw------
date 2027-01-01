"""Cross-platform (line-ending-insensitive) SHA-256 helpers for project files.

Project metadata files (``.dpa`` ``package_record`` and ``base_hash``) record SHA-256
digests of text configuration/definition files (``.xdm``, ``.arxml``, ``.epc``, etc.).
When a project is shared across Windows/macOS or checked out via Git, line endings
frequently flip between CRLF (``\\r\\n``) and LF (``\\n``) without any semantic change.

To avoid false-positive package drift prompts and baseline snapshot invalidation:

- :func:`sha256_file` normalizes text file line endings (``\\r\\n`` and ``\\r`` -> ``\\n``)
  before hashing, while hashing binary files (containing NUL bytes) verbatim.
- :func:`file_hash_matches` accepts the canonical LF hash as well as legacy raw/CRLF
  hashes written by older tool versions before normalization was introduced.
"""
import hashlib
from pathlib import Path
from typing import Optional

__all__ = ["HASH_PREFIX", "sha256_file", "file_hash_matches"]

HASH_PREFIX = "sha256:"


def _sha256_bytes(data: bytes) -> str:
    return HASH_PREFIX + hashlib.sha256(data).hexdigest()


def _normalize_text_newlines(raw: bytes) -> Optional[bytes]:
    """Return LF-normalized bytes for text content, or ``None`` for binary content."""
    if b"\x00" in raw:
        return None
    return raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def sha256_file(path: Path) -> str:
    """Return ``"sha256:<hex>"`` of ``path`` with text line endings normalized to LF."""
    raw = Path(path).read_bytes()
    normalized = _normalize_text_newlines(raw)
    return _sha256_bytes(raw if normalized is None else normalized)


def file_hash_matches(path: Path, expected_hash: Optional[str]) -> bool:
    """Return ``True`` if ``path`` matches ``expected_hash`` (modulo text line endings).

    Checks canonical LF bytes first, then (for backwards compatibility with ``.dpa``
    records created before line-ending normalization) raw on-disk bytes and pure-CRLF
    bytes. Binary files (containing NUL bytes) must match their raw bytes exactly.
    """
    if not isinstance(expected_hash, str):
        return False
    exp = expected_hash.strip().lower()
    if not exp:
        return False

    file_path = Path(path)
    if not file_path.is_file():
        return False
    try:
        raw = file_path.read_bytes()
    except OSError:
        return False

    normalized = _normalize_text_newlines(raw)
    if normalized is None:
        return _sha256_bytes(raw) == exp

    if _sha256_bytes(normalized) == exp:
        return True
    if _sha256_bytes(raw) == exp:
        return True
    crlf = normalized.replace(b"\n", b"\r\n")
    return _sha256_bytes(crlf) == exp
