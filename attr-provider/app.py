from fastapi import FastAPI, HTTPException
from schemas import UserAttributes
import json

app = FastAPI()

  # Load static attributes data
with open('data/attributes.json') as f:
    ATTR_DATA = json.load(f)

@app.get('/attributes/{user_id}', response_model=UserAttributes)
async def get_attributes(user_id: str):
    attrs = ATTR_DATA.get(user_id)
    if not attrs:
        raise HTTPException(status_code=404, detail='User not found')
    return attrs

@app.get('/health')
async def health():
    return { 'status': 'healthy' }