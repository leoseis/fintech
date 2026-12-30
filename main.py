
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import Base, SessionLocal, engine
from models import Account


class AccountCreate(BaseModel):
    account_name: str
    account_number: str
    balance: float
    currency: str


Base.metadata.create_all(bind=engine)
#
def get_db():
      db = SessionLocal()
      try:
          yield db
      finally:
          db.close()


# uvicorn main:app --reload

app = FastAPI(
    title="Digital Fortress Banking API",
    description="A training API for learning Open Banking concepts",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Digital Fortress Bank API",
        "status": "API is running"
    }

@app.get("/about")
def about():
    return {
        "project": "Digital Fortress Banking API",
        "purpose": "Learning API development with FastAPI"
    }


@app.get("/health")
def health():
    return {
        "status": "Healthy",

    }




accounts = [
    {
        "id": 1,
        "account_name": "Ada Okafor",
        "account_number": "1000000001",
        "balance": 150000.00,
        "currency": "NGN"
    },
    {
        "id": 2,
        "account_name": "Tunde Bello",
        "account_number": "1000000002",
        "balance": 85000.00,
        "currency": "NGN"
    },


    {
    
    "id": 3,
    "account_name": "Musa Ibrahim",
     "account_number": "1000000003",
     "balance": 50000,
     "currency": "NGN"
   }
]

@app.get("/accounts")
def get_accounts(db: Session = Depends(get_db)):
       return db.query(Account).all()

@app.get("/accounts/{account_id}")
def get_account(
       account_id: int,
       db: Session = Depends(get_db)
   ):
       account = db.query(Account).filter(
           Account.id == account_id
       ).first()

       if account is None:
           raise HTTPException(
               status_code=404,
               detail="Account not found"
           )

       return account

@app.post("/accounts", status_code=201)
def create_account(
       account_data: AccountCreate,
       db: Session = Depends(get_db)
   ):
       existing = db.query(Account).filter(
           Account.account_number == account_data.account_number
       ).first()

       if existing:
           raise HTTPException(
               status_code=409,
               detail="Account number already exists"
           )

       account = Account(
           account_name=account_data.account_name,
           account_number=account_data.account_number,
           balance=account_data.balance,
           currency=account_data.currency
       )

       db.add(account)
       db.commit()
       db.refresh(account)
       return account