from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch

###Example Usage
if __name__ == "__main__":
    # docs = load_all_documents("data")
    store = FaissVectorStore("faiss_store")
    # store.build_from_documents(docs)        # rebuild with fixed text
    store.load()                           # load existing index
    # print(store.query("What machine learning projects has the candidate built?", top_k=3))
    rag_search = RAGSearch()
    query = "What machine learning projects has the candidate built?"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)