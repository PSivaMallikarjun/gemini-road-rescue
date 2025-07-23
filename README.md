# Gemini Road Rescue

## Overview
Gemini Road Rescue is a smart emergency and insurance automation platform using live AI agents to handle vehicle, fire, and health incidents via video intelligence and location-based auto-tagging.

## Key Modules
- **Agents**: Autonomous agents for health, fire, and vehicle incidents.
- **Backend**: FastAPI-based claim management and agent orchestration.
- **Frontend**: NodeJS server, React client, and Streamlit dashboard.
- **Video Intelligence**: Vision AI-based processing of CCTV or live streams.
- **Google ADK Integration**: Omni-agent control via YAML.
- **Notifications**: Firebase Cloud Messaging for alerts.
- **Dashboards**: Looker Studio integration.
- **PubSub**: Event-driven architecture for incident ingestion.

## Usage
1. Deploy backend services using FastAPI.
2. Start React and Node frontend.
3. Use Streamlit app for monitoring and input control.
4. Trigger agents using video feeds or mock data.
5. Monitor real-time insights in Looker dashboard.

## Deployment
Use the provided Dockerfile for container deployment. PubSub and Firestore integration optional depending on scale.

## Authors
AI and System Design: Gemini Auto Agents Team