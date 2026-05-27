import yaml

def load_config(path = "configs/pipeline_config.yaml"):
    with open(path, 'r') as file:
        config = yaml.safe_load(file)
    return config