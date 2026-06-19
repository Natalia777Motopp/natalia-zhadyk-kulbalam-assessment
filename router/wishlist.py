from os.path import exists

from schemas import PostBase, PostDisplay, PostImage, PostUpdate, UserBase, Wishlist
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from db.database import get_db
from db import db_user, db_wishlist
from auth.oauth2 import get_current_user
from datetime import datetime

from . import product

router = APIRouter(
    prefix='/wishlists',
    tags=['wishlists']
)


#Create wishlist by user
@router.post('/'/{product_id})
def create_wishlist(db: Session = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    wishlist = db_wishlist.create_empty_wishlist(db, current_user.id)
    return wishlist

#Get a wishlist
@router.get("/", response_model=list[schemas.Wishlist])
def get_wishlist(
    category: str | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.DbWishlist)
    if category:
        query = query.filter(models.DbWishlist.category == category)
    return query.all()


#Delete a wishlist

@router.delete('/{product_id}')
def delete_wishlist(
    wishlist_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(security.get_current_user)
):
    ad = db.query(models.DbWishlist).filter(models.DbWishlist.id == wishlist_id).first()
    if not ad:
        raise HTTPException(status_code=404, detail="Product niet gevonden")
    if ad.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Niet toegestaan")
    db.delete(ad)
    db.commit()
    return {"message": "Product verwijderd"}

#Get an wishlist
@router.get('/{product_id}/exists')
def get_or_create_wishlist_by_user(order_status: WishlistStatus = WishlistStatus.PENDING, db: Session = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return db_wishlists.get_or_create_wishlist_by_user(db, current_user.id, get_wishlist)







