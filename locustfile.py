from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    wait_time = between(1, 3)
    # Human-like traffic between(2,5)
    # High load between(0.1,0.5)
    # DDoS between(0,0)

    @task
    def home(self):
        self.client.get("/")
