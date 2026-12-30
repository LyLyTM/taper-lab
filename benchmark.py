"""6 bảng kiểm chứng từ số trong abstract arXiv:2612.45985."""
from fractions import Fraction as F

import taper_lab as L


def pct(x):
    return f"{float(x):.2f}%"


print("== Bảng 1: MAE 10% cuối đời so best uncalibrated baseline ==")
for name, red in [("FD002", L.RED_FD002), ("FD004", L.RED_FD004),
                  ("N-CMAPSS", L.RED_NCMAPSS)]:
    lo, hi = L.rounding_factor_range(red)
    print(f"{name:9s} giảm {pct(red * 100)} còn {pct(L.remaining(red) * 100)} "
          f"({float(L.factor(red)):.4f}x, làm tròn [{float(lo):.4f}, "
          f"{float(hi):.4f}]x)")

print("\n== Bảng 2: hòa vốn hiệu chuẩn baseline ==")
for name, red in [("FD002", L.RED_FD002), ("FD004", L.RED_FD004),
                  ("N-CMAPSS", L.RED_NCMAPSS)]:
    print(f"{name:9s} baseline tự giảm {pct(red * 100)} nhờ calibration "
          f"là headline còn 0")

print("\n== Bảng 3: đồ chơi dịch bias thuần (8x +10, 2x -10) ==")
errors = [F(10)] * 8 + [F(-10)] * 2
for shift in [F(0), F(5), F(10), F(15)]:
    mae = L.shifted_mae(errors, shift)
    print(f"dịch xuống {float(shift):4.0f}: MAE {float(mae):.1f} "
          f"(giảm {pct((1 - mae / 10) * 100)})")

print("\n== Bảng 4: N-CMAPSS đầu đời vs tổng ==")
print(f"đầu đời cao hơn prior {pct(L.EARLY_EXCESS_LO * 100)}-"
      f"{pct(L.EARLY_EXCESS_HI * 100)}; tổng cao hơn thấp nhất "
      f"{pct(L.OVERALL_EXCESS * 100)} dù cuối đời giảm "
      f"{pct(L.RED_NCMAPSS * 100)}")

print("\n== Bảng 5: tỉ lệ MAE cuối/đầu baseline suy ra (w=10%, cùng baseline) ==")
for e in (L.EARLY_EXCESS_LO, L.EARLY_EXCESS_HI):
    r = L.implied_late_early_ratio(e)
    print(f"đầu đời +{pct(e * 100)} -> r = {r} = {float(r):.4f}x")

print("\n== Bảng 6: trọng số cuối đời hòa vốn tổng (r=1) ==")
for e in (L.EARLY_EXCESS_LO, L.EARLY_EXCESS_HI):
    w = L.breakeven_late_weight(e)
    print(f"đầu đời +{pct(e * 100)} -> cần w >= {float(w) * 100:.2f}% "
          f"quan sát ở đoạn cuối (danh nghĩa 10%)")
