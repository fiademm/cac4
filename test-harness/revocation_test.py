import time
import aiohttp
import asyncio

ATTR_URL = "http://attribute-provider:8100/attributes/alice"
PEP_URL  = "http://pep:8000/authorize"

async def flip_attribute(session):
    try:
        data = await session.get(ATTR_URL)
        attrs = await data.json()
        attrs["device_trusted"] = False
        await session.post(ATTR_URL, json=attrs)
        return asyncio.get_event_loop().time()
    except Exception as e:
        print(f"[ERROR] Failed to flip attribute: {e}")
        return asyncio.get_event_loop().time()

async def test_revocation():
    async with aiohttp.ClientSession() as session:
        t0 = await flip_attribute(session)
        try:
            resp = await session.post(PEP_URL, json={
                "subject": {"username": "alice"},
                "resource": {"type": "document"},
                "action": "read",
                "context": {"timestamp": "2025-05-09T12:00:00Z"}
            })
            t1 = asyncio.get_event_loop().time()
            result = await resp.json()
            print(f"Decision: {result}, revocation_time={t1 - t0:.3f}s")
        except Exception as e:
            print(f"[ERROR] Revocation request failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_revocation())
