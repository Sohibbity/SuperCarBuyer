
def load_prompt(prompt_path) -> str:
    with open(prompt_path, "r") as f:
        prompt = f.read()
        return prompt
