from src.model.catalogue import Catalogue
from src.view.console_view import ConsoleView
from src.model.file_access import *

def main() -> None:
    cat = Catalogue(entry_saver=EntryPrinter(), entry_loader=None)
    ConsoleView(cat).enter()

main()