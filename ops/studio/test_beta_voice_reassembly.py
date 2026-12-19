import unittest,io,wave
from voice_reassembly import assemble
from voice_packet import packetize
from test_beta_voice_packet import fixture
class ReassemblyTests(unittest.TestCase):
    def test_ranges(self):
        p=packetize(fixture(),"synthetic")
        with wave.open(io.BytesIO(assemble(p,[(20,30),(0,10)])),"rb") as w:
            self.assertEqual(w.getnframes(),20)
        with self.assertRaises(ValueError): assemble(p,[(0,99999)])
