import unittest

from v2.tools.repo_query import excluded_reason, parse_tree


class RepositoryQueryTests(unittest.TestCase):
    def test_protected_paths_are_excluded(self):
        self.assertEqual(excluded_reason("v2/data/learner/record.json"), "protected_path_segment")
        self.assertEqual(excluded_reason("v2/data/students/record.json"), "protected_path_segment")
        self.assertEqual(excluded_reason("v2/data/voice/session.json"), "protected_path_segment")
        self.assertEqual(excluded_reason("private/source-library/book.pdf"), "protected_path_segment")

    def test_sensitive_filenames_and_keys_are_excluded(self):
        self.assertEqual(excluded_reason(".env"), "sensitive_filename")
        self.assertEqual(excluded_reason("config/.env.production"), "sensitive_filename")
        self.assertEqual(excluded_reason("certs/private.pem"), "sensitive_key_file")

    def test_ordinary_repository_docs_are_searchable(self):
        self.assertIsNone(excluded_reason("v2/docs/AE2-GITHUB-SOURCE-001.md"))
        self.assertIsNone(excluded_reason("canonical/spine/wa-objectives.json"))

    def test_tree_parser_retains_blob_identity_and_path(self):
        raw = b"100644 blob abc123" + bytes([9]) + b"v2/docs/example.md" + bytes([0])
        self.assertEqual(parse_tree(raw), [("abc123", "v2/docs/example.md", "100644")])

    def test_tree_parser_ignores_non_blob_entries(self):
        raw = b"040000 tree def456" + bytes([9]) + b"v2/docs" + bytes([0])
        self.assertEqual(parse_tree(raw), [])


if __name__ == "__main__":
    unittest.main()
