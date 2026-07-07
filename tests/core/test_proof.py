import pytest

from sil_hash.auto import (
    keccak,
)

from sila_trie.exceptions import (
    BadSilaTrieProof,
)
from sila_trie.hexary import (
    HexarySilaTrie,
)


def test_get_from_proof_key_exists():
    from .sample_proof_key_exists import (
        key,
        proof,
        state_root,
    )

    assert HexarySilaTrie.get_from_proof(state_root, key, proof) != b""


def test_get_from_proof_key_does_not_exist():
    from .sample_proof_key_does_not_exist import (
        key,
        proof,
        state_root,
    )

    assert HexarySilaTrie.get_from_proof(state_root, key, proof) == b""


def test_get_proof_key_does_not_exist():
    sila_trie = HexarySilaTrie({})
    sila_trie[b"hello"] = b"world"
    sila_trie[b"hi"] = b"there"
    proof = sila_trie.get_proof(b"hey")

    assert len(proof) > 0
    assert HexarySilaTrie.get_from_proof(sila_trie.root_hash, b"hey", proof) == b""


def test_get_from_proof_invalid():
    from .sample_proof_key_exists import (
        key,
        proof,
        state_root,
    )

    proof[5][3] = b""
    with pytest.raises(BadSilaTrieProof):
        HexarySilaTrie.get_from_proof(state_root, key, proof)


def test_get_from_proof_empty():
    state_root = keccak(b"state root")
    key = keccak(b"some key")
    proof = []
    with pytest.raises(BadSilaTrieProof):
        HexarySilaTrie.get_from_proof(state_root, key, proof)
