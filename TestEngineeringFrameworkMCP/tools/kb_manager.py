import os
import chromadb

class KBManager:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="./vectordb"
        )

        self.collection = self.client.get_or_create_collection(
            name="test_engineering_kb"
        )

    def load_kb(self):

        kb_folder = "kb"

        for file_name in os.listdir(kb_folder):

            file_path = os.path.join(
                kb_folder,
                file_name
            )

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as f:

                content = f.read()

                try:
                    self.collection.upsert(
                        ids=[file_name],
                        documents=[content]
                    )
                except Exception as e:
                    print(e)

        print("KB Loaded Successfully")

    def search(self, query):

        try:

            result = self.collection.query(
                query_texts=[query],
                n_results=3
            )

            docs = result["documents"][0]

            return "\n".join(docs)

        except Exception:

            return ""