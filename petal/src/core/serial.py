from os import PathLike
from os.path import splitext
from typing import Any

from petal.src.core.serializers.yaaml import read_yaml


def deserialize(file_path: PathLike) -> Any:
    _, file_extension = splitext(file_path)

    try:
        if file_extension == '.yaml' or file_extension == '.yml':
            return read_yaml(file_path)
        else:
            return None
    except Exception as e:
        raise e


def main():
    pass

if __name__ == '__main__':
    main()