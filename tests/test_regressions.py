"""Regression tests for file switching, box-plot KDE and ROI CSV export."""
import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import numpy as np
from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication([])

from ui.main_window import MainWindow, _trapz


class FakeParser:
    """One-row, two-pixel dataset with a single peak at m/z 500."""

    def __init__(self, values):
        self.values = values
        self.coordinates = [(1, 1, 1), (2, 1, 1)]
        self.imzmldict = {"max count of pixels x": 2, "max count of pixels y": 1}

    def getspectrum(self, i):
        return np.array([500.0]), np.array([self.values[i]], dtype=float)


class TestRegressions(unittest.TestCase):
    def setUp(self):
        self.win = MainWindow()

    def test_new_file_does_not_reuse_previous_image(self):
        for mode in (0, 1):  # raw, TIC
            self.win.comboNorm.setCurrentIndex(mode)
            self.win.parser = FakeParser([10, 20])
            self.win._get_ion_image_cached(500, 0.5, 1)
            self.win._reset_for_new_file()
            self.win.parser = FakeParser([70, 30])
            image = self.win._get_ion_image_cached(500, 0.5, 1)
            expected = [[70, 30]] if mode == 0 else [[50, 50]]
            np.testing.assert_allclose(image, expected)

    def test_trapezoid_works_on_installed_numpy(self):
        self.assertAlmostEqual(float(_trapz([0, 1, 0], [0, 1, 2])), 1.0)

    def test_roi_csv_button_is_enabled(self):
        self.assertTrue(self.win.btnROIcsv.isEnabled())


if __name__ == "__main__":
    unittest.main()
