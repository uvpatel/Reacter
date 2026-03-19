from pydantic import BaseModel

# User Model

class User(BaseModel):
    id: int
    name: str = 'Uv Patel'
    email: str
    mobile: int
    password: str
    is_active: bool = True
    

input_data = { 'id': 1, 'email': 'L5w0u@example.com', 'mobile': 1234567890, 'password': '12345678' , 'is_active': True }


user = User(**input_data)

print(user)
