from copy import copy, deepcopy
from abc import ABC, abstractmethod
from typing import Dict, Any

## TODO enum typów Entry

class EntryInfo():
    def __init__(self,
                 type: str, ## EntryType
                 title: str,
                 description: str,
                 authors: str,
                 year_published: str,
                 *args, **kwargs) -> None:
        super().__init__(*args, **kwargs) #
        self.type = type
        self.title = title
        self.description = description
        self.authors = authors
        self.year_published = year_published

    @classmethod
    def from_dict(cls, info: Dict) -> EntryInfo:
        return EntryInfo(
            type=info["type"],
            title=info["title"],
            description=info["description"],
            authors=info["authors"],
            year_published=info["year_published"]
        )

    def to_dict(self) -> Dict:
        return {
            "constructor": "EntryInfo",
            "type": str(self.type),
            "title": str(self.title),
            "description": str(self.description),
            "authors": str(self.authors),
            "year_published": str(self.year_published),
        }

class Entry(ABC):
    def __init__(self, info: EntryInfo, lent_to: str = None, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.info = copy(info)
        self.lent_to = lent_to

    def __str__(self):
        i = self.info
        s = ''

        if self.is_lent():
            s += '[LENT] '
        s += '('+i.year_published+' '+i.type+') '+i.authors+' - '+i.title 
        return s
    
    def is_lent(self) -> bool:
        return bool(self.lent_to)
    
    @classmethod
    def from_dict(cls, info: Dict) -> Entry:
        match info["entry_info"]["constructor"]:
            case "EntryInfo":
                entryinfo = EntryInfo.from_dict(info["entry_info"])

        match info["constructor"]:
            case "Physical":
                return PhysicalEntry(entryinfo, info["lent_to"])
            case "Digital":
                return DigitalEntry(entryinfo, info["lent_to"])


    def to_dict(self) -> Dict:
        entryinfo = self.info.to_dict()

        return {
            "lent_to": self.lent_to,
            "entry_info": entryinfo,
        }

class PhysicalEntry(Entry):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def __str__(self):
        return super().__str__()

    def entry_type_str():
        return "Physical"

    def to_dict(self):
        d = super().to_dict()
        d["constructor"] = "Physical"
        return d


class DigitalEntry(Entry):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def __str__(self):
        return super().__str__()

    def entry_type_str():
        return "Digital"

    def to_dict(self):
        d = super().to_dict()
        d["constructor"] = "Digital"
        return d

