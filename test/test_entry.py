import unittest

from src.model.entry import *

class TestEntryInfo(unittest.TestCase):
    def test_init(self):
        info = EntryInfo("type", "title", "desc", "auth", "year")
        self.assertEqual(info.type, "type", "unequal type")
        self.assertEqual(info.title, "title", "unequal title")
        self.assertEqual(info.description, "desc", "unequal description")
        self.assertEqual(info.authors, "auth", "unequal authors")
        self.assertEqual(info.year_published, "year", "unequal year_published")

    def test_to_dict(self):
        info = EntryInfo("type", "title", "desc", "auth", "year")
        expected = {
            'constructor': 'EntryInfo',
            'type': 'type',
            'title': 'title',
            'description': 'desc',
            'authors': 'auth',
            'year_published': 'year'
        }
        self.assertEqual(info.to_dict(), expected)

    def test_from_dict(self):
            infodict = {
                'constructor': 'EntryInfo',
                'type': 'type',
                'title': 'title',
                'description': 'desc',
                'authors': 'auth',
                'year_published': 'year'
            }
            info = EntryInfo.from_dict(infodict)
            self.assertEqual(info.to_dict(), infodict)

class TestEntry(unittest.TestCase):
    def test_init(self):
        info = EntryInfo("type", "title", "desc", "auth", "year")
        p_ent = PhysicalEntry(info)
        d_ent = DigitalEntry(info)

        self.assertIsNotNone(info, "EntryInfo init failed")

        self.assertIsNotNone(p_ent, "PhysicalEntry init failed")
        # self.assertEqual(p_ent.info, info)
        
        self.assertIsNotNone(info, "DigitalEntry init failed")
        # self.assertEqual(d_ent.info, info)


    def test_to_string(self):
        info = EntryInfo("type", "title", "desc", "auth", "year")
        ent = PhysicalEntry(info, lent_to=False)

        self.assertEqual(str(ent), "(year type) auth - title", "Improper string conversion")