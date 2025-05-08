import httpx
from app.schemas import AccessRequest
from app.config import OPA_URL

async def query_opa(req: AccessRequest) -> bool | None:
    try:
        payload = {"input": req.dict()}
        async with httpx.AsyncClient() as client:
            response = await client.post(f"{OPA_URL}/v1/data/access/allow", json=payload)
            if response.status_code == 200:
                return response.json().get("result", False)
    except Exception as e:
        print(f"OPA query failed: {e}")
    return None
