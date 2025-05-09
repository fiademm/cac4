import asyncio
import aiohttp
import json
import csv
import sys
import os

API_URL = "http://pep:8000/authorize"
DEFAULT_SCENARIO_FILE = "scenarios.json"

async def run_scenario(session, scenario):
    try:
        async with session.post(API_URL, json=scenario["request"]) as resp:
            if resp.status != 200:
                return {
                    "name": scenario.get("name", "Unknown"),
                    "expected": scenario.get("expected", {}),
                    "actual": {"error": f"HTTP {resp.status}"},
                    "passed": False
                }
            result = await resp.json()
            passed = result == scenario["expected"]
            return {
                "name": scenario.get("name", "Unknown"),
                "expected": scenario["expected"],
                "actual": result,
                "passed": passed
            }
    except Exception as e:
        return {
            "name": scenario.get("name", "Unknown"),
            "expected": scenario.get("expected", {}),
            "actual": {"error": str(e)},
            "passed": False
        }

async def main():
    scenario_file = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SCENARIO_FILE

    if not os.path.exists(scenario_file):
        print(f"[ERROR] Scenario file not found: {scenario_file}")
        return

    scenarios = json.load(open(scenario_file))

    async with aiohttp.ClientSession() as session:
        tasks = [run_scenario(session, s) for s in scenarios]
        results = await asyncio.gather(*tasks)

    passed = sum(r["passed"] for r in results)
    total = len(results)

    with open("results_smoke.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "expected", "actual", "passed"])
        writer.writeheader()
        for r in results:
            writer.writerow(r)
            print(f"{r['name']}: {'✅ PASS' if r['passed'] else '❌ FAIL'}")

    print(f"\nSummary: {passed}/{total} passed, {total - passed} failed.")

if __name__ == "__main__":
    asyncio.run(main())
