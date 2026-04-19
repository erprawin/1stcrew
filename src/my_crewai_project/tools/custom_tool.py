from crewai_tools import BaseTool

class MyCustomTool(BaseTool):
    name: str = "My Custom Tool"
    description: str = "A custom tool for demonstration"

    def _run(self, argument: str) -> str:
        return f"Processed: {argument}"