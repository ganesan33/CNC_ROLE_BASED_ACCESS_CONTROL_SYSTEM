from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.routes.roles import router as roles_router
from app.routes.permissions import router as permissions_router

app = FastAPI(
    title="RBAC System API",
    description="Role-Based Access Control System",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(roles_router)
app.include_router(permissions_router)


@app.get("/health")
def health_check():
    return {"status": "healthy"}
