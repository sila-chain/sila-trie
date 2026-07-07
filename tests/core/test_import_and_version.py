def test_import_and_version():
    import sila_trie

    assert isinstance(sila_trie.__version__, str)
