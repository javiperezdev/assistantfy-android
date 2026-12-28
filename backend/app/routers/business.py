from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.auth import get_current_owner
from app.db import get_session
from app.models import Business
from app.schemas.business import BusinessCreate

router = APIRouter(prefix="/business", tags=["business"])


@router.post("", response_model=Business, status_code=status.HTTP_201_CREATED)
def create_business(
    payload: BusinessCreate,
    owner: UUID = Depends(get_current_owner),
    session: Session = Depends(get_session),
) -> Business:
    if session.get(Business, owner) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El negocio ya existe para este usuario",
        )
    business = Business(id=owner, name=payload.name, timezone=payload.timezone)
    session.add(business)
    session.commit()
    session.refresh(business)
    return business


@router.get("", response_model=Business)
def get_my_business(
    owner: UUID = Depends(get_current_owner),
    session: Session = Depends(get_session),
) -> Business:
    business = session.get(Business, owner)
    if business is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Negocio no encontrado",
        )
    return business


@router.get("/{business_id}", response_model=Business)
def get_business_by_id(
    business_id: UUID,
    owner: UUID = Depends(get_current_owner),
    session: Session = Depends(get_session),
) -> Business:
    if business_id != owner:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes acceso a este negocio",
        )
    business = session.get(Business, business_id)
    if business is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Negocio no encontrado",
        )
    return business
