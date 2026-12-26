<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Mohamed Yousef, Python backend and AI agents" src="assets/banner-light.svg" width="100%">
</picture>

I build Python backends where AI agents do real work: they read documents, call tools, and stop for a person before anything important changes.

Most of my current work is on the two projects below. Their code is private for now.

## BOQ Generator Agent

An assistant for construction projects. It reads bills of quantities and site invoices, prices the items, and tracks cost and progress with earned value management (EVM). The language model only understands the request; a tested calculation engine produces every total. Invoices that need a decision wait for one.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/boq-agent-dark.svg">
  <img alt="An invoice is extracted, checked with earned value, reviewed by a person, then committed or discarded" src="assets/boq-agent-light.svg" width="100%">
</picture>

Python, FastAPI, LangGraph, MySQL, Redis, Keycloak, Docker

## agentframe

The reusable core I took out of that project: a Python SDK for multi-tenant agent applications. A planner sends each message to the right agent, and sign-in, access control, audit log and saved conversations come ready to use. It also fails your tests when a query forgets to filter by tenant.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/agentframe-dark.svg">
  <img alt="A planner sends each message to the right agent, which replies" src="assets/agentframe-light.svg" width="100%">
</picture>

Python, LangGraph, FastAPI, SQLAlchemy, Alembic, OpenTelemetry

## Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MohamedYousef16/MohamedYousef16/output/snake-dark.svg">
  <img alt="A snake eating my GitHub contribution graph" src="https://raw.githubusercontent.com/MohamedYousef16/MohamedYousef16/output/snake-light.svg" width="100%">
</picture>
