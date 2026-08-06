import unittest
from unittest.mock import patch

from button import build_summary_message, is_point_in_button


class ButtonHitTest(unittest.TestCase):
    def test_inside_button_bounds(self):
        self.assertTrue(is_point_in_button(5, 2, 2, 1, 8, 3))

    def test_outside_button_bounds(self):
        self.assertFalse(is_point_in_button(10, 2, 2, 1, 8, 3))

    def test_build_summary_message_uses_agent(self):
        with patch("button.call_agent", return_value="ok") as mocked:
            result = build_summary_message(120, 40, "/tmp/work")
        self.assertEqual(result, "ok")
        mocked.assert_called_once_with(120, 40, working_directory="/tmp/work")


if __name__ == "__main__":
    unittest.main()
