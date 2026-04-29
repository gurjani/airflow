from __future__ import annotations
from typing import List, Dict, Any


def extract_ascii_spans(b: bytes, min_len: int = 4, max_items: int = 30) -> List[Dict[str, Any]]:
    res: List[Dict[str, Any]] = []
    i = 0
    n = len(b)
    while i < n:
        if 32 <= b[i] <= 126:
            j = i + 1
            while j < n and 32 <= b[j] <= 126:
                j += 1
            if j - i >= min_len:
                try:
                    txt = b[i:j].decode('ascii', errors='ignore')
                except Exception:
                    txt = ''
                res.append({'off': i, 'txt': txt})
                if len(res) >= max_items:
                    break
            i = j
        else:
            i += 1
    return res
