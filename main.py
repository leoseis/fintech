from fastapi import FastAPI

from schemas import AccountCreate
from pydantic import BaseModel, EmailStr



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
def get_accounts():
       return {"accounts": accounts}

@app.get("/accounts/{account_id}")
def get_account(account_id: int):
       for account in accounts:
           if account["id"] == account_id:
               return account

       return {"message": "Account not found"}

# REQUEST SCHEMA
class AccountCreate(BaseModel):
    account_name: str
    account_number: str
    balance: float
    email: EmailStr
    currency: str


# CREATE ACCOUNT
@app.post("/accounts/", status_code=201)
def create_account(account: AccountCreate):

    new_account = account.model_dump()

    accounts.append(new_account)

    return new_account