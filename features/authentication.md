# Authentication Specification

## Purpose
Define how users authenticate and how identity is securely shared
between the frontend and backend.

This application uses JWT-based authentication.
The backend is stateless and does not store sessions.

---

## Authentication Model
- Authentication is handled on the frontend
- A JWT token is issued after successful login/signup
- The token represents the authenticated user
- The backend verifies the token on every request

---

## Token Format
- JSON Web Token (JWT)
- Signed using a shared secret
- Contains:
  - user_id (string or UUID)
  - issued_at timestamp
  - expiration timestamp

---

## Frontend Responsibilities
- Provide signup and login UI
- Obtain JWT after authentication
- Store JWT securely (HTTP-only cookie or memory)
- Attach JWT to every API request:

Authorization: Bearer <token>

---

## Backend Responsibilities
- Reject unauthenticated requests
- Verify JWT signature and expiration
- Extract user_id from token
- Enforce user-level access control
- Never trust user_id from client input alone

---

## Security Rules
- All protected endpoints require a valid JWT
- Tokens must expire automatically
- Backend must be stateless
- No session storage in database
- If token is invalid or expired → return 401 Unauthorized

---

## Error Handling
- Missing token → 401 Unauthorized
- Invalid token → 401 Unauthorized
- Expired token → 401 Unauthorized

---

## Out of Scope
- Password hashing details
- OAuth / social login
- Refresh token rotation
