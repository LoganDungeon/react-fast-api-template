# Project context

This project consists of a FastAPI backend and a React frontend
It serves as a template for building webapps.

## Tech stack
deployed via github actions ci/cd in Docker containers

### Frontend
- React 18 with Typescript
- Vite as build tool
- sass for styling
- pnpm as package manager

### Backend
- FastAPI
- sqlite Database
- uvicorn as ASGI server

## Coding rules
### Typescript
- strict mode enabled
- Prefer explicit types over inference for public APIs
- No `@ts-ignore` or `@ts-expect-error`
- No `any`
- Use async/await, never `.then()`
- Always handle errors explicitly
### Python
- type hints required for public APIs
- No `# type: ignore`
- Use f-strings for formatting


## Architecture
### Frontend
- Components live in `src/Components`
### Backend
- Routes live in `src/routes`
- schemas live in `src/schemas`

