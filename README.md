## AWS Intelligent ECS Autoscaler

This repository contains a minimal Flask application deployed on AWS ECS Fargate with CPU-based autoscaling.
It includes a /stress endpoint that generates CPU load to trigger scaling events.

### Project Overview

This project demonstrates:

- Building and containerizing a Flask application
- Pushing Docker images to Amazon ECR
- Deploying a service on AWS ECS Fargate
- Configuring CPU Target Tracking autoscaling
- Using a controlled stress endpoint to simulate real CPU spikes

### Repository Structure

app/
  app.py        # Flask application

Dockerfile      # Image build instructions

### Endpoints

/

Returns a JSON response confirming the service is running.

/stress

Generates CPU load for a few seconds to trigger ECS autoscaling.

Example output:

{
  "message": "CPU stress endpoint finished",
  "duration_seconds": 4.61,
  "simulated_work_value": 27492903
}


### How Autoscaling Works

- ECS Fargate runs the containerized service.
- CloudWatch monitors CPU utilization.
- When CPU exceeds the autoscaling threshold, ECS increases the desired task count.
- When CPU returns to normal, ECS scales the tasks back down automatically.

### Purpose

This project is part of my hands-on learning in AIOps, DevOps, and CloudOps.
It demonstrates how to deploy, monitor, and validate autoscaling behavior using ECS and CloudWatch.
