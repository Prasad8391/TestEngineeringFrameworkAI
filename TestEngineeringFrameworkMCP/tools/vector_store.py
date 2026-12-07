import chromadb

class VectorStore:

    client = chromadb.PersistentClient(path="./vectordb")

    collection = client.get_or_create_collection(
        name="testknowledge"
    )

    @staticmethod
    def add_document(text):

        VectorStore.collection.add(
            documents=[text],
            ids=[str(hash(text))]
        )

    @staticmethod
    def search(query):

        result = VectorStore.collection.query(
            query_texts=[query],
            n_results=3
        )

        docs = result["documents"]

        if docs:
            return "\n".join(docs[0])

        return ""