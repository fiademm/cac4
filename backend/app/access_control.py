import os
import requests
from app.config import PEP_URL, TSE_URL

# Authorize by chaining TSE and PEP

def authorize(attributes: dict, context: dict) -> bool:
    # 1. Fetch trust score
    tse_resp = requests.post(f"{TSE_URL}/evaluate", json=context)
    score = tse_resp.json().get("score", 0)

    # 2. Build payload for PEP\    
    payload = {"attributes": attributes, "context": context, "trust_score": score}
    pep_resp = requests.post(f"{PEP_URL}/authorize", json=payload)
    return pep_resp.json().get("allow", False)