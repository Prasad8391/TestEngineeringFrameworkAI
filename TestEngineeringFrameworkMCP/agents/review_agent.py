from tools.ollama_client import OllamaClient
from tools.kb_manager import KBManager

class ReviewAgent:

    @staticmethod
    def review(testcases):

        kb = KBManager()

        context = kb.search(
            "common defects"
        )

        prompt = f"""
        Review the test cases.

        Historical Defects:
        {context}

        Test Cases:
        {testcases}

        Check:
        Coverage
        Missing Tests
        Boundary Conditions
        Security Tests
        Negative Tests
        """

        return OllamaClient.generate(
            prompt
        )