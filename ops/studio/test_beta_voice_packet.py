import io
import wave
import unittest
from voice_packet import packetize, reconstruct, LAYERS

def fixture():
    buf=io.BytesIO()
    with wave.open(buf,"wb") as w:
        w.setparams((1,2,48000,0,"NONE","not compressed"))
        w.writeframes(bytes(range(256))*31)
    return buf.getvalue()

class VoicePacketTests(unittest.TestCase):
    def test_roundtrip(self):
        source=fixture()
        packet=packetize(source,"synthetic-test")
        self.assertEqual(source,reconstruct(packet))
        self.assertEqual(set(packet["layers"]),set(LAYERS))
    def test_missing(self):
        p=packetize(fixture(),"synthetic-test")
        p["chunks"].pop()
        with self.assertRaises(ValueError): reconstruct(p)
    def test_reordered(self):
        p=packetize(fixture(),"synthetic-test")
        p["chunks"].reverse()
        with self.assertRaises(ValueError): reconstruct(p)
    def test_corruption(self):
        p=packetize(fixture(),"synthetic-test")
        p["chunks"][0]["sha256"]="0"*64
        with self.assertRaises(ValueError): reconstruct(p)
