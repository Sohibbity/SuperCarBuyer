# This class will be responsible for calling the LLM initially
# and recommending 10 (for now) cars.
# Output of the response should be compatible with the Market Check API
from openai import OpenAI
from datetime import datetime

from VehicleSearcher import LlmClientWrapper
from VehicleSearcher.config.constants import VEHICLE_BASE_PROMPT_PATH, USER_TEMP_PROMPT_PATH
from VehicleSearcher.utils import VehicleInfo
from VehicleSearcher.utils.Helpers import load_prompt


# VehicleSuggester is responsible for querying an LLM with structured prompts
# to return a list of 10 tailored vehicle recommendations.

# The returned output is designed to be compatible with downstream systems,
# including MarketCheck API integrations.

# Internally, it uses the OpenAI-compatible client (supports Databricks, HuggingFace, etc.),
# making it modular and reusable across multiple inference providers.
# To make it reusable with ANY model from ANY inference provider could abstract out client creation
# Depending on the inference provider used. But for now this is good
# TODO() Update Documentation
class VehicleSuggester:

    def __init__(self, llm_client_wrapper: LlmClientWrapper):
        self.llm_client_wrapper = llm_client_wrapper

    # Assume response is always valid. Let runtime errors surface to enable retry logic.
    # As this class will ultimately be called from a higher level handler
    def call_llm_for_vehicle_recommendations(self) -> str:

        print("Starting API Call" f"[{datetime.now()}]")
        #TODO() rename these prompts to be more descriptive of what they actually are
        #TODO() can wrap the chat.completions.craeate API in our own readable function with enums
        base_prompt = load_prompt(VEHICLE_BASE_PROMPT_PATH)
        user_prompt = load_prompt(USER_TEMP_PROMPT_PATH)
        response = self.llm_client_wrapper.client.chat.completions.create(
            model= self.llm_client_wrapper.model_name,
            messages=[
                {
                    # change to system?
                    "role": "system",
                    "content": base_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                }
            ],
            max_tokens=700,
            response_format = VehicleInfo.VehicleInfo.response_schema(),
            stream=False
        )
        print("Ending API Call" f"[{datetime.now()}]")
        return response.choices[0].message.content
