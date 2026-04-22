from petal.src.core.operators import Mapper
from petal.src.registry import register_operator


@register_operator("IdentityTransformer")
class IdentityTransformer(Mapper):

    def __init__(self, operator_id: str):
        super().__init__(operator_id)
        self.mapping_func = lambda x: x
