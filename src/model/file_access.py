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
        """Wczytuje wpisy z pliku JSON pod ścieżką w stałej JSONFILEPATH
            
        Returns:
            (List[Entry]): lista zainicjalizowanych wpisów wczytana z pliku

        Raises:
            FileNotFoundError: nie znaleziono pliku pod ścieżką JSONFILEPATH
        """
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
        """Zapisuje wpisy do pliku JSON pod ścieżką w stałej JSONFILEPATH
            
        Args:
            entries (List[Entry]): lista zainicjalizowanych wpisów do zapisu do pliku JSON

        Raises:
            FileNotFoundError: nie znaleziono pliku pod ścieżką JSONFILEPATH
        """
        with open(JSONFILEPATH, 'w') as f:
            if f is None:
                raise FileNotFoundError("Cannot open file " + JSONFILEPATH)
            entrydatas = [e.to_dict() for e in entries]

            json.dump(entrydatas, f, indent=4)


'''
JSON Printer
'''
class EntryPrinter(EntrySaver):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        
    def save(self, entries: List[Entry]) -> None:
        """Wypisuje wpisy w formacie JSON do konsoli
            
        Args:
            entries (List[Entry]): lista zainicjalizowanych wpisów do wypisania w formacie JSON
        """
        print(json.dumps([e.to_dict() for e in entries]))

    
    



