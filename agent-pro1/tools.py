import os

from crewai_tools import EXASearchTool, FileReadTool


from dotenv import load_dotenv
load_dotenv()

exa_search_tool = EXASearchTool(
    api_key=os.getenv("EXA_API_KEY"),
    max_results=10,
)

file_reader_tool = FileReadTool(
    file_path="agent-pro1/kubernetes_deployment_error.log",
)

tools = [exa_search_tool, file_reader_tool]