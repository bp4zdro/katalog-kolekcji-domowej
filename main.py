from src.model.catalogue import Catalogue
from src.view.console_view import ConsoleView
from src.model.file_access import JSONEntryLoader, JSONEntrySaver, EntryPrinter
from src.model import file_access

def main() -> None:
    printer = EntryPrinter()
    saver = JSONEntrySaver(file_access.JSONFILEPATH)
    loader = JSONEntryLoader(file_access.JSONFILEPATH)

    cat = Catalogue(entry_saver=saver, entry_loader=loader)
    ConsoleView(cat).enter()

main()