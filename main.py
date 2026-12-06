from src.model.catalogue import Catalogue
from src.view.console_view import ConsoleView
from src.model.file_access import *

def main() -> None:
    saver = JSONEntrySaver()
    loader = JSONEntryLoader()
    printer = EntryPrinter()

    cat = Catalogue(entry_saver=saver, entry_loader=loader)
    ConsoleView(cat).enter()

main()