# REST API Endpoints Specification

## Base Rules
- All endpoints require authentication
- JWT must be provided in Authorization header
- Backend is stateless
- Responses are JSON

Authorization header format:
Authorization: Bearer <token>

---

## Task Endpoints

### GET /api/tasks
List all tasks for the authenticated user.

- Returns only tasks owned by the user
- Sorted by creation date (newest first)

---

### POST /api/tasks
Create a new task.

**Request Body:**
- title (required)
- description (optional)

**Behavior:**
- Task is created for authenticated user
- completed defaults to false

---

### GET /api/tasks/{id}
Retrieve a single task.

- Task must belong to authenticated user
- Return 404 if not found

---

### PUT /api/tasks/{id}
Update an existing task.

**Request Body:**
- title (optional)
- description (optional)
- completed (optional)

- Only provided fields are updated
- updated_at is modified

---

### DELETE /api/tasks/{id}
Delete a task.

- Task must belong to authenticated user
- Deletion is permanent

---

### PATCH /api/tasks/{id}/complete
Toggle task completion status.

- Switch completed from true ↔ false
- Only affects completion field

---

## Error Responses
- 401 Unauthorized → missing or invalid token
- 403 Forbidden → accessing another user's task
- 404 Not Found → task does not exist

---

## Out of Scope
- Bulk operations
- Pagination
- Search or filtering
