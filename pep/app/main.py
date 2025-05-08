from fastapi import FastAPI, HTTPException
from app.schemas import AccessRequest
from app.opa_client import query_opa

app = FastAPI()

@app.post("/check")
async def check_access(req: AccessRequest):
    allowed = await query_opa(req)
    if allowed is None:
        raise HTTPException(status_code=500, detail="OPA error")
    return {"allow": allowed}
