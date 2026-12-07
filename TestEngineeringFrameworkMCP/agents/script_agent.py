from tools.ollama_client import OllamaClient

class ScriptAgent:

    def generate_script(requirement):

        prompt=f"""
        Generate python pytest script.

        Requirement:
        {requirement}
        """

        return OllamaClient.generate(prompt)