# Hướng dẫn cấu trúc báo cáo LaTeX

## 1. Tài liệu scan thủ tục đồ án

Các file scan được lưu tại:

```text
Report_Latex_Template/PhieuScan/
```

### Vị trí chèn trong báo cáo

Các trang scan được chèn trong [`main.tex`](Report_Latex_Template/main.tex), ngay sau trang bìa và trước phần **Lời cam đoan**.

```latex
\include{titlepage}
\newpage

% Vị trí chèn các phiếu scan thủ tục đồ án

\thesislayout

% Lời cam đoan, lời cảm ơn, tóm tắt...
```

Hiện các dòng chèn đang được comment:

```latex
% \includepdf[pages=-]{PhieuScan/1_PhieuNV_signed.pdf}
% \includepdf[pages=-]{PhieuScan/2_PhieuChamHD_signed.pdf}
% \includepdf[pages=-]{PhieuScan/3_PhieuChamPB_signed.pdf}
```

Khi có tài liệu của nhóm:

1. Đặt file PDF vào thư mục `Report_Latex_Template/PhieuScan/`.
2. Cập nhật tên file trong `main.tex` nếu cần.
3. Bỏ dấu `%` trước dòng `\includepdf`.

Tham số `pages=-` dùng để chèn toàn bộ các trang của PDF.

### Các file scan hiện có

| Nhóm | File | Nội dung |
|:---|:---|:---|
| Bản chưa ký | `1_PhieuNV.pdf` | Phiếu nhiệm vụ đồ án |
| Bản chưa ký | `2_PhieuChamHD.pdf` | Phiếu chấm hướng dẫn |
| Bản chưa ký | `3_PhieuChamPB.pdf` | Phiếu chấm phản biện |
| File gốc | `Phieu.docx` | File Word, không được LaTeX chèn trực tiếp |

Khi nhóm có phiếu đã ký, đặt tên file có hậu tố `_signed.pdf` theo đúng dòng `\includepdf` trong `main.tex`. Phiếu đã ký của nhóm khác trong folder mẫu không được đưa vào repo này vì repo công khai.

## 2. Các file cần chỉnh sửa

Tên đề tài, GVHD, hội đồng, họ tên và MSSV chỉ cần sửa một lần tại `thesis_info.tex`.

Các đường dẫn dưới đây tính từ thư mục `Report_Latex_Template/`.

| Phần nội dung | File / thư mục | Chức năng |
|:---|:---|:---|
| Trang bìa | [`titlepage.tex`](Report_Latex_Template/titlepage.tex) | Tên trường, tên đề tài, ngành, GVHD, sinh viên và thời gian |
| Lời cam đoan | `before_chapters/01_LoiCamDoan.tex` | Cam kết về tính trung thực và nguồn gốc đồ án |
| Lời cảm ơn | `before_chapters/02_LoiCamOn.tex` | Cảm ơn trường, giảng viên và đơn vị hỗ trợ |
| Tóm tắt | `before_chapters/03_TomTat.tex` | Tóm tắt vấn đề, giải pháp, thực nghiệm và kết quả |
| Danh mục viết tắt | `before_chapters/04_DanhMucVietTat.tex` | Giải thích các từ viết tắt dùng trong báo cáo |
| Chương 1 — Giới thiệu | `chapters/S1/S1_main.tex` | Bối cảnh, mục tiêu, thông số nhiệm vụ bay, phạm vi và cấu trúc báo cáo |
| Chương 2 — Cơ sở lý thuyết và các thành phần của drone | `chapters/S2/S2_main.tex` | Nguyên lý quadcopter, cơ sở vật lý cốt lõi, các thành phần của drone, giao tiếp, PID, ArduPilot và nghiên cứu liên quan |
| Chương 3 — Phân tích và thiết kế hệ thống | `chapters/S3/S3_main.tex` | Yêu cầu, kiến trúc, tính toán, lựa chọn linh kiện, kiểm tra tương thích, sơ đồ đấu dây và failsafe |
| Chương 4 — Mô phỏng drone dựa trên cấu hình và cơ sở lý thuyết đã chốt | `chapters/S4/S4_main.tex` | Mô phỏng ba tầng SITL, Gazebo, ROS 2: mô hình, bộ tham số, kịch bản, kết quả và hạn chế |
| Chương 5 — Hiện thực Drone giai đoạn 1 | `chapters/S5/S5_main.tex`<br>`chapters/S5/S5_01_Linh_Kien.tex` | Vật tư và chi phí, lắp ráp, cấu hình firmware, hiệu chuẩn, lỗi gặp khi lắp ráp và tinh chỉnh |
| Chương 6 — Lập trình bay, xây dựng hệ thống nhiệm vụ, thả tải và giám sát tự động | `chapters/S6/S6_main.tex` | Kiến trúc phần mềm, quy tắc an toàn, nhiệm vụ giao hàng, script Lua thả tải và cảnh báo, giám sát qua cầu WiFi ESP32 và ROS 2, quy trình kiểm chứng |
| Chương 7 — Thực nghiệm, đánh giá và an toàn bay | `chapters/S7/S7_main.tex`<br>`chapters/S7/S7_01_Bo_Du_Lieu.tex` đến `S7_04_An_Toan_Bay.tex` | Thiết lập kiểm thử, kết quả đo, bay thử ban đầu, an toàn bay và sổ rủi ro |
| Chương 8 — Kết luận | `chapters/S8/S8_main.tex` | Tổng kết, mức độ hoàn thành, hạn chế, bài học và kế hoạch giai đoạn 2 |
| Phụ lục A — Khai báo trách nhiệm | `appendices/A1/A1_main.tex` | Phân công của từng thành viên |
| Phụ lục B — Phụ lục kỹ thuật | `appendices/A2/A2_main.tex` | Nguồn mua linh kiện, sơ đồ chân, danh sách kiểm tra hiệu chuẩn, tham số PID và nhật ký thử nghiệm |
| Tài liệu tham khảo | `refs_list.bib` | Danh sách nguồn được trích dẫn bằng BibTeX |
| Thứ tự ghép báo cáo | [`main.tex`](Report_Latex_Template/main.tex) | Điều khiển thứ tự bìa, scan, chương, tài liệu tham khảo và phụ lục |

