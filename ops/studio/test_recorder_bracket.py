import io
import struct
import unittest
import wave
from recorder_bracket import Capture

def fixture():
    out=io.BytesIO()
    with wave.open(out,"wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(48000)
        w.writeframes(struct.pack("<hhhh",0,1000,-1000,0))
    return out.getvalue()

class ExistingRecorderFixture:
    name="fixture"
    version="1"
    def start(self): pass
    def stop(self): return fixture()

class RecorderBracketTests(unittest.TestCase):
    def test_capture(self):
        c=Capture(ExistingRecorderFixture(),"fixture-session")
        c.start()
        audio,evidence=c.stop()
        self.assertEqual(c.state,"captured")
        self.assertEqual(evidence["metrics"]["peak"],1000)
        self.assertEqual(len(evidence["sha256"]),64)
        self.assertFalse(evidence["studio_grade_accepted"])
    def test_state(self):
        c=Capture(ExistingRecorderFixture(),"fixture-session")
        with self.assertRaises(RuntimeError): c.stop()
        c.start()
        with self.assertRaises(RuntimeError): c.start()
    def test_failed_capture(self):
        class Broken(ExistingRecorderFixture):
            def stop(self): raise OSError("capture failure")
        c=Capture(Broken(),"fixture-session")
        c.start()
        with self.assertRaises(OSError): c.stop()
        self.assertEqual(c.state,"failed")
