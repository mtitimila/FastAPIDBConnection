from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from config.database import get_db, Base, engine
from schemas.db_model import Item
from schemas.db_schema import ItemSchema
app = FastAPI()

Base.metadata.create_all(bind=engine)
@app.get("/")
async def root(db : Session = Depends(get_db)):
    return db.query(Item).all()

@app.post("/items/")
async def create_item(item: ItemSchema, db: Session = Depends(get_db)):
    db_item = Item(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.put("/items/{item_id}")
async def update_item(item_id: int, item: ItemSchema, db: Session = Depends(get_db)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    db_item.item_name = item.item_name
    db_item.item_description = item.item_description
    db_item.item_price = item.item_price
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/items/{item_id}")
async def read_item(item_id: int, db: Session = Depends(get_db)):
    return db.query(Item).filter(Item.id == item_id).first()

@app.delete("/items/{item_id}")
async def delete_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(db_item)
    db.commit()
    return {
        "Deleted Item Id": item_id
    }