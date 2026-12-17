
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import Household, Room

from api.schemas.room import RoomCreate, RoomResponse, RoomUpdate


router = APIRouter(
    prefix="/rooms",
    tags=["Rooms"]
)


@router.get("/", response_model=list[RoomResponse])
def get_rooms(db: Session = Depends(get_db)):
    statement = select(Room)
    rooms = db.scalars(statement).all()

    return rooms


@router.post("/", response_model=RoomResponse, status_code=201)
def create_room(
    room_data: RoomCreate,
    db: Session = Depends(get_db)
):
    household = db.get(Household, room_data.household_id)

    if household is None:
        raise HTTPException(
            status_code=404,
            detail="Household not found"
        )

    room = Room(
        household_id=room_data.household_id,
        name=room_data.name,
        description=room_data.description
    )

    db.add(room)
    db.commit()
    db.refresh(room)

    return room


@router.get("/{room_id}", response_model=RoomResponse)
def get_room(
    room_id: UUID,
    db: Session = Depends(get_db)
):
    room = db.get(Room, room_id)

    if room is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    return room


@router.put("/{room_id}", response_model=RoomResponse)
def update_room(
    room_id: UUID,
    room_data: RoomUpdate,
    db: Session = Depends(get_db)
):
    room = db.get(Room, room_id)

    if room is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    room.name = room_data.name
    room.description = room_data.description

    db.commit()
    db.refresh(room)

    return room


@router.delete("/{room_id}", status_code=204)
def delete_room(
    room_id: UUID,
    db: Session = Depends(get_db)
):
    room = db.get(Room, room_id)

    if room is None:
        raise HTTPException(
            status_code=404,
            detail="Room not found"
        )

    db.delete(room)
    db.commit()
