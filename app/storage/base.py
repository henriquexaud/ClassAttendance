from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Dict, Any


class Storage(ABC):
    @abstractmethod
    def load(self) -> Dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    def save(self, data: Dict[str, Any]) -> None:
        raise NotImplementedError
