from flask import Flask
import random
import time

app = Flask(__name__)


@app.route("/")
def hello():
    """
    Simple endpoint to show the app is running.
    Does a small amount of fake work.
    """
    work = 0
    for _ in range(200_000):
        work += random.randint(1, 10)

    return {
        "message": "Hello from ECS Fargate on AWS",
        "simulated_work_value": work,
    }


@app.route("/stress")
def stress():
    """
    CPU-intensive endpoint used to trigger ECS auto scaling.
    It will keep the CPU busy for a few seconds.
    """
    start = time.time()

    work = 0
    # Increase this number if you need more CPU load
    for _ in range(50_000_000):
        work += random.randint(1, 10)

    duration = time.time() - start

    return {
        "message": "CPU stress endpoint finished",
        "duration_seconds": round(duration, 2),
        "simulated_work_value": work,
    }


if __name__ == "__main__":
    # Flask listens on all interfaces on port 8000 (what ECS is using)
    app.run(host="0.0.0.0", port=8000)
