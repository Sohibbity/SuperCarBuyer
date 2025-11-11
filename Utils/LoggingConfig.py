"""
Default of INFO
In case of tracing dropped results/LLM parsing errors change log level to DEBUG
"""

import logging


def configure_logging(level: int = logging.INFO) -> None:
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
