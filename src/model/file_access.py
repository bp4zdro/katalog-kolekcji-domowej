from typing import List
from abc import ABC, abstractmethod
from src.model.entry import Entry
import json

JSONFILEPATH = r"database\entries.json"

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
JSON file access
'''
class JSONEntryLoader(EntryLoader):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def load(self) -> List[Entry]:
        with open(JSONFILEPATH, 'r') as f:
            if f is None:
                raise FileNotFoundError("Cannot open file " + JSONFILEPATH)
            data = json.load(f)

            entries = list()
            for entrydata in data:
                entries.append(Entry.from_dict(entrydata))
            
            return entries
    

class JSONEntrySaver(EntrySaver):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def save(self, entries: List[Entry]) -> None:
        with open(JSONFILEPATH, 'w') as f:
            if f is None:
                raise FileNotFoundError("Cannot open file " + JSONFILEPATH)
            entrydatas = [e.to_dict() for e in entries]

            json.dump(entrydatas, f)


'''
JSON Printer
'''
class EntryPrinter(EntrySaver):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        
    def save(self, entries: List[Entry]) -> None:
        print(json.dumps([e.to_dict() for e in entries]))

    
    



