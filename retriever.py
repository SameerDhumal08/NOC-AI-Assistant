
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.runnables import RunnableLambda
from langchain_core.documents import Document

#created a Multi-Collection Retriever using LangChain and ChromaDB

CHROMA_DIR = "chroma_store"

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2" #Sentence Transformer embedding model used to convert text into numerical vectors
#This helps RAG application find relevant documents based on meaning, not just exact keyword matching.
'''Give text to the embedding model.
Model converts text into numerical vectors.
Store vectors in a vector database such as ChromaDB.
Convert the user's query into a vector.
Compare query vector with stored vectors.
Retrieve the most relevant documents.'''

def build_retriever(

    k_noc=3,  #k means the number of relevant documents we want to retrieve.
    k_tickets=3,
    k_guides=3,

):

#initialize the Hugging Face embedding model.
#Documents were converted into embeddings during the ingestion process.
#Now, when a user asks a question, the embedding model converts that question into a vector.
#ChromaDB uses that vector to search for similar document embeddings.
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBED_MODEL
    )

#Connect to three ChromaDB collections
    noc_store = Chroma(
        collection_name="noc",
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR,
    )

    ticket_store = Chroma(
        collection_name="noc_tickets",
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR,
    )

    guide_store = Chroma(
        collection_name="noc_guides",
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR,
    )

#Create three retrievers
    noc_retriever = noc_store.as_retriever( #It converts a vector store into a LangChain retriever.
        search_kwargs={"k": k_noc}
    )

    ticket_retriever = ticket_store.as_retriever(
        search_kwargs={"k": k_tickets}
    )

    guide_retriever = guide_store.as_retriever(
        search_kwargs={"k": k_guides}
    )

#def retrieve() → Defines a function.
#query: str → Accepts a query as a string.
#-> list[Document] → Indicates that the function returns a list of Document objects.
    def retrieve(query: str) -> list[Document]:

        docs = []

        docs.extend( #extend() adds those documents to the docs list.
            noc_retriever.invoke(query) #It retrieves up to 3 relevant documents.extend Adds individual documents to the existing list.
        )

        docs.extend(
            ticket_retriever.invoke(query)
        )

        docs.extend(
            guide_retriever.invoke(query)
        )

        return docs

    return RunnableLambda(retrieve) # RunnableLambda() wraps that function into a LangChain Runnable.
#LangChain uses Runnable components to connect different stages of an AI pipeline.
