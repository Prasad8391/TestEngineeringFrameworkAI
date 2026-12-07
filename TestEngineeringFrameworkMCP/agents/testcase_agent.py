from tools.ollama_client import OllamaClient
from tools.kb_manager import KBManager

class TestCaseAgent:

    @staticmethod
    def generate(requirement):

        kb = KBManager()

        context = kb.search(
            requirement
        )

        prompt = f"""
        Use the following
        historical test assets.

        {context}

        Generate detailed
        software test cases.

        Requirement:
        {requirement}

        Format

        Test Case ID:
        Test Scenario:
        Preconditions:
        Test Steps:
        Expected Result:
        Priority:
        Requirement Mapping:
        """

        return OllamaClient.generate(
            prompt
        )