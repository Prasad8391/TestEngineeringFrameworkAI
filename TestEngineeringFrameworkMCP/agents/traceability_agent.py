from tools.ollama_client import OllamaClient

class TraceabilityAgent:

    @staticmethod
    def generate(
        requirement,
        testcases
    ):

        prompt = f"""
        Create Requirement Traceability
        Matrix.

        Requirement:
        {requirement}

        Test Cases:
        {testcases}
        """

        return OllamaClient.generate(
            prompt
        )