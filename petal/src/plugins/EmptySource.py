from petal.src.logger import logger
from petal.src.core.operators.Source import Source

from petal.src.registry import register_operator


@register_operator("EmptySource")
class EmptySource(Source):

    def __init__(self, operator_id: str):
        super().__init__(operator_id)

    def process(self) -> None:
        logger.info("EmptySource: no-op")
