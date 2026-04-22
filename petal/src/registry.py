OPERATOR_REGISTRY = {}

def register_operator(name):
    def decorator(cls):
        OPERATOR_REGISTRY[name] = cls
        return cls
    return decorator
