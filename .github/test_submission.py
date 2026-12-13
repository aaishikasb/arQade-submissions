"""Run with python3 .github/test_submission.py from the repository root."""

import io
import unittest
import zipfile

from check_submission import check_archive, check_path


class SubmissionTest(unittest.TestCase):
    def test_new_event(self):
        self.assertEqual(
            check_path("new-event/submissions/alice-git.zip", "Alice-Git"),
            "new-event/submissions/.open",
        )

    def test_wrong_path(self):
        for path in ("day/alice.zip", "day/submissions/bob.zip",
                     "day/arcade-track/alice.zip", "day/robocar-track/alice.zip"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                check_path(path, "Alice")

    def test_manifest(self):
        def archive(path, data):
            buffer = io.BytesIO()
            with zipfile.ZipFile(buffer, "w") as zipped:
                zipped.writestr(path, data)
            return buffer.getvalue()

        check_archive(archive("app.yaml", "name: Pixel Rally"))
        for data in (b"not a zip", archive("app/app.yaml", "name: Pixel Rally"), archive("app.yaml", "")):
            with self.assertRaises(ValueError):
                check_archive(data)


if __name__ == "__main__":
    unittest.main()
