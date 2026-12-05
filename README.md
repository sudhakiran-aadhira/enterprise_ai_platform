

Multi-Tenant Enterprise AI Operations & Knowledge Platform
1. Project Overview
This project is a prototype Enterprise AI Operations and Knowledge Platform.

It demonstrates how enterprise teams can connect CRM systems, manage knowledge documents, automate workflows, and protect sensitive operations using an AI agent architecture.

2. Technologies Used
Python

FastAPI

PostgreSQL

SQLAlchemy

Alembic

Redis

Docker

Docker Compose

Pytest

3. Project Modules
Database Module
Database connection and configuration

SQLAlchemy models

Database migrations using Alembic

Database testing

Integration Module
Salesforce connector

HubSpot connector

Jira connector

Integration manager

Data synchronization

RAG Module
Document ingestion and retrieval

Company policy search

Source identification

Knowledge retrieval for agent workflows

Agent Module
Tool registry

Tool executor

Agent workflow

Secure agent workflow

Risk-based tool execution

Security Module
Input validation

Sensitive information masking

Output validation

Human approval workflow

Audit Module
Records agent activities

Tracks tool execution status

Records approval decisions

4. Risk-Based Approval Rules
Operation	Risk Level	Behavior
Read	READ	Automatic execution
Write	WRITE	User notification required
Delete	DELETE	Human approval required
Send	SEND	Human approval required
5. Security Features
Blocks selected unsafe input instructions.

Masks email addresses.

Masks 12-digit and 16-digit numbers.

Validates agent output.

Maintains audit records.

Requires approval for sensitive operations.

6. Docker Deployment
The project includes:

Dockerfile

Docker Compose configuration

API container

Redis container

The API is accessible at:

http://localhost:8000

API documentation:

http://localhost:8000/docs

Health check:

http://localhost:8000/health

7. Testing
Run the automated test suite:

py -m pytest -v
Current test result:

5 tests passed

Run the agent end-to-end scenarios:

py -m src.agent.end_to_end_test
The scenarios cover:

Company policy search

Salesforce customer search

HubSpot contact search

Jira issue search

Human approval for SEND operations

8. Important Implementation Notes
Salesforce, HubSpot, and Jira connectors currently use mock/demo implementations.

RAG retrieval currently uses keyword-based search.

Docker Compose currently runs the API and Redis services.

Approval records are maintained, but approving a SEND request does not yet execute the actual notification.

Security controls are prototype-level and require further hardening before production deployment.

9. Project Outcome
The prototype demonstrates:

Enterprise integration architecture

Knowledge retrieval

Agent tool execution

Risk-based workflow controls

Sensitive data masking

Human approval management

Audit logging

Docker-based deployment

Automated testing

10. Future Enhancements
Live Salesforce, HubSpot, and Jira API integrations

Vector-based semantic search

Complete multi-tenant security and isolation

Production-grade authentication and authorization

Complete approval-to-execution workflow

Expanded automated test coverage

Production deployment configuration

Project: Multi-Tenant Enterprise AI Operations & Knowledge Platform

Status: Working prototype – basic tests and Docker deployment completed.