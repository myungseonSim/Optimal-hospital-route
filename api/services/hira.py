import os
import httpx
from typing import List, Dict

HIRA_BASE = "https://apis.data.go.kr/B551182"  # example base for HIRA

async def search_hospitals(query: str, page: int = 1) -> List[Dict]:
    """Call HIRA endpoint (placeholder – implement your exact path/params)."""
    key = os.getenv("HIRA_API_KEY")
    if not key:
        return []
    # TODO: fill with real endpoint & params (JSON or XML parsing)
    # Returning empty to keep starter minimal
    return []