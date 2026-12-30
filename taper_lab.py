"""Kiểm chứng số học chính xác (Fraction) abstract arXiv:2612.45985.

Late-Life Prediction of Turbofan Remaining Useful Life from Multisensor
Records across Operating Regimes (Sungsoo Kim, Sunghwan Park, Yujin Lee,
Jaehyeon Park, Howoong Lee, nộp 29/12/2026). Chỉ dùng số in trong
abstract chính thức; không chạy hệ thống gốc.
"""
from fractions import Fraction as F

# --- Số in trong abstract ---
LATE_SHARE = F(10, 100)          # 10% cuối đời, xác định bằng endpoint tham chiếu
RED_FD002 = F(475, 1000)         # giảm MAE 47,5% ở 10% cuối, C-MAPSS FD002
RED_FD004 = F(692, 1000)         # giảm 69,2%, FD004
RED_NCMAPSS = F(536, 1000)       # giảm 53,6%, N-CMAPSS
EARLY_EXCESS_LO = F(168, 1000)   # MAE đầu đời N-CMAPSS cao hơn prior 16,8%
EARLY_EXCESS_HI = F(33, 100)     # ... tới 33,0%
OVERALL_EXCESS = F(57, 1000)     # MAE tổng N-CMAPSS cao hơn thấp nhất 5,7%
# Baseline headline: "best-performing uncalibrated baseline" từng benchmark.
# Abstract không in: MAE tuyệt đối, số baseline/tên, số động cơ/quan sát,
# định nghĩa "early-life", CI/seed, kết quả FD001/FD003.


def remaining(reduction):
    """Tỉ lệ MAE còn lại sau giảm `reduction` (phân số)."""
    return 1 - reduction


def factor(reduction):
    """Hệ số cải thiện 1/(1-reduction)."""
    return 1 / (1 - reduction)


def rounding_factor_range(reduction, decimals=3):
    """Khoảng hệ số thật khi % giảm làm tròn 1 chữ số thập phân (%)."""
    half = F(5, 10000)  # 0,05 điểm %
    return factor(reduction - half), factor(reduction + half)


def calibration_breakeven(reduction):
    """Baseline chỉ cần tự giảm MAE đúng `reduction` nhờ hiệu chuẩn
    (calibration) là headline biến mất: hòa vốn = chính % giảm in."""
    return reduction


def implied_late_early_ratio(early_excess, late_reduction=RED_NCMAPSS,
                             overall_excess=OVERALL_EXCESS,
                             late_weight=LATE_SHARE):
    """Giả định cùng một baseline và trọng số quan sát đầu/cuối là
    (1-w)/w: suy tỉ lệ r = MAE_cuối_baseline / MAE_đầu_baseline từ
    ba số N-CMAPSS in trong abstract.

    ((1-w)(1+e) + w(1-d) r) / ((1-w) + w r) = 1 + overall
    """
    w = late_weight
    a = (1 - w) * (1 + early_excess)
    b = w * (1 - late_reduction)
    c = 1 + overall_excess
    return (a - c * (1 - w)) / (c * w - b)


def breakeven_late_weight(early_excess, late_reduction=RED_NCMAPSS):
    """Trọng số quan sát cuối đời tối thiểu để tổng hòa vốn, giả định
    MAE đầu = MAE cuối ở baseline (r=1): (1-w)(1+e) + w(1-d) = 1."""
    return early_excess / (early_excess + late_reduction)


def mae_of_errors(errors):
    """MAE của danh sách sai số có dấu (đồ chơi dịch chuyển)."""
    return sum(abs(e) for e in errors) / len(errors)


def shifted_mae(errors, shift):
    """MAE sau khi dịch mọi dự đoán xuống `shift` (sai số trừ shift)."""
    return mae_of_errors([e - shift for e in errors])
