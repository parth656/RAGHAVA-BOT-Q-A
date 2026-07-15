from langchain_text_splitters import RecursiveCharacterTextSplitter,CharacterTextSplitter
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings


class Chunker:
    def __init__(self, documents):
        self.documents = documents

    def recursive_overlap(self):
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
        chunks = splitter.split_documents(self.documents)
        print("Recursive Chunking run successfully")
        return chunks

    def semantic_chunker(self):
        embed = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        split = SemanticChunker(
            embeddings=embed, breakpoint_threshold_type="percentile"
        )
        chunks = split.split_documents(self.documents)
        print("Semantic chunk run successfully")
        return chunks
    
    def para_chunk(self):
        
        splitter=CharacterTextSplitter(separator="\n\n",chunk_size=500)
        chunks=splitter.split_documents(self.documents)
        print("Semantic chunk created")
        return chunks
    
    def fixed_chunk(self):
        splitter=CharacterTextSplitter(chunk_size=500)
        chunks=splitter.split_documents(self.documents)
        print("Fixed chunk created")
        return chunks

    