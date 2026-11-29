# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""State management module for crash recovery and persistence."""

from .state_manager import StateManager
from .state_store import FileSystemStateStore

__all__ = [
    'StateManager',
    'FileSystemStateStore',
]
