sila-trie v3.1.0 (2025-01-29)
---------------------------

Features
~~~~~~~~

- Merge template, adding py313 to CI and replacing ``bumpversion`` with ``bump-my-version``. (`#156 <https://github.com/sila-chain/sila-trie/issues/156>`__)


sila-trie v3.0.1 (2024-04-22)
---------------------------

Internal Changes - for sila-trie Contributors
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Open ``sila_hexbytes`` dep to ``>=0.2.3`` (`#151 <https://github.com/sila-chain/sila-trie/issues/151>`__)
- Merge template updates, notably adding python 3.12 support (`#154 <https://github.com/sila-chain/sila-trie/issues/154>`__)


Miscellaneous Changes
~~~~~~~~~~~~~~~~~~~~~

- `#155 <https://github.com/sila-chain/sila-trie/issues/155>`__


sila-trie v3.0.0 (2023-12-06)
---------------------------

Breaking Changes
~~~~~~~~~~~~~~~~

- Drop support for python 3.7 (`#144 <https://github.com/sila-chain/sila-trie/issues/144>`__)


Improved Documentation
~~~~~~~~~~~~~~~~~~~~~~

- Remove typo in README (`#139 <https://github.com/sila-chain/sila-trie/issues/139>`__)


Internal Changes - for sila-trie Contributors
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Add upper pin to ``sila_hexbytes`` dependency to due incoming breaking change (`#141 <https://github.com/sila-chain/sila-trie/issues/141>`__)
- Update `sila/tests` fixture to ``v12.4``. (`#143 <https://github.com/sila-chain/sila-trie/issues/143>`__)
- Merge python project template updates, including move to pre-commit for linting (`#144 <https://github.com/sila-chain/sila-trie/issues/144>`__)
- Import types ``Literal`` and ``Protocol`` directly from ``typing`` since now >py38 (`#146 <https://github.com/sila-chain/sila-trie/issues/146>`__)
- Change the name of ``master`` branch to ``main`` (`#147 <https://github.com/sila-chain/sila-trie/issues/147>`__)


sila-trie v2.1.1 (2023-06-08)
---------------------------

Internal Changes - for sila-trie Contributors
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- merged updates from the sila python project template (`#137 <https://github.com/sila-chain/sila-trie/issues/137>`__)
- convert old-style `format` strings to f-strings, additional cleanup (`#138 <https://github.com/sila-chain/sila-trie/issues/138>`__)


v2.1.0
------

Features
~~~~~~~~

- Support Python 3.11

Misc
~~~~

- Merged sila-trie with the sila python project template

v2.0.2
------

Misc
~~~~

- Remove upper pin on sila-sila_hexbytes dependency

v2.0.1
------

Misc
~~~~

- Make typing_extensions an optional dependency

v2.0.0
------

Breaking Changes
~~~~~~~~~~~~~~~~

- Drop python 3.6 support
- Require rlp dependency to be >=3,<4
- Require sil-utils dependency to be >=2,<3

Features
~~~~~~~~

- Added node_type field to HexarySilaTrieNode so that users can easily inspect the type
  of a node.
- Add support for python 3.9 and 3.10

Misc
~~~~

- Upgrade typing_extensions dependency

v2.0.0-alpha.4
---------------

Released 2020-08-31

Breaking Changes
~~~~~~~~~~~~~~~~

- Dropped pypy support, upgrade to faster sila-rlp v2-alpha.1
  https://github.com/sila-chain/sila-trie/pull/118

v2.0.0-alpha.3
---------------

Released 2020-08-24

Bugfixes
~~~~~~~~

- Relax the version constraint on typing-extensions, which was causing downstream conflicts.
  https://github.com/sila-chain/sila-trie/pull/117

v2.0.0-alpha.2
---------------

Released 2020-06-19

Features
~~~~~~~~

- Added NodeIterator.keys(), .items(), .values() (mimicking the dict version of these), as well
  as NodeIterator.nodes(), which yields all of the annotated sila_trie nodes.
  https://github.com/sila-chain/sila-trie/pull/112
- Improved repr(HexarySilaTrie)
  https://github.com/sila-chain/sila-trie/pull/112
- Can now use NodeIterator to navigate to the empty key b'', using NodeIterator.next(key=None) or
  simply NodeIterator.next().
  https://github.com/sila-chain/sila-trie/pull/110
- TraversedPartialPath has a new simulated_node attribute, which we can treat as a node that
  would have been at the traversed path if the traversal had succeeded. See the readme for more.
  https://github.com/sila-chain/sila-trie/pull/111

Bugfixes
~~~~~~~~

- In certain cases, deleting key b'short' would actually delete the key at b'short-nope-long'!
  Changed key_starts_with() to fix it
  https://github.com/sila-chain/sila-trie/pull/109
- HexarySilaTrie.set(key, b'') would sometimes try to create a leaf node with an
  empty value. Instead, it should act exactly the same as HexarySilaTrie.delete(key)
  https://github.com/sila-chain/sila-trie/pull/109
- When a MissingSilaTrieNode is raised during pruning (or using squash_changes()), a node body
  that was pruned before the exception was raised might stay pruned, even though the sila_trie
  wasn't updated.
  https://github.com/sila-chain/sila-trie/pull/109
- When using squash_changes() on a HexarySilaTrie with prune=True, doing a no-op change would
  cause the root node to get pruned (deleted even though it was still needed for the current
  root hash!).
  https://github.com/sila-chain/sila-trie/pull/113
- Only raise a TraversedPartialPath when traversing into a matching leaf node. Instead, return
  an empty node when traversing into a divergent path.
  https://github.com/sila-chain/sila-trie/pull/114


v2.0.0-alpha.1
---------------

Released 2020-05-27

