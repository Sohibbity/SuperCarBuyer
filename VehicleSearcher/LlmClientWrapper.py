from openai import OpenAI

# Wrapper to abstract the underlying OpenAI Client
# which calls the model (per the endpoint specified)
# This was done to separate out the client as a reusable component as multiple classes
# Use it as a dependency
class LlmClientWrapper:
    def __init__(self, endpoint_api_key: str, llm_endpoint: str, model_name: str):
        self.endpoint_api_key = endpoint_api_key
        self.llm_endpoint = llm_endpoint
        self.model_name = model_name
        self.client = OpenAI(base_url=self.llm_endpoint, api_key=self.endpoint_api_key)


