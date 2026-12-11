from locust import HttpUser, between, task


class MusicUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task(4)
    def recommendations(self):
        self.client.get("/recommendations/1?limit=3", name="/recommendations/:id")

    @task(2)
    def tracks(self):
        self.client.get("/tracks")

    @task(1)
    def health(self):
        self.client.get("/health")