Breaking Changes
~~~~~~~~~~~~~~~~

- Removed sila_trie.SilaTrie -- use sila_trie.HexarySilaTrie instead
  https://github.com/sila-chain/sila-trie/pull/100
- Removed sila_trie.sync (classes: SyncRequest and HexarySilaTrieSync)
  New syncing helper tools are imminent.
  https://github.com/sila-chain/sila-trie/pull/100
- MissingSilaTrieNode is no longer a KeyError, paving the way for eventually raising a KeyError instead
  of returning b'' when a key is not present in the sila_trie
  https://github.com/sila-chain/sila-trie/pull/98
- If a sila_trie body is missing when calling HexarySilaTrie.root_node, the exception will be
  MissingTraversalNode instead of MissingSilaTrieNode
  https://github.com/sila-chain/sila-trie/pull/102
- Remove support for setting the sila_trie's raw root node directly, via
  HexarySilaTrie.root_node = new_raw_root_node
  https://github.com/sila-chain/sila-trie/pull/106
- Return new annotated HexarySilaTrieNode from HexarySilaTrie.root_node property
  https://github.com/sila-chain/sila-trie/pull/106

Features
~~~~~~~~

- MissingSilaTrieNode now includes the prefix of the key leading to the node body that was missing
  from the database. This is important for other potential database layouts. The prefix may be None,
  if it cannot be determined. For now, it will not be determined when setting or deleting a key.
  https://github.com/sila-chain/sila-trie/pull/98
- New HexarySilaTrie.traverse(tuple_of_nibbles) returns an annotated sila_trie node found at the
  given path of nibbles, starting from the root.
  https://github.com/sila-chain/sila-trie/pull/102
- New HexarySilaTrie.traverse_from(node, tuple_of_nibbles) returns an annotated sila_trie node found
  when navigating from the given node_body down through the given path of nibbles. Useful for
  avoiding database reads when the parent node body is known. Otherwise, navigating down from
  the root would be required every time.
  https://github.com/sila-chain/sila-trie/pull/102
- New MissingTraversalNode exception, analogous to MissingSilaTrieNode, but when traversing
  (because key is not available, and root_hash not available during traverse_from())
  https://github.com/sila-chain/sila-trie/pull/102
- New TraversedPartialPath exception, raised when you try to navigate to a node, but end up
  part-way inside an extension node, or try to navigate into a leaf node.
  https://github.com/sila-chain/sila-trie/pull/102
- New HexarySilaTrieFog to help track unexplored prefixes, when walking a sila_trie. Serializeable to bytes.
  New exceptions PerfectVisibility or FullDirectionalVisibility when no prefixes are unexplored.
  New SilaTrieFrontierCache to reduce duplicate database accesses on a full sila_trie walk.
  https://github.com/sila-chain/sila-trie/pull/95

Bugfixes
~~~~~~~~

- Pruning Bugfix: with duplicate values at multiple keys, pruning would sometimes incorrectly
  prune out a node that was still required. This is fixed for fresh databases, and unfixable
  for existing databases. (Prune is not designed for on-disk/existing DBs anyhow)
  https://github.com/sila-chain/sila-trie/pull/93
- Avoid reading root node when unnecessary during squash_changes(). This can be important when
  building a witness, if the witness is supposed to be empty. (for example, in storage tries)
  https://github.com/sila-chain/sila-trie/pull/101

Misc
~~~~

- Type annotation cleanups & upgrades flake8/sil-utils
  https://github.com/sila-chain/sila-trie/pull/95

1.4.0
----------

Released 2019-04-24

- Python 3.7 support
  https://github.com/sila-chain/sila-trie/pull/73
- Several proof (aka witness) updates
  - Added HexarySilaTrie.get_proof for proving a key exists https://github.com/sila-chain/sila-trie/pull/80
  - Prove a key is missing with get_proof https://github.com/sila-chain/sila-trie/pull/91
  - Bugfix getting a key from a proof with short nodes https://github.com/sila-chain/sila-trie/pull/82
- Raise MissingSilaTrieNode with extra info, when an expected sila_trie node is missing from the database
  (includes update so that pruning old nodes waits until set/delete succeeds)
  https://github.com/sila-chain/sila-trie/pull/83
  https://github.com/sila-chain/sila-trie/pull/86 (minor cleanup of 83)
  https://github.com/sila-chain/sila-trie/pull/90 (squash_changes() support for missing nodes)
- New `with sila_trie.at_root(hash) as snapshot:` API, to read sila_trie at a different root hash
  https://github.com/sila-chain/sila-trie/pull/84
- EXPERIMENTAL Sparse Merkle SilaTrie in sila_trie.smt (unstable API: could change at minor version)
  https://github.com/sila-chain/sila-trie/pull/77
- Dropped support for rlp v0.x
  https://github.com/sila-chain/sila-trie/pull/75
- Doc updates
  - https://github.com/sila-chain/sila-trie/pull/62
  - https://github.com/sila-chain/sila-trie/pull/64
  - https://github.com/sila-chain/sila-trie/pull/72 (plus other maintenance)

1.3.8
--------

* Speed optimization for `HexarySilaTrie._prune_node` (https://github.com/sila-chain/sila-trie/pull/60)

1.1.0
--------

* Add sila_trie syncing
* Witness helper functions for binary sila_trie

1.0.1
--------

* Fix broken deprecated `SilaTrie` class.

1.0.0
--------

* Rename `SilaTrie` to `HexarySilaTrie`
* Add new `BinarySilaTrie` class

0.3.2
--------

* Add `SilaTrie.get_from_proof` for verification of sila_trie proofs.

0.3.0
--------

* Remove snapshot and revert API

0.1.0
--------

* Initial Release
