from fastapi import FastAPI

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

@app.post("/accounts")
def create_account(account: dict):
       new_account = {
           "id": len(accounts) + 1,
           "account_name": account["account_name"],
           "account_number": account["account_number"],
           "balance": account.get("balance", 0),
           "currency": account.get("currency", "NGN")
       }
       accounts.append(new_account)
       return new_account

