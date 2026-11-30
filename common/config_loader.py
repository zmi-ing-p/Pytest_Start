import yaml
import os


def load_env_config():
    with open("config/env.yaml", "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return config

def get_base_url(env_name=None):
    config = load_env_config()

    if env_name is None:
        env_name = config["default_env"]

    return config["environments"][env_name]["base_url"]


def get_token():
    API_TOKEN = os.environ.get("API_TOKEN")
    if not API_TOKEN:
        raise ValueError("API_TOKEN environment variable is not set.")

    return API_TOKEN
    