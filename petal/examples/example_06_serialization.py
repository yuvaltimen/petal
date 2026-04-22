from pathlib import Path
from petal.src.core.pipeline import Pipeline

if __name__ == '__main__':
    pipeline = Pipeline.deserialize(
        'from_yaml',
        Path("/Users/yuvaltimen/Coding/petal/petal/data/example_pipeline.yaml")
    )

    pipeline.run()