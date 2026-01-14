from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from schema.cages_schema import CageResponse, CageRequest
from controller.cages_controller import CageController
from utils.dependencies import get_current_user_id 

router = APIRouter()

# ---------- DEPENDENCY ----------
def get_cage_controller(db: Session = Depends(get_db)):
    return CageController(db)

# ---------------- CREATE ----------------
@router.post(
    "/",
    response_model=CageResponse,
    summary="Create a new cage",
)
def create_cage(
    data: CageRequest,
    user_id: str = Depends(get_current_user_id),
    controller: CageController = Depends(get_cage_controller)
    ):
    """
    Create a new cage.
    Example payload:
    {
        "name": "Large Bird Cage"
    }
    """
    return controller.create(data, user_id=user_id)

# ---------------- READ ONE ----------------
@router.get(
    "/{cage_id}",
    response_model=CageResponse,
    summary="Get a cage by ID",
)
def get_cage(
    cage_id: str,
    user_id: str = Depends(get_current_user_id),
    controller: CageController = Depends(get_cage_controller)
    ):
    """
    Retrieve a cage by its UUID.
    """
    return controller.get_by_id(cage_id, user_id=user_id)

# ---------------- READ ALL ----------------
@router.get(
    "/",
    response_model=List[CageResponse],
    summary="Get all cages",
)
def get_all_cages(
    skip: int = 0,
    limit: int = 100,
    user_id: str = Depends(get_current_user_id),
    controller: CageController = Depends(get_cage_controller)
    ):
    """
    Retrieve a list of cages with optional pagination.
    - skip: number of items to skip
    - limit: maximum number of items to return
    """
    return controller.get_all(skip=skip, limit=limit, user_id=user_id)

# ---------------- UPDATE ----------------
@router.put(
    "/{cage_id}",
    response_model=CageResponse,
    summary="Update a cage",
)
def update_cage(
    cage_id: str,
    data: CageRequest,
    user_id: str = Depends(get_current_user_id),
    controller: CageController = Depends(get_cage_controller)
    ):
    """
    Update an existing cage by its UUID.
    Example payload:
    {
        "name": "Updated Cage"
    }
    """
    return controller.update(cage_id, data, user_id=user_id)

# ---------------- DELETE ----------------
@router.delete(
    "/{cage_id}",
    response_model=CageResponse,
    summary="Delete a cage",
)
def delete_cage(
    cage_id: str,
    user_id: str = Depends(get_current_user_id),
    controller: CageController = Depends(get_cage_controller)
    ):
    """
    Delete a cage by its UUID.
    """
    return controller.delete(cage_id, user_id)
