# End-to-end application

This folder contains a full-stack prototype with a FastAPI backend and a React
browser UI. The two folders are separate applications that are designed to run
together:

- `api/` provides HTTP endpoints, authentication, database access, LangGraph
  agents, MCP tools, and streaming agent responses.
- `ui/` provides the browser pages and components that register/login users,
  send requests to the API, display streamed responses, and browse chat history.

## API

The `api/` folder is a Python FastAPI application. Its main entry point is
`main.py`, which registers user, chat, money, person, travel, orchestrator, and
supervisor routes and mounts the MCP HTTP server.

The API uses LangGraph for conversational workflows, PostgreSQL for selected
chat/checkpoint persistence, JWT bearer tokens for protected routes, and MCP
tools for chat-agent capabilities. It also contains separate agent modules,
authentication helpers, database code, validators, and tests.

Run the API separately and configure its `.env` values and database before
starting it. See [`api/README.md`](api/README.md) for requirements,
configuration, routes, agent designs, MCP details, and security notes.

## UI

The `ui/` folder is a React + TypeScript single-page application built with
Vite. It provides pages for chat, money transfer, supervisor, orchestrator,
login, and registration.

The UI sends requests to the API at `http://localhost:8000` by default.
`src/baseService.ts` attaches the stored bearer token and reads streamed agent
responses, while `src/service.ts` exposes the API calls used by components.
The access token is stored in browser `localStorage`.

Run the UI separately with npm. See [`ui/README.md`](ui/README.md) for
requirements, install/run commands, page descriptions, components, and
deployment notes.

## Running together

1. Start and configure the API from `api/`.
2. Start the Vite development server from `ui/`.
3. Open the Vite URL printed by npm, usually `http://localhost:5173`.
4. Register or log in, then use the chat and agent pages.

The UI expects the API at `http://localhost:8000`. If the API uses another host
or port, update `API_BASE_URL` in `ui/src/baseService.ts`.
