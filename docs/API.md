# API Documentation

## Base URL

`https://api.runbook-gallery.local/v1`

## Authentication

All API requests require an OAuth2 token in the Authorization header:

`Authorization: Bearer <token>`

## Endpoints

### Health

`GET /health`

Returns the health status of the API.

### Runbooks

#### List Runbooks

`GET /runbooks`

Returns a paginated list of all runbooks.

#### Get Runbook

`GET /runbooks/{name}`

Get a specific runbook.

#### Create Runbook

`POST /runbooks`

Creates a new runbook.

#### Update Runbook

`PUT /runbooks/{name}`

Updates an existing runbook.

#### Delete Runbook

`DELETE /runbooks/{name}`

Deletes a runbook.

#### Execute Runbook

`POST /runbooks/{name}/execute`

Executes a runbook with parameters.

## Response Codes

- 200 OK - Success
- 201 Created - Resource created
- 400 Bad Request - Invalid input
- 401 Unauthorized - Missing/invalid token
- 403 Forbidden - Insufficient permissions
- 404 Not Found - Resource not found
- 500 Internal Server Error - Server error
