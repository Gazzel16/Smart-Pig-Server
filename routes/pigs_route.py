from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import get_db
from controller.pigs_controller import PigController
from model.pig_model import PigRequest, PigResponse, PigBuyerName, PigCountResponse
from typing import List
from fastapi import Form, File, UploadFile
from datetime import datetime
from utils.dependencies import get_current_user_id 


router = APIRouter()

# ---------- DEPENDENCY ----------
def get_controller(db: Session = Depends(get_db)) -> PigController:
    return PigController(db)

# ---------------- CREATE ----------------
@router.post(
    "/",
    response_model=PigResponse,
    summary="Create a new pig",
)
async def create_pig(
    name: str = Form(...),
    breed: str = Form(None),
    pigType: str = Form(None),
    age: int = Form(None),
    price: float = Form(None),
    illness: str = Form(None),
    vaccine: str = Form(None),
    vaccineDate: datetime = Form(None),
    vaccineNextDue: datetime = Form(None),
    healthStatus: str = Form(None),
    lastCheckup: datetime = Form(None),
    isAlive: bool = Form(True),
    origin: str = Form(None),
    buyerName: str = Form(None),
    isSold: bool = Form(False),
    cageId: str = Form(None),
    image: UploadFile = File(None),
    gender: str = Form(None),
    birthDate: str = Form(None),
    status: str = Form(None),
    weight: str = Form(None),
    feed: str = Form(None),
    
    user_id: str = Depends(get_current_user_id),
    controller: PigController = Depends(get_controller)
):
    """
    Create a new pig with optional image upload.
    """
    data = PigRequest(
        name=name,
        breed=breed,
        pigType=pigType,
        age=age,
        price=price,
        illness=illness,
        vaccine=vaccine,
        vaccineDate=vaccineDate,
        vaccineNextDue=vaccineNextDue,
        healthStatus=healthStatus,
        lastCheckup=lastCheckup,
        isAlive=isAlive,
        origin=origin,
        buyerName=buyerName,
        isSold=isSold,
        cageId=cageId,
        gender=gender,
        birthDate=birthDate,
        status=status,
        weight=weight,
        feed=feed,
        user_id=user_id
    )
    return controller.create(user_id=user_id, data=data, image=image)

# ---------------- PIGS COUNT ----------------
@router.get(
    "/cages/{cage_id}/pigs/count",
    response_model=PigCountResponse,
    summary="Get the number of pigs in a cage",
    description="Returns the total number of pigs that belong to the specified cage.",
)
def get_pig_count(
    cage_id: str,
    user_id: str = Depends(get_current_user_id),
    db: Session = Depends(get_db)
    ):
    """
    Get pigs count by cage ID.
    """
    controller = PigController(db)
    return controller.get_pigs_count_by_cage_id(cage_id, user_id=user_id)

# ---------------- READ PIG BY CAGE ID ----------------
@router.get(
    "/cage/{cage_id}",
    response_model=List[PigResponse],
    summary="Get pigs by cage ID",
)
def get_pigs_by_cage_id(
    cage_id: str,
    user_id: str = Depends(get_current_user_id),
    skip: int = Query(0, description="Number of items to skip"),
    limit: int = Query(100, description="Maximum number of items to return"),
    
    db: Session = Depends(get_db)
):
    controller = PigController(db)
    return controller.get_pigs_by_cage_id(user_id=user_id, cage_id=cage_id, skip=skip, limit=limit)

# ---------------- READ ALL ----------------
@router.get(
    "/",
    response_model=List[PigResponse],
    summary="Get all pigs",
    description="""
Retrieve a list of pigs with optional pagination.

- **skip**: number of items to skip
- **limit**: maximum number of items to return
"""
)
def list_pigs(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(100, gt=0, le=1000, description="Maximum number of items to return"),
    user_id: str = Depends(get_current_user_id),
    controller: PigController = Depends(get_controller)
):
    """
    Returns a paginated list of pigs.
    Example:
    [
      {
        "id": "0bb17c39-e8c1-46d2-9338-c3dd29b2fff4",
        "name": "Babe",
        "breed": "Large White",
        "age": 6,
        "price": 5000,
        "illness": "None",
        "vaccine": "Up to date",
        "isSold": false,
        "cageId": "cage_1",
        "cageName": "Cage A",
        "gender": "Male",
        "status": "Alive",
        "birthDate": "2025-06-01",
        "weight": "120 kg",
        "qr_url": "/static/qrcodes/0bb17c39-e8c1-46d2-9338-c3dd29b2fff4.png",
        "image_url": "https://res.cloudinary.com/.../babe.png",
        "vaccineDate": "2025-06-10T00:00:00Z",
        "vaccineNextDue": "2025-12-10T00:00:00Z",
        "healthStatus": "Healthy",
        "lastCheckup": "2025-11-01T00:00:00Z",
        "isAlive": true,
        "origin": "Farm A",
        "buyerName": null,
        "createdAt": "2025-06-01T09:00:00Z",
        "updatedAt": "2025-11-21T09:31:31Z"
      }
    ]
    """
    return controller.get_all(user_id=user_id, skip=skip, limit=limit)

