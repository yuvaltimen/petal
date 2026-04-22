from types import GeneratorType

from os import PathLike
from petal.src.logger import logger
from petal.src.core.context import PipelineContext
from petal.src.core.utils import is_dag, topological_sort

from petal.src.core.serial import deserialize
from petal.src.registry import OPERATOR_REGISTRY


class Pipeline(PipelineContext):

    @staticmethod
    def deserialize(pipeline_name: str, file_path: PathLike):
        print(OPERATOR_REGISTRY)
        ctx = deserialize(file_path)
        pl = Pipeline(pipeline_name)

        for op_id in ctx['nodes'].keys():
            node = ctx['nodes'][op_id]
            print(f"{op_id} --> {node}")
            op_type = node['type']
            op_cls = OPERATOR_REGISTRY.get(op_type)
            if not op_cls:
                raise ValueError(f"Unknown operator type: {op_type}")
            op_instance = op_cls(**node.get('params', {}))
            pl.add_node({op_id: op_instance})

        print(ctx)
        for node in ctx['nodes']:
            print(node)
            pl.add_node(node)
        for edge in ctx['edges']:
            pl.add_edge(*edge)
        return pl

    def __init__(self, pipeline_name: str):
        super().__init__()
        self.name = pipeline_name

    def validate(self):
        if not is_dag(self.edges):
            raise ValueError("Pipeline contains a cycle")

    def run(self):
        self.validate()

        execution_order = topological_sort(self.edges)
        context = {}

        logger.info(f"Executing Pipeline: '{self.name}'")
        logger.info(f"{execution_order=}")
        logger.info(f"{self.edges=}")

        for op_id in execution_order:
            node = self.nodes[op_id]
            inputs = [context[parent.operator_id] for parent in getattr(node, 'upstream', [])]
            logger.info(f"\tExecuting operator: {op_id} with {inputs=}")
            result = node.process(*inputs)
            # If it's a generator, materialize it for memoization
            if isinstance(result, GeneratorType):
                result = list(result)
            context[op_id] = result
