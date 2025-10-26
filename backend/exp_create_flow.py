import asyncio
import json
from app.langflow_api import LangflowAPIClient


langflow_client = LangflowAPIClient()
flow_json = json.load(open("comparison/assistant.json"))

if __name__ == "__main__":
    asyncio.run(langflow_client.create_flow(flow_json=flow_json))
