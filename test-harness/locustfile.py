from locust import HttpUser, task, between
import random
import json

SCENARIO_FILE = "scenarios.json"
scenarios = json.load(open(SCENARIO_FILE))

class PEPUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def authorize(self):
        s = random.choice(scenarios)
        self.client.post("/authorize", json=s["request"])
