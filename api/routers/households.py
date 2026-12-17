
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from uuid import UUID

from database.dependencies import get_db
from database.models import Household

from api.schemas.household import (
    HouseholdCreate,
    HouseholdResponse,
    HouseholdUpdate
)

router = APIRouter(
    prefix="/households",
    tags=["Households"]
)


@router.get("/", response_model=list[HouseholdResponse])
def get_households(db: Session = Depends(get_db)):
    statement = select(Household)
    households = db.scalars(statement).all()

    return households


@router.post("/", response_model=HouseholdResponse, status_code=201)
def create_household(
    household_data: HouseholdCreate,
    db: Session = Depends(get_db)
):
    household = Household(name=household_data.name)

    db.add(household)
    db.commit()
    db.refresh(household)

    return household


@router.get("/{household_id}", response_model=HouseholdResponse)
def get_household(
    household_id: UUID,
    db: Session = Depends(get_db)
):
    household = db.get(Household, household_id)

    if household is None:
        raise HTTPException(
            status_code=404,
            detail="Household not found"
        )

    return household


@router.put("/{household_id}", response_model=HouseholdResponse)
def update_household(
    household_id: UUID,
    household_data: HouseholdUpdate,
    db: Session = Depends(get_db)
):
    household = db.get(Household, household_id)

    if household is None:
        raise HTTPException(
            status_code=404,
            detail="Household not found"
        )

    household.name = household_data.name

    db.commit()
    db.refresh(household)

    return household


@router.delete("/{household_id}", status_code=204)
def delete_household(
    household_id: UUID,
    db: Session = Depends(get_db)
):
    household = db.get(Household, household_id)

    if household is None:
        raise HTTPException(
            status_code=404,
            detail="Household not found"
        )

    db.delete(household)
    db.commit()
