from pydantic import BaseModel, field_validator , model_validator


class User(BaseModel):
    username: str
    
    @field_validator('username')
    def username_length(cls,v):
        if len(v) < 3:
            raise ValueError('Username must be at least 3 characters long')
        return v
    

class SignupData(BaseModel):
    username: str
    email: str
    password: str
    
    @model_validator(mode='before')
    def validate_signup_data(cls, values):
        if 'username' not in values or len(values['username']) < 3:
            raise ValueError('Username must be at least 3 characters long')
        if 'email' not in values or '@' not in values['email']:
            raise ValueError('Invalid email address')
        if 'password' not in values or len(values['password']) < 8:
            raise ValueError('Password must be at least 8 characters long')
        return values
    def password_match(cls,v):
        if v.password != v.confirm_password:
            raise ValueError('Passwords do not match')
        return v