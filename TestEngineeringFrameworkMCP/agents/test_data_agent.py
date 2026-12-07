from tools.ollama_client import OllamaClient

class TestDataAgent:

    def create_data(requirement):

        prompt=f"""
        Generate positive and negative
        test data.

        {requirement}
        """

        return OllamaClient.generate(prompt)