from .BaseDataModel import BaseDataModel
from .db_schemes import Asset
from .enums.DataBaseEnum import DataBaseEnum 
from bson import ObjectId


class AssetModel(BaseDataModel):
    def __init__(self,db_client:object):
        super().__init__(db_client=db_client)
        self.collection=self.db_client[DataBaseEnum.COLLECTION_ASSET_NAME.value]

    @classmethod #3lshan el __init__ fun not async w el init_collection async fa ha3mel el function dy 3lshan tnady 3la el etnen 
    async def create_instance(cls,db_client:object):
        instance=cls(db_client)
        await instance.init_connection()
        return instance
    async def init_connection(self):#ashof el collection msh mwgod a3mel el index 
        all_collections= await self.db_client.list_collection_names()
        if DataBaseEnum.COLLECTION_ASSET_NAME.value not in all_collections: #lw mfesh b2a collection hy3mel collection
            self.collection=self.db_client[DataBaseEnum.COLLECTION_ASSET_NAME.value]
            indexes=Asset.get_indexes()
            for index in indexes:
                await self.collection.create_index(
                    index["key"],
                    name=index["name"],
                    unique=index["unique"])
    
    async def create_asset(self,asset:Asset): # y3mel asset y7fzha f mongodb nfsha 
        result = await self.collection.insert_one(asset.dict(by_alias=True,exclude_unset=True))
        asset.id=result.inserted_id

        return asset
    
    async def get_all_project_assets(Self,asset_project_id:str): # bygeb kol el mlfat ely khasa b mashro3 mo3yan w y7wel l objectid 3lshan l mongo mbtst2belsh string

        return await self.collection.find(
            {
                "asset_project_id":ObjectId(asset_project_id) if isinstance (asset_project_id,str) else asset_project_id
            }
        ).tolist(length=None) #btraga3 kol el assets el khasa bl project da 