from typing import List
from abc import ABC, abstractmethod
from src.model.entry import Entry
import json

class EntryLoader(ABC):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    @abstractmethod
    def load(self) -> List[Entry]: pass

class EntrySaver(ABC):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    @abstractmethod
    def save(self, entries: List[Entry]) -> None: pass

'''
JSON Printer
'''
class EntryPrinter(EntrySaver):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        
    def save(self, entries: List[Entry]) -> None:
        print([f"mocksave:{e}" for e in entries])

    
    



