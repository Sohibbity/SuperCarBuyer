from datetime import datetime


def load_prompt(prompt_path) -> str:
    with open(prompt_path, "r") as f:
        prompt = f.read()
        return prompt


import functools
import json
import logging
import time
from typing import Callable

logger = logging.getLogger(__name__)


def llm_retry_on_parse_error(max_retries: int = 3, return_type: str = "string"):
    """
    Decorator that retries LLM calls on JSON parsing failures.

    Args:
        max_retries: Number of retry attempts
        return_type: "string" for single JSON response, "list" for list of JSON strings
    """

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    response = func(*args, **kwargs)

                    # Validate JSON based on return type
                    if return_type == "string":
                        json.loads(response)
                    elif return_type == "list":
                        for item in response:
                            json.loads(item)

                    logger.info(f"Valid JSON on attempt {attempt + 1}")
                    return response

                except json.JSONDecodeError:
                    logger.info(f"Invalid JSON on attempt {attempt + 1}")
                    if attempt < max_retries - 1:
                        logger.info("Retrying due to parse error...")
                        time.sleep(1)
                        continue
                except Exception as e:
                    logger.info(f"LLM API error on attempt {attempt + 1}: {e}")
                    if attempt < max_retries - 1:
                        time.sleep(1)
                        continue

            # All attempts failed
            logger.error("All retries failed")
            return "[]" if return_type == "string" else []

        return wrapper

    return decorator

def log_stage(stage_name: str, start_time: datetime) -> None:
    """Log completion time for a pipeline stage."""
    elapsed = datetime.now() - start_time
    logger.info(f"{stage_name}: {elapsed.total_seconds():.2f}s")
