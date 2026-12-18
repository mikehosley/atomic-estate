import hashlib, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from acquisition.tools.acquire_heath_commons import api_metadata, download

class Response:
 def __init__(self,data): self.data=data
 def __enter__(self): return self
 def __exit__(self,*args): return False
 def read(self,n=-1):
  if n<0: n=len(self.data)
  part,self.data=self.data[:n],self.data[n:]
  return part

class CommonsAcquisitionTests(unittest.TestCase):
 def test_metadata_requires_open_license_label(self):
  data={"query":{"pages":[{"pageid":1,"title":"File:test.pdf","imageinfo":[{"url":"https://x.invalid/test.pdf","size":8,"mime":"application/pdf","sha1":"", "extmetadata":{"LicenseShortName":{"value":"Public domain mark"},"UsageTerms":{"value":"Public domain"},"LicenseUrl":{"value":"https://creativecommons.org/publicdomain/mark/1.0/"}}}]}]}}
  with patch("urllib.request.urlopen",return_value=Response(__import__("json").dumps(data).encode())):
   self.assertEqual(api_metadata("File:test.pdf")["license_short_name"],"Public domain mark")
 def test_download_checks_pdf_and_sha1(self):
  payload=b"%PDF-1.4\nbody"
  meta={"title":"File:test.pdf","file_url":"https://x.invalid/test.pdf","size":len(payload),"commons_sha1":hashlib.sha1(payload).hexdigest()}
  with tempfile.TemporaryDirectory() as d, patch("urllib.request.urlopen",return_value=Response(payload)):
   result=download(meta,Path(d)/"test.pdf")
   self.assertEqual(result["sha256"],hashlib.sha256(payload).hexdigest())
 def test_rejects_non_pdf(self):
  meta={"title":"File:test.pdf","file_url":"https://x.invalid/test.pdf","size":8}
  with tempfile.TemporaryDirectory() as d, patch("urllib.request.urlopen",return_value=Response(b"<html>")):
   with self.assertRaises(RuntimeError): download(meta,Path(d)/"test.pdf")

if __name__=="__main__": unittest.main()
