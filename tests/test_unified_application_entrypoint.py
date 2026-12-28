from __future__ import annotations

import unittest
from unittest.mock import patch

from noi.application import main


class NoiApplicationEntrypointTests(unittest.TestCase):
    def test_argument_sequence_is_forwarded_to_main_runtime(self) -> None:
        with patch("noi.application._run_application", return_value=3) as run:
            self.assertEqual(main(("--self-check",)), 3)
        run.assert_called_once_with(["--self-check"])

    def test_default_startup_preserves_runtime_default(self) -> None:
        with patch("noi.application._run_application", return_value=0) as run:
            self.assertEqual(main(), 0)
        run.assert_called_once_with(None)


if __name__ == "__main__":
    unittest.main()
