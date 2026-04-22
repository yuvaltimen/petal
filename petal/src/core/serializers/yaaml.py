from os import PathLike
from pathlib import Path
from typing import Any

import yaml
import io


def write_yaml(data: Any, file_path: PathLike):
    with io.open(file_path, 'w+', encoding='utf8') as outfile:
        yaml.dump(data, outfile, default_flow_style=False, allow_unicode=True)


def read_yaml(file_path: PathLike) -> Any:
    with open(file_path, 'r') as stream:
        try:
            data_loaded = yaml.safe_load(stream)
            return data_loaded
        except yaml.YAMLError as exc:
            print(exc)


if __name__ == '__main__':
    dag_data = {
        'nodes': {
            'reader': {
                'type': 'FileReader',
                'params': {'file_path': '../data/example_input_serialized.txt'}
            },
            'filter': {
                'type': 'RegexFilter',
                'params': {'pattern': '[a|e|i|o|u]'}
            },
            'writer': {
                'type': 'FileWriter',
                'params': {'file_path': '../data/example_output_serialized.txt'}
            }
        },
        'edges': [
            ['reader', 'filter'],
            ['filter', 'writer']
        ]
    }

    fl = Path('/petal/data/example_pipeline.yaml')

    # write_yaml(dag_data, file_path=fl)
    # print(dag_data)
    print(read_yaml(fl))

