from src.model.catalogue import Catalogue
from src.view.console_view import ConsoleView
from src.model.file_access import JSONEntryLoader, JSONEntrySaver, EntryPrinter
from src.model import file_access

def main() -> None:
    ## Do zmiany
    pth = input(r"Specify save filepath or name (empty for database\entries.json): ")
    if not pth:
        pth = file_access.JSONFILEPATH

    printer = EntryPrinter()
    saver = JSONEntrySaver(pth)
    loader = JSONEntryLoader(pth)

    cat = Catalogue(entry_saver=saver, entry_loader=loader)
    ConsoleView(cat).enter()

main()