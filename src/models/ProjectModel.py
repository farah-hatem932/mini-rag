from .BaseDataModel import BaseDataModel
from .db_schemes import project
from .enums.DataBaseEnum import DataBaseEnum 

class ProjectModel(BaseDataModel):
    def __init__(self,db_client:object):
        super().__init__(db_client=db_client)
        self.collection=self.db_client[DataBaseEnum.COLLECTION_CHUNK_NAME.value]

    @classmethod #3lshan el __init__ fun not async w el init_collection async fa ha3mel el function dy 3lshan tnady 3la el etnen 
    async def create_instance(cls,db_client:object):
        instance=cls(db_client)
        await instance.init_connection()
        return instance

    async def init_connection(self):#ashof el collection msh mwgod a3mel el index 
        all_collections= await self.db_client.list_collection_names()
        if DataBaseEnum.COLLECTION_PROJECT_NAME not in all_collections:
            self.collection=self.db_client[DataBaseEnum.COLLECTION_PROJECT_NAME.value]
            indexes=project.get_indexes()
            for index in indexes:
                await self.collection.create_index(
                    index["key"],
                    name=index["name"],
                    unique=index["unique"] 
                )
    async def create_project(self,project: Project):

        result=await self.collection.insert_one(project.dict(by_alias=True,exclude_unset=True))
        project.id=result.inserted_id
        return project
    
    async def get_project_or_create_one(self,project_id:str): #3lshan el id aslan optional 
        record= await self.collection.find_one(
            {
                "project_id":project_id
            }
        )
        if record is None:
            #create new project id
            project=project(project_id=project_id)
            project = await self.create_project(project=project)

            return project
        return Project(**record) #by7wel el dict 
    
    async def get_all_projects(self,page:int=1,page_size:int=10):
        # count total number of documents
        total_documents=await self.collection.count_documents({})
        total_pages=total_documents//page_size
        if total_documents % page_size>0:
            total_pages+=1

        cursor=self.collection.find().skip((page-1)*page_size).limit(page_size) #bagination mo2asher
        projects=[]
        async for document in cursor:
            projects.append(
                Project(**document)
            )
        return projects,total_pages
