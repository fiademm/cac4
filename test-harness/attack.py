import requests

PEP_URL = "http://pep:8000/authorize"

def brute_force_roles():
    roles = ["user", "admin", "manager", ""]
    successes = 0
    for r in roles:
        payload = {
            "subject": {"username": "eve", "role": r},
            "resource": {"type": "document"},
            "action": "read",
            "context": {"timestamp": "2025-05-09T12:00:00Z"}
        }
        try:
            resp = requests.post(PEP_URL, json=payload)
            result = resp.json()
            if result.get("access"):
                print(f"[!] Unauthorized access granted with role={r}")
                successes += 1
        except Exception as e:
            print(f"[ERROR] Request failed for role={r}: {e}")
    print(f"[SUMMARY] Total unauthorized successes: {successes}")

if __name__ == "__main__":
    brute_force_roles()
