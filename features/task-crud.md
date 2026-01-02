# Task CRUD Specification

## Purpose
Define how todo tasks behave and how users interact with them.

Each task belongs to exactly one authenticated user.
Users may only access their own tasks.

---

## Task Definition
A task represents a single todo item created by a user.

### Task Fields
- id (unique identifier)
- user_id (owner of the task)
- title (short text, required)
- description (optional text)
- completed (boolean)
- created_at (timestamp)
- updated_at (timestamp)

---

## Allowed Operations

### Create Task
- User can create a new task
- Title is required
- Task is associated with authenticated user
- completed defaults to false

---

### Read Tasks
- User can list all their tasks
- User can retrieve a single task by id
- Tasks must be scoped to authenticated user

---

### Update Task
- User can update title, description, and completion status
- User cannot modify another user's task
- updated_at must change on update

---

### Delete Task
- User can delete their own task
- Deleting a task is permanent

---

### Toggle Completion
- User can mark task as completed or incomplete
- Operation only affects completion status

---

## Authorization Rules
- All operations require authentication
- Backend must enforce task ownership
- user_id must be derived from JWT, not client input

---

## Validation Rules
- Title cannot be empty
- Title has a reasonable max length
- Description is optional
- Invalid task IDs return 404 Not Found

---

## Error Handling
- Unauthorized access → 401 Unauthorized
- Accessing another user’s task → 403 Forbidden
- Task not found → 404 Not Found

---

## Out of Scope
- Task sharing
- Task priority or labels
- Due dates or reminders
