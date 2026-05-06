
from pydantic import BaseModel, Field 


class Quote(BaseModel):
    text: str = Field(min_length=3, max_length=200)
    author: str = Field(min_length=3, max_length=20)
    category: str = Field(min_length=4, max_length=20)
    