## 3. Hình ảnh và logo

Hình ảnh dùng trong báo cáo đặt tại:

```text
Report_Latex_Template/figures/
```

Ví dụ chèn hình:

```latex
\begin{figure}[H]
    \centering
    \includegraphics[width=0.8\textwidth]{figures/drone_test.png}
    \caption{Drone trong quá trình thử nghiệm.}
    \label{fig:drone_test}
\end{figure}
```

Logo trên bìa hiện được gọi trong `titlepage.tex` bằng file `figures/hcmut.png`. Có thể thay file này bằng logo của trường hoặc đơn vị tương ứng.

## 4. Tài liệu tham khảo

Thêm các mục BibTeX vào `Report_Latex_Template/refs_list.bib`, sau đó trích dẫn trong nội dung:

```latex
\cite{ten_khoa_tai_lieu}
```

Không nên đưa nguồn vào báo cáo nếu nguồn đó không được sử dụng hoặc không được trích dẫn trong nội dung.

Báo cáo đã có trích dẫn nên dòng `\include{references}` trong `main.tex` đang được bật. Sau khi thêm nguồn mới, cần chạy lại BibTeX.

## 5. Luồng viết báo cáo drone

Khung hiện tại được tổ chức theo chuỗi:

```text
Giới thiệu và thông số nhiệm vụ (Chương 1)
  → Cơ sở lý thuyết và các thành phần (Chương 2)
  → Yêu cầu, thiết kế và lựa chọn linh kiện (Chương 3)
  → Mô phỏng kiểm chứng (Chương 4)
  → Hiện thực: lắp ráp và firmware (Chương 5)
  → Lập trình bay, nhiệm vụ, thả tải và giám sát (Chương 6)
  → Thực nghiệm, đánh giá và an toàn bay (Chương 7)
  → Kết luận và kế hoạch giai đoạn 2 (Chương 8)
```

Bảng và hình chi tiết của từng chương đặt ngay trong chương đó. Phụ lục chỉ còn khai báo trách nhiệm (Phụ lục A) và phụ lục kỹ thuật (Phụ lục B: link mua, sơ đồ chân, tham số PID, nhật ký thử nghiệm).

## 6. Khung nội dung tham khảo từ báo cáo đã bảo vệ

File mẫu được dùng để tham khảo cấu trúc là:

```text
HK253-DATN-059.pdf
```

Đây là tài liệu tham khảo nội dung, không được tự động ghép vào báo cáo của nhóm. Các điểm mạnh đã được chuyển thành khung viết trong template như sau:

| Nội dung tham khảo | Vị trí viết trong template | Nội dung nhóm cần điền |
|:---|:---|:---|
| Phân tích yêu cầu và kiến trúc hệ thống | `chapters/S3/S3_main.tex` | Yêu cầu chức năng, phi chức năng, sơ đồ khối, luồng dữ liệu và tiêu chí thiết kế |
| So sánh và lựa chọn linh kiện | `chapters/S3/S3_main.tex` | Tiêu chí chọn, bảng so sánh, tính toán tải nâng, công suất và lý do chọn |
| Mô phỏng kiểm chứng | `chapters/S4/S4_main.tex` | Mô hình, bộ tham số, kịch bản, kết quả SITL, Gazebo, ROS 2 và hạn chế |
| Hiện thực: lắp ráp và firmware | `chapters/S5/S5_main.tex` | Lắp ráp, cấu hình firmware, hiệu chuẩn cảm biến, failsafe, tinh chỉnh PID và ghi log |
| GPS, liên kết điều khiển và giao tiếp | `chapters/S2/S2_main.tex` (nguyên lý), `chapters/S3/S3_main.tex` (gán cổng) | Giao thức, sơ đồ kết nối, cổng trên FC |
| Thiết lập kiểm thử và thu thập dữ liệu | `chapters/S6/S6_01_Bo_Du_Lieu.tex` | Môi trường, thiết bị, kịch bản bay, biến đo, cách lưu dữ liệu và điều kiện an toàn |
| Kết quả và đánh giá định lượng | `chapters/S6/S6_02_Ket_Qua_Noi_Suy.tex`, `S6_03_Bay_Thu_Ban_Dau.tex` | Ga treo, lực đẩy, thử tải, chất lượng điều khiển, failsafe, nhiệm vụ và log bay thử |
| Link mua, pinout, PID | `appendices/A2/A2_main.tex` | Nguồn mua linh kiện, sơ đồ chân, tham số cuối cùng và nhật ký thử nghiệm |

