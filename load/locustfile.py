from itertools import cycle

from locust import HttpUser, between, task


class MusicUser(HttpUser):
    wait_time = between(0.1, 0.5)

    def on_start(self):
        self.track_ids = cycle(range(1, 16))

    @task(4)
    def recommendations(self):
        track_id = next(self.track_ids)
        self.client.get(f"/recommendations/{track_id}?limit=3", name="/recommendations/:id")

    @task(1)
    def track(self):
        self.client.get("/tracks/15")

    @task(2)
    def tracks(self):
        with self.client.get("/tracks", catch_response=True) as response:
            if response.status_code == 200 and len(response.json()) != 15:
                response.failure("Expected 15 tracks")

    @task(1)
    def health(self):
        self.client.get("/health")
