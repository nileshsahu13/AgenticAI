from pydantic import BaseModel, EmailStr
from typing import Optional, Dict

class Patient(BaseModel):
    name: str
    age: int
    weight: int
    email: EmailStr
    gender: Optional[str] = None
    contact_details: Dict[str, str]


# a = [2, 3, 4, 5]

# if 3 in [2, 3, 4, 5]:
#     print("yes")
