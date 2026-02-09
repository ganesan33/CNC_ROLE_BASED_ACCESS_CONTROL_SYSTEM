# 🐛 Backend Debugging Challenge: The "Broken" RBAC System

## 📖 Scenario
You have just joined the team as a Senior Backend Engineer. Your predecessor shipped a critical **Role-Based Access Control (RBAC) System** right before leaving the company.

Management thinks it works because "the server starts" and "PRs were merged".
**The reality? It's a disaster.**

Users are accessing resources they shouldn't, authentication is compromised, and permissions are behaving unpredictably. Your job is to save the day.

## 🎯 Your Mission
You have **[Time Limit]** to find and fix as many logical, security, and authorization bugs as possible.

**The system MUST:**
1.  Authenticate users securely with proper token validation.
2.  Enforce role-based permissions correctly (users can only access what they're authorized to).
3.  Handle user account states properly (active/disabled).
4.  Protect all sensitive endpoints with proper authorization.
5.  Handle errors gracefully without crashing or leaking info.

## 🛠️ Tech Stack
- **Python**: Runtime
- **FastAPI**: API Framework
- **MySQL**: Database
- **python-jose**: JWT Handling

## ❌ What is Broken?
We don't know the full extent, but we've seen reports of:
- **Unauthorized Access**: Users accessing resources without proper permissions.
- **Zombie Sessions**: Tokens that never seem to expire.
- **Ghost Users**: Disabled accounts still logging in.
- **Permission Chaos**: Unpredictable permission checks.

## ✅ Definition of Done
To complete the challenge, you must ensure:
1.  **Token Security**: JWT tokens are validated properly including expiration.
2.  **Account Control**: Disabled users cannot authenticate.
3.  **Authorization Enforcement**: All endpoints require proper permissions.
4.  **Permission Integrity**: Permission checks are accurate and consistent.
5.  **Stability**: The server stays up under load and invalid inputs.

## 🚀 How to Start
1.  `pip install -r requirements.txt`
2.  Create a MySQL database and run the schema:
    ```bash
    mysql -u root -p < schema.sql
    ```
3.  Configure your `.env` file with database credentials
4.  `uvicorn app.main:app --reload`
5.  Access API docs at `http://localhost:8000/docs`
6.  **Start Hunting!**

Good luck. You'll need it.
