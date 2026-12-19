import unittest
from voice_inventory import inventory
class InventoryTests(unittest.TestCase):
    def test_dedupe(self):
        self.assertEqual(len(inventory([{"source_ref":"fixture"},{"source_ref":"fixture"}])),1)
        self.assertEqual(inventory([{"source_ref":"fixture"}])[0]["verification"],"pending")
