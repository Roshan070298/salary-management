from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.country import Country
from app.schemas.country import CountryCreate, CountryResponse, CountryUpdate

router = APIRouter(prefix="/countries", tags=["Countries"])


@router.post("", response_model=CountryResponse, status_code=status.HTTP_201_CREATED)
def create_country(payload: CountryCreate, db: Session = Depends(get_db)):
    existing = db.query(Country).filter(Country.name == payload.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Country already exists")
    country = Country(**payload.model_dump())
    db.add(country)
    db.commit()
    db.refresh(country)
    return country


@router.get("", response_model=list[CountryResponse])
def get_all_countries(db: Session = Depends(get_db)):
    return db.query(Country).all()


@router.get("/{country_id}", response_model=CountryResponse)
def get_country(country_id: int, db: Session = Depends(get_db)):
    country = db.query(Country).filter(Country.id == country_id).first()
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")
    return country

@router.patch("/{country_id}", response_model=CountryResponse)
def update_country(country_id: int, payload: CountryUpdate, db: Session = Depends(get_db)):
    country = db.query(Country).filter(Country.id == country_id).first()
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")
    
    update_data = payload.model_dump(exclude_unset=True)  # only update fields that were sent
    for field, value in update_data.items():
        setattr(country, field, value)
    
    db.commit()
    db.refresh(country)
    return country

@router.delete("/{country_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_country(country_id: int, db: Session = Depends(get_db)):
    country = db.query(Country).filter(Country.id == country_id).first()
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")
    db.delete(country)
    db.commit()