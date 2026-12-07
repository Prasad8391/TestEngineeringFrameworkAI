from tools.ollama_client import OllamaClient
from tools.kb_manager import KBManager

class RequirementAgent:

    @staticmethod
    def analyze(requirement):

        kb = KBManager()

        context = kb.search(
            "requirement analysis"
        )

        prompt = f"""
        You are a senior test architect.

        Knowledge Base:
        {context}

        Requirement:
        {requirement}

        Analyze:
        1. Functional Requirements
        2. Non Functional Requirements
        3. Risks
        4. Ambiguities
        """

        return OllamaClient.generate(
            prompt
        )