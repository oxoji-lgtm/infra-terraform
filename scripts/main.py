import os
import json
import logging
from infra import config

class Config:
    def __init__(self):
        self.config = {}

    def load_config(self, filename):
        with open(filename, 'r') as f:
            self.config = json.load(f)

    def save_config(self):
        with open('config.json', 'w') as f:
            json.dump(self.config, f)

class ConfigManager:
    def __init__(self, config_file):
        self.config = Config()
        self.config.load_config(config_file)

    def get_config(self, section, key):
        return self.config.config.get(section, {}).get(key)

    def set_config(self, section, key, value):
        self.config.config[section].setdefault(key, value)

    def save_config(self):
        self.config.save_config()

def main():
    config_manager = ConfigManager('config.json')
    config_manager.set_config('main', 'database', 'mysql')
    config_manager.set_config('main', 'username', 'root')
    config_manager.set_config('main', 'password', 'password')
    config_manager.save_config()

if __name__ == '__main__':
    main()