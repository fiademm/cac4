from fastapi import FastAPI, HTTPException, Request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response
from app.schemas import AccessRequest
from app.opa_client import query_opa

# Metrics
REQUEST_COUNT = Counter('pep_requests_total', 'Total number of PEP requests', ['method', 'endpoint', 'http_status'])
REQUEST_LATENCY = Histogram('pep_request_latency_seconds', 'PEP request latency', ['endpoint'])

app = FastAPI()

@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    endpoint = request.url.path
    method = request.method
    with REQUEST_LATENCY.labels(endpoint=endpoint).time():
        response = await call_next(request)
    REQUEST_COUNT.labels(method=method, endpoint=endpoint, http_status=response.status_code).inc()
    return response

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.post("/authorize")
async def authorize(req: AccessRequest):
    allowed = await query_opa(req)
    if allowed is None:
        raise HTTPException(status_code=500, detail="OPA error")
    return {"access": allowed}


# @app.post("/check")
# async def check_access(req: AccessRequest):
#     allowed = await query_opa(req)
#     if allowed is None:
#         raise HTTPException(status_code=500, detail="OPA error")
#     return {"allow": allowed}