from flask import Flask
import random

app = Flask(__name__)

@app.route("/")
def hello():
    # Simulate some CPU work for testing
    work = 0
    for _ in range(200000):
        work += random.randint(1, 10)

    return {
        "message": "Hello from ECS Fargate on AWS",
        "simulated_work_value": work
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
