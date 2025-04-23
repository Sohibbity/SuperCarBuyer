# This class will be responsible for calling the LLM initially
# and recommending 10 (for now) cars.
# Output of the response should be compatible with the Market Check API
from openai import OpenAI
from datetime import datetime

from VehicleSearcher.config.constants import VEHICLE_BASE_PROMPT_PATH, USER_TEMP_PROMPT_PATH

# VehicleSuggester is responsible for querying an LLM with structured prompts
# to return a list of 10 tailored vehicle recommendations.

# The returned output is designed to be compatible with downstream systems,
# including MarketCheck API integrations.

# Internally, it uses the OpenAI-compatible client (supports Databricks, HuggingFace, etc.),
# making it modular and reusable across multiple inference providers.
# To make it reusable with ANY model from ANY inference provider could abstract out client creation
# Depending on the inference provider used. But for now this is good
class VehicleSuggester:
    def __init__(self, endpoint_api_key, llm_endpoint, model_name):
        self.endpoint_api_key = endpoint_api_key
        self.llm_endpoint = llm_endpoint
        self.model_name = model_name
        self.client = OpenAI(base_url=self.llm_endpoint, api_key=self.endpoint_api_key)

    def _load_prompt(self, prompt_path) -> str:
        with open(prompt_path, "r") as f:
            prompt = f.read()
            return prompt

    # Assume response is always valid. Let runtime errors surface to enable retry logic.
    # As this class will ultimately be called from a higher level handler
    def call_llm_for_vehicle_recommendations(self) -> str:
        print("Starting API Call" f"[{datetime.now()}]")
        #TODO() rename these prompts to be more descriptive of what they actually are
        base_prompt = self._load_prompt(VEHICLE_BASE_PROMPT_PATH)
        user_prompt = self._load_prompt(USER_TEMP_PROMPT_PATH)
        response = self.client.chat.completions.create(
            model= self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": base_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                }
            ],
            max_tokens=700,
            stream=False
        )
        print("Ending API Call" f"[{datetime.now()}]")
        return response.choices[0].message.content
