# taper-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
**Late-Life Prediction of Turbofan Remaining Useful Life from Multisensor
Records across Operating Regimes** (arXiv:2612.45985, Sungsoo Kim,
Sunghwan Park, Yujin Lee, Jaehyeon Park, Howoong Lee, nộp 29/12/2026).
Chỉ đọc abstract chính thức, không chạy hệ thống gốc. Thư viện chuẩn
thuần, 11 test, benchmark 6 bảng.

## Abstract in gì

Gần cuối đời động cơ turbofan, ước lượng thừa tuổi thọ còn lại (RUL) để
lại quá ít thời gian bảo trì theo kế hoạch; thay đổi tải vận hành che
dấu hiệu suy thoái trong nhiệt độ/áp suất. Nhóm tác giả căn chỉnh cảm
biến theo tải và dùng TAPER (Terminal-Aware Projection of Engine
Records) nắm mẫu đa cảm biến cùng thay đổi gần đây; một bộ dự đoán duy
nhất kết hợp biểu diễn này với lịch sử suy thoái. Đánh giá trên C-MAPSS
và N-CMAPSS; endpoint tham chiếu của từng lượt test được dùng **sau khi
đã tạo dự đoán** để xác định 10% cuối đời. Trong đoạn đó, MAE tại các
quan sát test khớp nhau giảm **47,5%** (FD002), **69,2%** (FD004),
**53,6%** (N-CMAPSS) so với **baseline chưa hiệu chuẩn tốt nhất** từng
benchmark; phần lớn giảm đến từ giảm ước lượng thừa trung bình. Nhưng
trên N-CMAPSS, MAE đầu đời cao hơn các phương pháp trước
**16,8–33,0%** và MAE tổng cao hơn mức tổng thấp nhất **5,7%**.
Abstract không in: MAE tuyệt đối (chu kỳ), tên/số baseline, số động
cơ/quan sát, định nghĩa "đầu đời", độ phân tán/CI/seed, kết quả
FD001/FD003, hay quy tắc chuyển đổi khi vận hành thật.

## Phát hiện chính

1. **Chữ "uncalibrated" gánh headline.** Baseline so sánh là baseline
   *chưa hiệu chuẩn* tốt nhất. Hòa vốn hiệu chuẩn đúng bằng chính con
   số in: nếu hiệu chuẩn hậu kỳ (dịch/thu hẹp dự đoán RUL) tự giảm MAE
   cuối đời của baseline 47,5/69,2/53,6% thì lợi thế TAPER còn 0.
   Abstract tự nói phần lớn giảm đến từ giảm ước lượng thừa — đúng
   thành phần một phép dịch bias xuống sửa được rẻ nhất. Đồ chơi:
   sai số 8×(+10) + 2×(−10) có MAE 10; dịch mọi dự đoán xuống 10 cho
   MAE 4, giảm 60% — cỡ headline — không cần biểu diễn cảm biến nào.
   Không có baseline đã hiệu chuẩn trong abstract nên không tách được
   bao nhiêu trong 47,5–69,2% là TAPER, bao nhiêu là sửa bias.
2. **Đoạn 10% được xác định bằng endpoint mà người vận hành không
   biết.** Dùng endpoint sau khi dự đoán là trung thực, không rò rỉ vào
   dự đoán; nhưng hiệu năng có điều kiện trên đoạn oracle này không
   phải hiệu năng triển khai. Muốn hưởng lợi cuối đời mà tránh hại đầu
   đời cần một quy tắc kích hoạt ("đã vào cuối đời chưa") — độ chính
   xác của quy tắc đó không in. Dùng mô hình mọi lúc thì trên N-CMAPSS
   tổng thể tệ hơn 5,7%.
3. **Ba số N-CMAPSS ép một tỉ lệ ẩn.** Giả định cùng baseline và trọng
   số quan sát cuối đời 10%: từ đầu đời +16,8–33,0%, cuối đời −53,6%,
   tổng +5,7% suy ra MAE cuối đời của baseline phải gấp **1,68–4,14×**
   MAE đầu đời (999/593 tới 2457/593). Nếu tỉ lệ thật nhỏ hơn, ba số
   không thể cùng một baseline/trọng số — mà abstract đúng là đổi
   baseline giữa các câu (cuối đời: best uncalibrated; đầu đời: "prior
   methods"; tổng: lowest overall), nên phép ghép chỉ là kiểm tra tính
   nhất quán có điều kiện.
4. **Trọng số hòa vốn vượt xa 10%.** Nếu MAE đầu = cuối ở baseline,
   đoạn cuối cần chiếm **23,86%** (đầu +16,8%) tới **38,11%** (đầu
   +33,0%) tổng quan sát mới hòa vốn tổng — gấp 2,4–3,8 lần trọng số
   danh nghĩa 10% của đoạn. Thắng lớn ở một lát mỏng không bù thua vừa
   ở phần còn lại, và abstract in thẳng điều đó ở câu cuối: điểm mạnh
   thật về trung thực.
5. **Dải đầu đời 16,8–33,0% che baseline nào là "thật".** Tỉ lệ hai đầu
   1,96×; suy ra prior tốt nhất thấp hơn prior tệ nhất 12,18% MAE
   (1,168/1,33 = 0,8782). So với prior tốt nhất, mức thua đầu đời là
   33,0% — đầu xấu của dải — trong khi headline cuối đời so với best
   baseline là đầu bảo thủ. Hai hướng chọn baseline không đối xứng.
6. **Không thang tuyệt đối, không mẫu số.** Giảm 69,2% còn 30,8%
   (3,2468×; làm tròn [3,2415; 3,2520]×), 47,5% còn 52,5% (1,9048×),
   53,6% còn 46,4% (2,1552×); trung bình ba mức giảm 56,77%. Nhưng MAE
   còn lại là bao nhiêu chu kỳ, trên bao nhiêu động cơ/quan sát, và
   "đầu đời" là bao nhiêu % đầu — đều không in, nên không đọc được ý
   nghĩa bảo trì (còn đủ thời gian lên kế hoạch hay không) từ abstract.
   FD001/FD003 cũng không có số nào.
7. **Điểm mạnh thật:** endpoint chỉ dùng sau dự đoán và nói rõ; so với
   baseline tốt nhất từng benchmark thay vì baseline yếu; và tự in mặt
   thua (đầu đời +16,8–33,0%, tổng +5,7%) ngay trong abstract thay vì
   giấu sau headline cuối đời.

## Chạy

```bash
python3 -m unittest -v   # 11 test
python3 benchmark.py     # 6 bảng
```

## English summary

Exact-arithmetic (Fraction) audit of the abstract of arXiv:2612.45985
(TAPER, late-life turbofan RUL). Late-life (last 10%) MAE falls
47.5/69.2/53.6% versus the best *uncalibrated* baseline, mostly via
lower overprediction — exactly what a downward bias shift fixes: in a
toy with errors 8×(+10), 2×(−10), shifting predictions down by 10 cuts
MAE 60% with no sensor representation, and calibration break-even
equals the headline percentages themselves. The last-10% segment is
identified from the reference endpoint after forecasting (honest, no
leakage), but no deployable trigger rule is reported, and always-on
use is 5.7% worse overall on N-CMAPSS. Combining the three N-CMAPSS
numbers under one baseline and 10% late weight forces baseline
late-life MAE to be 1.68–4.14× early-life MAE; break-even late weight
at equal MAEs is 23.86–38.11%, far above the nominal 10%. No absolute
MAE, engine/observation counts, early-life definition, or FD001/FD003
numbers appear in the abstract.
