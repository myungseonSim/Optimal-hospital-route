import os
import httpx

KAKAO_REST = "https://dapi.kakao.com/v2/local/search/address.json"
HEADERS = lambda: {"Authorization": f"KakaoAK {os.getenv('KAKAO_REST_KEY','')}"}

async def geocode(address: str):
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(KAKAO_REST, params={"query": address}, headers=HEADERS())
        r.raise_for_status()
        docs = r.json().get("documents", [])
        if not docs:
            return None
        d = docs[0]
        return {"lat": float(d["y"]), "lng": float(d["x"]) }