from abc import ABC, abstractmethod
import logging


class BaseProfiler(ABC):
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    @abstractmethod
    def run(self, df, table_name, **kwargs):
        pass


