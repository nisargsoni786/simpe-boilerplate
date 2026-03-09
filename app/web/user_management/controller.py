"""User management controller. Class-based routes using fastapi_utils.cbv."""

from fastapi import APIRouter
from fastapi_utils.cbv import cbv

user_management_router = APIRouter(prefix="/users", tags=["User Management"])


@cbv(user_management_router)
class UserManagementController:
    """
    Controller for user management HTTP endpoints.

    Add user CRUD and other routes here.
    """

    pass  # Add routes later
