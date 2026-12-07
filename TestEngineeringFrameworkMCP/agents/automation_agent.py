from tools.ollama_client import OllamaClient
from tools.kb_manager import KBManager

class AutomationAgent:

    @staticmethod
    def create_script(requirement):

        kb = KBManager()

        context = kb.search(
            "automation patterns"
        )

        prompt = f"""
        Use automation best practices.

        {context}

        Generate pytest script.

        Requirement:
        {requirement}
        """

        return OllamaClient.generate(
            prompt
        )