## 7. Quy trình điền nội dung của nhóm

Nên thực hiện theo thứ tự sau để nội dung giữa các chương nhất quán:

1. Điền thông tin hành chính trong `titlepage.tex`, các file `before_chapters/` và `appendices/A1/A1_main.tex`.
2. Viết mục tiêu, phạm vi và đóng góp ở Chương 1.
3. Chốt yêu cầu, kiến trúc, linh kiện và tiêu chí đánh giá ở Chương 3, kiểm chứng bằng mô phỏng ở Chương 4 trước khi viết Chương 5.
4. Ghi lại thao tác lắp ráp, cấu hình và firmware thực tế ở Chương 5.
5. Chuẩn bị kịch bản test, dữ liệu thô và chỉ số đánh giá ở Chương 6. Không tự tạo số liệu nếu chưa có kết quả đo.
6. Đưa hình ảnh vào `Report_Latex_Template/figures/`, sau đó chèn bằng `\includegraphics` tại chương phù hợp.
7. Đưa nguồn đã sử dụng vào `refs_list.bib` và trích dẫn bằng `\cite{...}`.
8. Cuối cùng cập nhật Chương 7 và Phụ lục B dựa trên phiên bản hệ thống đã hoàn thiện.

### Nhắc việc sau khi hoàn thành giai đoạn bay thử

Báo cáo hiện viết theo hiện trạng ngày 17/12/2026: chưa có số cân và đo lực đẩy (T0), chưa có giấy phép bay, chưa bay mang tải. Sau khi nhóm hoàn thành giai đoạn bay thử (hoặc từng việc trong đó), cần sửa lại báo cáo cho đúng những việc đã hoàn thành:

1. **Chương 1:** xem xét và viết lại phạm vi (Mục 1.3), Mục 1.4 và cột "Đã làm ở giai đoạn 1" của bảng đối chiếu sáu nhiệm vụ trong phiếu đăng ký.
2. **Tóm tắt:** cập nhật đoạn "Đã hoàn thành" và "Chưa thực hiện".
3. **Chương 6:** thêm lại bảng số đo (khối lượng, T0, tăng tải, failsafe, nhiệm vụ), bỏ các dòng đã làm khỏi Mục 6.4 "Kế hoạch đo và thử nghiệm tiếp theo", cập nhật điều kiện bay thử và tình trạng giấy phép bay.
4. **Chương 7:** cập nhật mục "Đã hoàn thành", "Đang chờ", bảng mức độ hoàn thành và hạn chế.
5. **Phụ lục B:** cập nhật các mục "Chưa làm" trong checklist hiệu chuẩn và tham số PID sau AutoTune.

Chỉ điền số đo thật từ log và dụng cụ đo, không điền số ước lượng vào ô số đo.

### Quy tắc thay placeholder

Các nội dung nằm trong dấu ngoặc vuông như `[Model]`, `[ ]` hoặc `TODO` chỉ là vị trí chờ điền. Trước khi nộp báo cáo cần tìm và thay toàn bộ placeholder trong các file `.tex`, đặc biệt ở:

```text
chapters/S4/
chapters/S5/
chapters/S6/
appendices/A1/
appendices/A2/
```

### Biên dịch và kiểm tra

Mở PowerShell tại thư mục `Report_Latex_Template/` rồi chạy:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Ở trên máy chưa có TexLive, soạn bằng VSCode:
Cách build:

'''
cd Report_Latex_Template
pdflatex -interaction=nonstopmode -file-line-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -file-line-error main.tex
pdflatex -interaction=nonstopmode -file-line-error main.tex
'''


Báo cáo đã bật tài liệu tham khảo nên cần chạy `bibtex main` giữa hai lần chạy `pdflatex`. Sau khi biên dịch, kiểm tra mục lục, danh mục hình/bảng, số trang, các bảng dài, hình ảnh và các trang scan.

Các dòng `\includepdf` trong `main.tex` vẫn đang được comment. Chỉ bỏ dấu `%` sau khi nhóm đã đặt đúng file scan của mình vào `Report_Latex_Template/PhieuScan/`.