# ---------------- READ ONE ----------------
@router.get(
    "/{pig_id}",
    response_model=PigResponse,
    summary="Get a pig by ID",
)
def get_pig(
    pig_id: str,
    user_id: str = Depends(get_current_user_id),
    controller: PigController = Depends(get_controller)
    ):
    """
    Retrieve a single pig by its UUID.
    """
    return controller.get_by_id(pig_id=pig_id, user_id=user_id)

# ---------------- ANALYTICS ----------------
@router.get(
    "/analytics/summary",
    summary="Get pigs analytics",
    description="Returns the number of sold and unsold pigs and the total earnings",
)
def get_pigs_analytics(
    user_id: str = Depends(get_current_user_id),
    controller: PigController = Depends(get_controller)):
    """
    Retrieve analytics about pigs.
    """
    return controller.get_pigs_analytics(user_id = user_id)

@router.get(
    "/analytics/summary/{year}/{month}",
    summary="Get pigs analytics by period",
    description="Returns the number of sold and unsold pigs and the total earnings by period",
)
def get_analytics_for_period(
    year: int,
    month: int,
    user_id: str = Depends(get_current_user_id),
    controller: PigController = Depends(get_controller)
    ):
    """
    Retrieve analytics about pigs.
    """
    return controller.get_analytics_for_period(year=year, month=month, user_id=user_id)

# ---------------- UPDATE ----------------
@router.put(
    "/{pig_id}",
    response_model=PigResponse,
    summary="Update a pig",
)
async def update_pig(
    pig_id: str,
    name: str = Form(...),
    breed: str = Form(None),
    pigType: str = Form(None),
    age: int = Form(None),
    price: float = Form(None),
    illness: str = Form(None),
    vaccine: str = Form(None),
    vaccineDate: datetime = Form(None),
    vaccineNextDue: datetime = Form(None),
    healthStatus: str = Form(None),
    lastCheckup: datetime = Form(None),
    isAlive: bool = Form(True),
    origin: str = Form(None),
    buyerName: str = Form(None),
    isSold: bool = Form(False),
    cageId: str = Form(None),
    image: UploadFile = File(None),
    gender: str = Form(None),
    birthDate: str = Form(None),
    status: str = Form(None),
    weight: str = Form(None),
    feed: str = Form(None),
    
    user_id: str = Depends(get_current_user_id),
    controller: PigController = Depends(get_controller)
):
    """
    Update an existing pig by its UUID, optionally updating the image.
    """
    data = PigRequest(
        name=name,
        breed=breed,
        pigType=pigType,
        age=age,
        price=price,
        illness=illness,
        vaccine=vaccine,
        vaccineDate=vaccineDate,
        vaccineNextDue=vaccineNextDue,
        healthStatus=healthStatus,
        lastCheckup=lastCheckup,
        isAlive=isAlive,
        origin=origin,
        buyerName=buyerName,
        isSold=isSold,
        cageId=cageId,
        gender=gender,
        birthDate=birthDate,
        status=status,
        weight=weight,
        feed=feed,
        user_id=user_id
    )
    return controller.update(user_id=user_id, pig_id=pig_id, data=data, image=image)

# ---------------- PATCH PIG BUYER NAME ----------------

@router.patch(
        "/{pig_id}/buyer_name",
        response_model=PigResponse,
        summary="Update buyer name only"
)

def update_pig_buyer_name(
    pig_id: str,
    data: PigBuyerName,
    user_id: str = Depends(get_current_user_id),
    controller: PigController = Depends(get_controller)
):
    return controller.pig_buyer_name(pig_id=pig_id, data=data, user_id=user_id)

# ---------------- DELETE ----------------
@router.delete(
    "/{pig_id}",
    response_model=PigResponse,
    summary="Delete a pig",
)
def delete_pig(
    pig_id: str,
    user_id: str = Depends(get_current_user_id),
    controller: PigController = Depends(get_controller)):
    """
    Delete a pig by its UUID.
    """
    return controller.delete(pig_id=pig_id, user_id=user_id)
