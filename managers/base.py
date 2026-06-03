from abc import ABC, abstractmethod

class BaseManager(ABC):
    def __init__(self):
        self.name = "Unknown"
        self.id = "unknown"
        self.description = "描述缺失。"
        self.default_mirrors = {}

    @abstractmethod
    def get_test_url(self, base_url: str) -> str:
        pass

    @abstractmethod
    def get_config_cmd(self, url: str, name: str) -> str:
        pass
