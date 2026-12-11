import unittest

from src.model.catalogue import Catalogue
from src.model.entry import *
from src.model import file_access


def sample_entry_info() -> EntryInfo:
    return EntryInfo(
        type="type",
        title="title",
        description="desc",
        authors="auth",
        year_published="year",
    )

class TestCatalogue(unittest.TestCase):

    def test_init(self):
        cat = Catalogue(entry_saver=None, entry_loader=None)
        self.assertIsNotNone(cat)
        self.assertEqual(cat._entries, list(), "Catalogue entries not empty list on init")

    def test_size(self):
        cat = Catalogue(entry_saver=None, entry_loader=None)
        entry = PhysicalEntry(sample_entry_info())

        self.assertEqual(cat.entries_size(), 0, "Catalogue entries_size() not 0 on init")

        cat.add_entry(entry)
        self.assertEqual(cat.entries_size(), 1, "Catalogue entries_size() not 1 after add_entry()")

    def test_add_entry(self):
        cat = Catalogue(entry_saver=None, entry_loader=None)
        ent = PhysicalEntry(sample_entry_info())

        cat.add_entry(ent)

        self.assertEqual(len(cat._entries), 1, "Entries list has wrong size")
        self.assertEqual(vars(ent), vars(cat._entries[0]), "Entry in catalogue differs from entry being added")

    def test_remove_entry(self):
            cat = Catalogue(entry_saver=None, entry_loader=None)
            ent = PhysicalEntry(sample_entry_info())

            cat.add_entry(ent)
            cat.remove_entry(cat._entries[0])

            self.assertEqual(len(cat._entries), 0, "Entries list not empty")

    def test_clear_entries(self):
            cat = Catalogue(entry_saver=None, entry_loader=None)
            ent = PhysicalEntry(sample_entry_info())
            
            cat.add_entry(ent)
            cat.add_entry(ent)
            cat.clear_entries()

            self.assertEqual(len(cat._entries), 0, "Entries list not empty")

    def test_find_by_title(self):
        cat = Catalogue(entry_saver=None, entry_loader=None)
        ent = PhysicalEntry(sample_entry_info())

        cat.add_entry(ent)

        self.assertIsNotNone(cat.find_entry_by_title("title"), "Couldn't find entry by its title")


class TestCatalogueSaving(unittest.TestCase):     

    def test_load_none_loader(self):
        cat = Catalogue(entry_saver=None, entry_loader=None)

        with self.assertRaises(AttributeError):
            cat.load_entries()

    def test_save_none_saver(self):
        cat = Catalogue(entry_saver=None, entry_loader=None)

        with self.assertRaises(AttributeError):
            cat.save_entries()

    def test_load_json_file_access(self):
        saver = file_access.JSONEntrySaver(file_access.TEST_JSONFILEPATH)
        loader = file_access.JSONEntryLoader(file_access.TEST_JSONFILEPATH)
        cat = Catalogue(entry_saver=saver, entry_loader=loader)
        ent = PhysicalEntry(sample_entry_info())

        cat.add_entry(ent)
        try:
            cat.save_entries()
        except AttributeError:
            self.fail("save_entries excepted")
        cat.clear_entries()
        try:
            cat.load_entries()
        except AttributeError:
            self.fail("load_entries excepted")

        self.assertEqual(len(cat._entries), 1, "\nEntries list has wrong size after save/load")
        self.assertEqual(vars(ent.info), vars(cat._entries[0].info), "\nEntry in catalogue differs from entry being added after save/load")



