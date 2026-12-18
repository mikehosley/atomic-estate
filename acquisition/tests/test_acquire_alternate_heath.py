import tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from acquisition.tools.acquire_alternate_heath import fetch

class FakeResponse:
    headers={"Content-Type":"application/pdf"}
    def __init__(self): self.parts=[b"%PDF-1.4\n",b"test body",b""]
    def read(self,n): return self.parts.pop(0)
    def __enter__(self): return self
    def __exit__(self,*args): return False

class AlternateHeathTests(unittest.TestCase):
    def test_download_validates_pdf_and_hashes(self):
        item={"alternate_id":"HEATH-1908-VOL-I-WILBOUR","file_url":"https://example.invalid/book.pdf"}
        with tempfile.TemporaryDirectory() as tmp:
            with patch("urllib.request.urlopen",return_value=FakeResponse()):
                result=fetch(item,Path(tmp))
            self.assertEqual(result["status"],"downloaded_verified_pdf")
            self.assertEqual(result["bytes"],17)
            self.assertEqual(len(result["sha256"]),64)
    def test_rejects_non_pdf(self):
        item={"alternate_id":"bad","file_url":"https://example.invalid/book.pdf"}
        with tempfile.TemporaryDirectory() as tmp:
            with patch("urllib.request.urlopen",return_value=FakeResponse()) as mocked:
                response=FakeResponse(); response.parts=[b"<html>",b"blocked",b""]
                mocked.return_value=response
                with self.assertRaises(ValueError): fetch(item,Path(tmp))

if __name__=="__main__": unittest.main()
