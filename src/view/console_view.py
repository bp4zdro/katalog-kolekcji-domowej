from src.model.catalogue import Catalogue
from src.model.entry import *

class ConsoleView:
    def __init__(self, catalogue: Catalogue, *args, **kwargs) -> None:
        self.catalogue = catalogue

    def enter(self) -> None:
        """Otwiera dostęp do katalogu
        """
        
        while True:
            inpt = input('> ')
            try:
                if self.process_input(inpt):
                    break
            except Exception as e:
                print("Unexpected exception:", e)

    def process_input(self, input: str) -> bool:
        """Przetwarza ciąg argumentów wejściowych i komunikuje się z katalogiem
        drukując wyniki do konsoli
            
        Args:
            input (str): Ciąg argumentów wejściowych
        
        Returns:
            (bool): Czy wpisana została komenda zamknięcia widoku
        """

        tokens = input.split(' ')

        match tokens[0]:
            case "EXIT":
                return True

            case "LIST":
                if self.catalogue.entries_size() != 0:
                    print(self.catalogue)
                else:
                    print("Catalogue empty")
            
            case "ADD":
                info = EntryInfo("type", "title", "desc", "authors", "year")
                entry = PhysicalEntry(info)
                self.catalogue.add_entry(entry)
            
            case "DEL":
                if len(tokens) < 2:
                    raise ValueError("Not enough input arguments")
                
                entry = self.catalogue.find_entry_by_title(tokens[1])
                try:
                    self.catalogue.remove_entry(entry)
                except ValueError:
                    print("Entry not found")
                else:
                    print(f"Entry \"{tokens[1]}\" removed")

            case "SAVE":
                try:
                    amount = self.catalogue.entries_size()
                    self.catalogue.save_entries()
                    print(f"Saved {amount} entries")
                except AttributeError:
                    print("Catalogue has no saving capability")
                except FileNotFoundError as fnfe:
                    print(e)

            case "LOAD":
                try:
                    self.catalogue.load_entries()
                    amount = self.catalogue.entries_size()
                    print(f"Loaded {amount} entries")
                except AttributeError:
                    print("Catalogue has no loading capability")
                except FileNotFoundError as fnfe:
                    print(e)

            case "CLEAR":
                amount = self.catalogue.entries_size()
                self.catalogue.clear_entries()
                print("Cleared", amount, "entries")

            case _:
                print("Unknown input command")
        
        return False