import ollama


class OllamaClient:

    MODEL = "llama3.2"

    @staticmethod
    def generate(prompt):

        response = ollama.chat(
            model=OllamaClient.MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]