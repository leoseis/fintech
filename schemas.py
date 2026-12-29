from pydantic import BaseModel, Field

class AccountCreate(BaseModel):
   account_name: str = Field(min_length=2, max_length=80)
   account_number: str = Field(min_length=10, max_length=10)
   balance: float = Field(default=0, ge=0)
   currency: str = Field(default="NGN", min_length=3, max_length=3)