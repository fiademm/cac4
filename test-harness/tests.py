import subprocess
import os

print("🔄 Starting test harness...")

# Run the main smoke test
code = subprocess.call(["docker-compose", "up", "--build", "--abort-on-container-exit", "test-harness"])

# Show results if generated
if os.path.exists("test-harness/results_smoke.csv"):
    print("\n📊 Test Summary:")
    with open("test-harness/results_smoke.csv", "r") as f:
        print(f.read())
else:
    print("⚠️ No results_smoke.csv found")

exit(code)
