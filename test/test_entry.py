import unittest

from src.model.entry import *

class TestEntry(unittest.TestCase):
    def test_init(self):
        info = EntryInfo("type", "title", "desc", "auth", "year")
        self.assertIsNotNone(info, "EntryInfo init failed")

        p_ent = PhysicalEntry(info)
        self.assertIsNotNone(p_ent, "PhysicalEntry init failed")
        # self.assertEqual(p_ent.info, info)

        d_ent = DigitalEntry(info)
        self.assertIsNotNone(info, "DigitalEntry init failed")
        # self.assertEqual(d_ent.info, info)


    def test_to_string(self):
        info = EntryInfo("type", "title", "desc", "auth", "year")
        ent = PhysicalEntry(info, lent_to=False)

        self.assertEqual(str(ent), "(year type) auth - title", "Improper string conversion")