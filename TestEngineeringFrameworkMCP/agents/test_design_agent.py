from tools.ollama_client import OllamaClient

class TestDesignAgent:

    def generate_design(requirement):

        prompt=f"""
        Generate software test scenarios.

        Requirement:
        {requirement}

        Format:

        Test Scenario ID
        Description
        Priority
        """

        return OllamaClient.generate(prompt)