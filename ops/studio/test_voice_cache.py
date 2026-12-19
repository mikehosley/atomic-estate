import unittest
from ops.studio.voice_cache import narration_key

class VoiceCacheTests(unittest.TestCase):
    def setUp(self):
        self.inputs = dict(text="This is a sentence.", model_digest="a"*64,
                           pronunciation_revision="1", prosody_revision="1")
    def test_stable(self):
        self.assertEqual(narration_key(**self.inputs), narration_key(**self.inputs))
    def test_invalidation(self):
        for field, value in [("text","New sentence."),("model_digest","b"*64),
                             ("pronunciation_revision","2"),("prosody_revision","2")]:
            self.assertNotEqual(narration_key(**self.inputs),
                                narration_key(**{**self.inputs,field:value}))
    def test_invalid_model(self):
        with self.assertRaises(ValueError):
            narration_key(**{**self.inputs,"model_digest":"unknown"})
