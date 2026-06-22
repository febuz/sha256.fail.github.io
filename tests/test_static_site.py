from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_homepage_promotes_sha2_fail_quantum_benchmark() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")

    assert "Can you lower the quantum cost of SHA-2?" in html
    assert "Qubits x Toffoli" in html
    assert "SLH-DSA-SHA2-128s" in html
    assert "secp256k1 out, SLH-DSA-SHA2-128s in" in html
    assert "https://github.com/febuz/sha256.fail" in html


def test_post_quantum_profile_is_linked_and_present() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    doc = (ROOT / "POST_QUANTUM_SIGNATURES.md").read_text(encoding="utf-8")

    assert 'href="POST_QUANTUM_SIGNATURES.md"' in html
    assert "NIST FIPS 205" in doc
    assert "legacyReplaced" in doc
