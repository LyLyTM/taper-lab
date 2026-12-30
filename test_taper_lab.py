import unittest
from fractions import Fraction as F

import taper_lab as L


class TestTaper(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(L.remaining(L.RED_FD002), F(525, 1000))
        self.assertEqual(L.remaining(L.RED_FD004), F(308, 1000))
        self.assertEqual(L.remaining(L.RED_NCMAPSS), F(464, 1000))

    def test_factors(self):
        self.assertAlmostEqual(float(L.factor(L.RED_FD002)), 1.9048, places=4)
        self.assertAlmostEqual(float(L.factor(L.RED_FD004)), 3.2468, places=4)
        self.assertAlmostEqual(float(L.factor(L.RED_NCMAPSS)), 2.1552, places=4)

    def test_mean_reduction(self):
        mean = (L.RED_FD002 + L.RED_FD004 + L.RED_NCMAPSS) / 3
        self.assertAlmostEqual(float(mean * 100), 56.7667, places=4)

    def test_rounding_range_fd004(self):
        lo, hi = L.rounding_factor_range(L.RED_FD004)
        self.assertAlmostEqual(float(lo), 3.2415, places=4)
        self.assertAlmostEqual(float(hi), 3.2520, places=4)

    def test_calibration_breakeven(self):
        # Hiệu chuẩn baseline giảm đúng % headline là hòa vốn.
        for red in (L.RED_FD002, L.RED_FD004, L.RED_NCMAPSS):
            self.assertEqual(L.calibration_breakeven(red), red)
            self.assertEqual(L.remaining(red) / (1 - red), 1)

    def test_implied_ratio_low(self):
        r = L.implied_late_early_ratio(L.EARLY_EXCESS_LO)
        self.assertEqual(r, F(999, 593))
        self.assertAlmostEqual(float(r), 1.6847, places=4)

    def test_implied_ratio_high(self):
        r = L.implied_late_early_ratio(L.EARLY_EXCESS_HI)
        self.assertEqual(r, F(2457, 593))
        self.assertAlmostEqual(float(r), 4.1433, places=4)

    def test_breakeven_weight(self):
        self.assertEqual(L.breakeven_late_weight(L.EARLY_EXCESS_LO), F(21, 88))
        self.assertEqual(L.breakeven_late_weight(L.EARLY_EXCESS_HI), F(165, 433))
        # Cả hai đều lớn hơn 10% trọng số danh nghĩa của đoạn cuối.
        self.assertGreater(L.breakeven_late_weight(L.EARLY_EXCESS_LO),
                           L.LATE_SHARE)

    def test_shift_toy(self):
        # 8/10 dự đoán thừa +10, 2/10 thiếu -10: MAE 10.
        errors = [F(10)] * 8 + [F(-10)] * 2
        self.assertEqual(L.mae_of_errors(errors), 10)
        # Dịch xuống 10 (hiệu chuẩn bias thuần): MAE 4, giảm 60%.
        self.assertEqual(L.shifted_mae(errors, F(10)), 4)
        self.assertEqual(1 - L.shifted_mae(errors, F(10)) / 10, F(3, 5))

    def test_early_range_prior_spread(self):
        # TAPER = 1,168 x prior tệ nhất = 1,33 x prior tốt nhất
        # => prior tốt nhất thấp hơn prior tệ nhất bao nhiêu.
        ratio = (1 + L.EARLY_EXCESS_LO) / (1 + L.EARLY_EXCESS_HI)
        self.assertAlmostEqual(float(ratio), 0.8782, places=4)
        self.assertAlmostEqual(
            float(L.EARLY_EXCESS_HI / L.EARLY_EXCESS_LO), 1.9643, places=4)

    def test_overall_worse_despite_late_win(self):
        # Với r=1 và w=10%: tổng tỉ lệ > 1 ở cả hai đầu dải đầu đời.
        for e in (L.EARLY_EXCESS_LO, L.EARLY_EXCESS_HI):
            total = (1 - L.LATE_SHARE) * (1 + e) + L.LATE_SHARE * \
                L.remaining(L.RED_NCMAPSS)
            self.assertGreater(total, 1)


if __name__ == "__main__":
    unittest.main()
