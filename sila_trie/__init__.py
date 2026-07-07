from importlib.metadata import (
    version as __version,
)

from .binary import (
    BinarySilaTrie,
)
from .hexary import (
    HexarySilaTrie,
)

__version__ = __version("sila_trie")
