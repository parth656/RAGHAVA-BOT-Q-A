from src import fileloader
a=fileloader.mainLoader()
d=a.documentLoader()

print("Test run suceessfull")
from src.chunking import Chunker

b=Chunker(d)

b.recursive_overlap()
b.semantic_chunker()
b.para_chunk()
e=b.fixed_chunk()
print("All chunk run ")
from src.vectorizer import Vectorize
c=Vectorize(e)
# d=c.sparse_vector()
graph=c.load_or_create_graph_vectorstore()
# print(graph)