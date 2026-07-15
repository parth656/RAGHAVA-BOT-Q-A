from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader,Docx2txtLoader,TextLoader,JSONLoader
class mainLoader():
    def __init__(self,path="data"):
        self.documents=[]
        self.path=path
    
    def documentLoader(self):
        self.documents+=DirectoryLoader(self.path,glob="**/*.pdf",loader_cls=PyPDFLoader).load()
        print("PDF Loaded Successfully")
        self.documents+=DirectoryLoader(self.path,glob="**/*.docx",loader_cls=Docx2txtLoader).load()
        print("DOCX Loaded Successfully")
        self.documents+=DirectoryLoader(self.path,glob="**/*.txt",loader_cls=TextLoader,loader_kwargs={"encoding":"utf-8"}).load()
        print("TEXT Loaded Successfully")
        self.documents+=DirectoryLoader(self.path,glob="**/*.json",loader_cls=JSONLoader,loader_kwargs={"jq_schema":".","text_content":False}).load()
        print("JSON Loaded Successfully")
        print(f"All {len(self.documents)} files loaded Successfully.")
        return self.documents
        
        