from pydantic import BaseModel,Field,validator
from typing import Optional
from bson.objectid import ObjectId

class project(BaseModel): #shakl el project da 
    id: Optional [ObjectId] = Field(None,alias="_id")
    project_id:str = Field(...,min_length=1)

    @validator('project_id') #rules f ktabet el id 
    def validate_project_id(cls,value):
        if not value.isalnum():
            raise ValueError('project_id must be alphanumeric')
        return value
    
    class Config: #mmkn my3rfsh yt3amel m3 ObjectId f da 3lshan 2a2olo myt3melsh m3ah 
        arbitrary_types_allowed=True

    @classmethod
    def get_indexes(cls):
        return [
            {
                "key":[
                    ("project_id",1)
                ],
                "name":"project_id_index_1",
                "unique":True
            }
        ]