"""Tests for cross-platform line-ending-normalized SHA-256 helpers."""
import hashlib
from pathlib import Path

from autosar_configurator.core.file_hash import file_hash_matches, sha256_file


def _raw_sha256(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def test_sha256_file_normalizes_text_line_endings(tmp_path: Path):
    lf = tmp_path / "lf.xdm"
    crlf = tmp_path / "crlf.xdm"
    cr = tmp_path / "cr.xdm"

    lf.write_bytes(b"line1\nline2\nline3\n")
    crlf.write_bytes(b"line1\r\nline2\r\nline3\r\n")
    cr.write_bytes(b"line1\rline2\rline3\r")

    expected = _raw_sha256(b"line1\nline2\nline3\n")
    assert sha256_file(lf) == expected
    assert sha256_file(crlf) == expected
    assert sha256_file(cr) == expected


def test_sha256_file_hashes_binary_files_verbatim(tmp_path: Path):
    bin_lf = tmp_path / "a.bin"
    bin_crlf = tmp_path / "b.bin"

    bin_lf.write_bytes(b"\x00\x01\n\x02")
    bin_crlf.write_bytes(b"\x00\x01\r\n\x02")

    assert sha256_file(bin_lf) == _raw_sha256(b"\x00\x01\n\x02")
    assert sha256_file(bin_crlf) == _raw_sha256(b"\x00\x01\r\n\x02")
    assert sha256_file(bin_lf) != sha256_file(bin_crlf)


def test_file_hash_matches_accepts_legacy_crlf_and_mixed_hashes(tmp_path: Path):
    lf_bytes = b"<root>\n  <item>1</item>\n</root>\n"
    crlf_bytes = b"<root>\r\n  <item>1</item>\r\n</root>\r\n"
    mixed_bytes = b"<root>\r\n  <item>1</item>\n</root>\r\n"

    # Legacy CRLF hash saved in .dpa, file now checked out as LF (e.g. Git on macOS)
    f_lf = tmp_path / "disk_lf.xdm"
    f_lf.write_bytes(lf_bytes)
    assert file_hash_matches(f_lf, _raw_sha256(crlf_bytes))
    assert file_hash_matches(f_lf, _raw_sha256(crlf_bytes).upper())
    assert file_hash_matches(f_lf, _raw_sha256(lf_bytes))

    # Legacy CRLF hash saved in .dpa, file still CRLF on disk
    f_crlf = tmp_path / "disk_crlf.xdm"
    f_crlf.write_bytes(crlf_bytes)
    assert file_hash_matches(f_crlf, _raw_sha256(crlf_bytes))
    assert file_hash_matches(f_crlf, _raw_sha256(lf_bytes))

    # Legacy mixed-newline file untouched on disk
    f_mixed = tmp_path / "disk_mixed.xdm"
    f_mixed.write_bytes(mixed_bytes)
    assert file_hash_matches(f_mixed, _raw_sha256(mixed_bytes))
    assert file_hash_matches(f_mixed, _raw_sha256(lf_bytes))


def test_file_hash_matches_rejects_real_edits_and_invalid_inputs(tmp_path: Path):
    f = tmp_path / "mod.xdm"
    f.write_bytes(b"<root>\n  <item>1</item>\n</root>\n")
    edited_hash = _raw_sha256(b"<root>\r\n  <item>2</item>\r\n</root>\r\n")

    assert not file_hash_matches(f, edited_hash)
    assert not file_hash_matches(f, None)
    assert not file_hash_matches(f, "")
    assert not file_hash_matches(tmp_path / "missing.xdm", _raw_sha256(b"anything"))

    bin_file = tmp_path / "data.bin"
    bin_file.write_bytes(b"\x00a\nb")
    assert file_hash_matches(bin_file, _raw_sha256(b"\x00a\nb"))
    assert not file_hash_matches(bin_file, _raw_sha256(b"\x00a\r\nb"))
