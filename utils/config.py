import json
from pathlib import Path


class Config:

    def __init__(self, config_path="config.json"):

        self.config_path = Path(config_path)

        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Config file not found: {self.config_path}"
            )

        with open(self.config_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)

    def get(self, *keys):

        value = self.data

        for key in keys:
            value = value[key]

        return value

    def set(self, section, key, value):

        self.data[section][key] = value

        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4)


config = Config()