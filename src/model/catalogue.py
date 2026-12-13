from src.model.entry import Entry, EntryInfo
from src.model.file_access import EntrySaver, EntryLoader
from copy import copy

"""desc
    
Args:
    arg (type): desc

Returns:
    (type): desc

Raises:
    Error: desc
"""

class Catalogue:
    def __init__(self,
            entry_saver: EntrySaver,
            entry_loader: EntryLoader,
            *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

        self._entries = list()
        self.entry_saver = entry_saver
        self.entry_loader = entry_loader
    
    def __str__(self):
        s = ""
        for i in range(len(self._entries)):
            s += str(self._entries[i])
            if not i == len(self._entries)-1:
                s += '\n'
        return s

    def entries_size(self) -> int:
        """Zwraca ilość wpisów w katalogu

            Returns:
                int: Ilość wpisów w katalogu
        """
        return len(self._entries)

    def add_entry(self, entry: Entry) -> None:
        """Dodaje wpis do katalogu

        Args:
            entry (Entry): Wpis do dodania
        """

        if not entry in self._entries:
            self._entries.append(copy(entry))

    def remove_entry(self, entry: Entry) -> None:
        """Usuwa pierwszy pasujący wpis z katalogu

        Args:
            entry (Entry): Wpis do dodania

        Raises:
            ValueError: Katalog nie posiada wpisu
        """
        
        self._entries.remove(entry)

    def clear_entries(self) -> None:
        """Usuwa wszystkie wpisy z katalogu
        """

        self._entries.clear()

    def find_entry_by_title(self, title: str) -> Entry:
        """Zwraca pierwszy pasujący wpis z katalogu, lub (None) jeżeli nie występuje

        Args:
            title (str): Tytuł szukanego wpisu

        Returns:
            (Entry): Pierwszy wpis z pasującym tytułem
        """

        for e in self._entries:
            if e.info.title == title:
                return e
        return None

    def load_entries(self) -> None:
        """Ładuje wpisy korzystając z posiadanego obiektu ładującego

        Raises:
            AttributeError: katalog nie posiada obiektu ładującego wpisy
        """
        
        if self.entry_loader is None:
            raise AttributeError("Catalogue object doesn't have an EntryLoader")

        self._entries = self.entry_loader.load()

    def save_entries(self) -> None:
        """Zpaisuje wpisy korzystając z posiadanego obiektu zapisującego

        Raises:
            AttributeError: katalog nie posiada obiektu zapisującego wpisy
        """
        
        if self.entry_saver is None:
            raise AttributeError("Catalogue object doesn't have an EntrySaver")
    
        self.entry_saver.save(self._entries)
    
