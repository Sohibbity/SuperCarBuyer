import json

import requests

from VehicleSearcher.config.constants import VEHICLE_MAPPER_PROMPT_PATH
from VehicleSearcher.utils import VehicleInfo


class VehicleModelMapper:

    def _load_prompt(self, prompt_path) -> str:
        with open(prompt_path, "r") as f:
            prompt = f.read()
            return prompt

    def map_correct_vehicle_models(self, raw_suggested_vehicle_info: list[VehicleInfo]):
        first_model_for_test = raw_suggested_vehicle_info[0]
        # call Autocomplete API
        available_models = self.call_api(first_model_for_test)
        return available_models

    # We need to design this API call better
    def call_api(self, vehicle_info: VehicleInfo) -> str:
        make = vehicle_info.make
        model = vehicle_info.llm_suggested_model
        print("make:" f"{make}")
        print("model:" f"{model}")
        model = vehicle_info.llm_suggested_model
        url = "https://mc-api.marketcheck.com/v2/search/car/auto-complete"
        params = {
            "api_key": "hlFuqeTLlFBA8t2S6WXoKBaNo6OcLOIi",
            "year": "2025",
            "make": make,
            # "model": model,
            "field": "model",
            "input": ""
        }
        response = requests.get(url, params=params)
        # print("test response in the api caller here:" f"{response.json()}")
        return response.json()

    # WIP - we need to refactor
    def call_light_weight_model_to_fix_models(self, first_vehicle: str, actual_available_models: str):
        from openai import OpenAI
        from datetime import datetime

        print("Inside call_light_weight_model_to_fix_models")
        print("first_vehicle:" f"{first_vehicle}")
        print("actual_available_models:" f"{actual_available_models}")

        # DBRX Instruct
        client = OpenAI(
            base_url="https://dbc-4378358a-cc34.cloud.databricks.com/serving-endpoints",
            api_key="dapi09a5bbb3b4d82fc5a4edf3762b3c720f"
        )

        mapper_prompt = self._load_prompt(VEHICLE_MAPPER_PROMPT_PATH)

        model_terms = actual_available_models["terms"]
        formatted_models = ", ".join(model_terms)

        print(f"[{datetime.now()}] 🚀 Starting API call to match model names ...")

        response = client.chat.completions.create(
            model="databricks-dbrx-instruct",

            # model="databricks-meta-llama-3-3-70b-instruct",
            messages=[
                {
                    "role": "user",
                    "content": mapper_prompt,
                },
                {
                    "role": "user",
                    "content": "here is the raw vehicle model:" f" [{first_vehicle}]",
                },
                {
                    "role": "user",
                    "content": "here list of avaialble vehicle models:" f" [{formatted_models}]",
                },
            ],
            max_tokens=500,
            stream=False,
        )

        model_chosen = response.choices[0].message.content


        print(f"[{datetime.now()}] ✅ Response received- here is the chosen model:" f" [{model_chosen}]")
        return model_chosen

    def update_data_class_with_correct_info(self, vehicle_info_array: list[VehicleInfo], updated_model_information: str):
        print("LLM response before parsing:", updated_model_information)
        parsed = json.loads(updated_model_information)
        print("Parsed JSON:", parsed)
        actual_model = parsed["actual_model"]
        testing = vehicle_info_array[0]
        testing.actual_model = actual_model
        return testing
