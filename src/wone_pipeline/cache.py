"""Simple file-based caching for agent outputs."""

import hashlib
import json
from pathlib import Path
from typing import Any, Optional


class Cache:
    """File-based JSON cache keyed on content hash."""

    def __init__(self, cache_dir: str = ".wone-cache"):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _hash_key(self, key: str) -> str:
        return hashlib.sha256(key.encode()).hexdigest()

    def get(self, key: str) -> Optional[dict[str, Any]]:
        cache_file = self.cache_dir / f"{self._hash_key(key)}.json"
        if not cache_file.exists():
            return None
        try:
            return json.loads(cache_file.read_text())
        except Exception:
            return None

    def set(self, key: str, data: dict[str, Any]) -> None:
        cache_file = self.cache_dir / f"{self._hash_key(key)}.json"
        cache_file.write_text(json.dumps(data, indent=2))

    def clear(self) -> int:
        count = 0
        for p in self.cache_dir.glob("*.json"):
            p.unlink(missing_ok=True)
            count += 1
        return count
