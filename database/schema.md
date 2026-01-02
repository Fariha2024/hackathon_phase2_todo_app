# Database Schema Specification

## Users Table
Table: users

| Column      | Type        | Constraints                     |
|------------|------------|--------------------------------|
| id         | UUID       | Primary Key                     |
| email      | VARCHAR    | Unique, Not Null                |
| password   | VARCHAR    | Not Null                        |
| created_at | TIMESTAMP  | Default current timestamp       |
| updated_at | TIMESTAMP  | Default current timestamp       |

---

## Tasks Table
Table: tasks

| Column      | Type        | Constraints                     |
|------------|------------|--------------------------------|
| id         | UUID       | Primary Key                     |
| user_id    | UUID       | Foreign Key → users(id), Not Null |
| title      | VARCHAR    | Not Null                        |
| description| TEXT       | Optional                        |
| completed  | BOOLEAN    | Default false                   |
| created_at | TIMESTAMP  | Default current timestamp       |
| updated_at | TIMESTAMP  | Default current timestamp       |

---

## Relationships
- One-to-many: users → tasks
- Each task belongs to exactly one user
- Deleting a user should optionally cascade to their tasks (implementation detail)

---

## Constraints & Validation
- Email must be unique
- Task title cannot be empty
- User_id must reference an existing user
- Enforce referential integrity

---

## Out of Scope
- Indexes, advanced performance tuning
- Audit logs
- Multi-tenancy
