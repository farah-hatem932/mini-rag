# ely hyshel el chunks ely et2ta3et mn el file
from pydantic import BaseModel,Field,validator
from typing import Optional
from bson.objectid import ObjectId

class DataChunk(BaseModel): # shakl el data bta3et el project
    id: Optional [ObjectId] = Field(None,alias="_id") #3lshan ytshaf mn bara none 3lshan lw msh mwgod yb2a none
    chunk_text : str =Field(...,min_length=1)
    chunk_metadata:dict
    chunk_order:int=Field(...,gt=0)
    chunk_project_id:ObjectId


    class Config: #mmkn my3rfsh yt3amel m3 ObjectId f da 3lshan 2a2olo myt3melsh m3ah 
        arbitrary_types_allowed=True
    
    @classmethod
    def get_indexes(cls):
        return [
            {
                "key":[
                    ("chunk_project_id",1)
                ],
                "name":"chunk_project_id_1",
                "unique":False
            }
        ]
