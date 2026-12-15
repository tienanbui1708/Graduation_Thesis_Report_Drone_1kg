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
| Chương 1 — Giới thiệu | `chapters/S1/S1_main.tex` | Bối cảnh, mục tiêu, phạm vi và đóng góp |
| Chương 2 — Nghiên cứu liên quan | `chapters/S2/S2_main.tex` | Tổng quan công trình, sản phẩm và khoảng trống nghiên cứu |
| Chương 3 — Lý thuyết UAV | `chapters/S3/S3_main.tex` | Động lực học, điều khiển, cảm biến và công nghệ nền tảng |
| Chương 4 — Phân tích và thiết kế | `chapters/S4/S4_main.tex` | Yêu cầu, kiến trúc, phần cứng, phần mềm và kế hoạch kiểm thử |
| Chương 5 — Chế tạo và hiện thực | `chapters/S5/S5_main.tex` | Lựa chọn phần cứng, lắp ráp, firmware, thuật toán và tích hợp |
| Chương 6 — Thực nghiệm | `chapters/S6/S6_01_Bo_Du_Lieu.tex`<br>`chapters/S6/S6_02_Ket_Qua_Noi_Suy.tex` | Thiết lập bài test, dữ liệu, chỉ số đo, kết quả và thảo luận |
| Chương 7 — An toàn bay | `chapters/S7/S7_main.tex` | Kiểm tra trước chuyến bay, rủi ro, failsafe và bảo trì |
| Chương 8 — Kết luận | `chapters/S8/S8_main.tex` | Tổng kết, hạn chế và hướng phát triển |
| Phân công thành viên | `appendices/A1/A1_main.tex` | Khai báo trách nhiệm của từng thành viên |
| Phụ lục kỹ thuật | `appendices/A2/A2_main.tex` | BOM, sơ đồ chân, thông số PID, mã nguồn và nhật ký thử nghiệm |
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
Yêu cầu
  → Thiết kế
  → Lựa chọn phần cứng
  → Chế tạo và firmware
  → Kiểm thử định lượng
  → Đánh giá
  → Kết luận và phụ lục
```

Các nội dung kỹ thuật dài như BOM, pinout, tham số PID và mã nguồn nên đặt ở `appendices/A2/A2_main.tex`, không làm loãng các chương chính.

## 6. Khung nội dung tham khảo từ báo cáo đã bảo vệ

File mẫu được dùng để tham khảo cấu trúc là:

```text
HK253-DATN-059.pdf
```

Đây là tài liệu tham khảo nội dung, không được tự động ghép vào báo cáo của nhóm. Các điểm mạnh đã được chuyển thành khung viết trong template như sau:

| Nội dung tham khảo | Vị trí viết trong template | Nội dung nhóm cần điền |
|:---|:---|:---|
| Phân tích yêu cầu và kiến trúc hệ thống | `chapters/S4/S4_main.tex` | Yêu cầu chức năng, phi chức năng, sơ đồ khối, luồng dữ liệu và tiêu chí thiết kế |
| So sánh và lựa chọn linh kiện | `chapters/S4/S4_main.tex` | Tiêu chí chọn, bảng so sánh, tính toán tải nâng, công suất và lý do chọn |
| Chế tạo và hiện thực firmware | `chapters/S5/S5_main.tex` | Lắp ráp, hiệu chỉnh cảm biến, PID, motor mixing, failsafe và vòng lặp thời gian thực |
| GPS, telemetry và giao tiếp | `chapters/S5/S5_main.tex` | Giao thức, sơ đồ kết nối, định dạng dữ liệu, bản đồ và ghi log |
| Thiết lập kiểm thử và thu thập dữ liệu | `chapters/S6/S6_01_Bo_Du_Lieu.tex` | Môi trường, thiết bị, kịch bản bay, biến đo, cách lưu dữ liệu và điều kiện an toàn |
| Kết quả và đánh giá định lượng | `chapters/S6/S6_02_Ket_Qua_Noi_Suy.tex` | MAE, RMSE, độ vọt lố, thời gian xác lập, độ trễ, gói tin mất, thời lượng bay và tỷ lệ hoàn thành nhiệm vụ |
| BOM, pinout, PID và mã nguồn | `appendices/A2/A2_main.tex` | Danh sách linh kiện thực tế, sơ đồ nối dây, tham số cuối cùng và các đoạn mã quan trọng |

## 7. Quy trình điền nội dung của nhóm

Nên thực hiện theo thứ tự sau để nội dung giữa các chương nhất quán:

1. Điền thông tin hành chính trong `titlepage.tex`, các file `before_chapters/` và `appendices/A1/A1_main.tex`.
2. Viết mục tiêu, phạm vi và đóng góp ở Chương 1.
3. Chốt yêu cầu, kiến trúc, linh kiện và tiêu chí đánh giá ở Chương 4 trước khi viết Chương 5.
4. Ghi lại cấu hình phần cứng, sơ đồ kết nối và firmware thực tế ở Chương 5.
5. Chuẩn bị kịch bản test, dữ liệu thô và chỉ số đánh giá ở Chương 6. Không tự tạo số liệu nếu chưa có kết quả đo.
6. Đưa hình ảnh vào `Report_Latex_Template/figures/`, sau đó chèn bằng `\includegraphics` tại chương phù hợp.
7. Đưa nguồn đã sử dụng vào `refs_list.bib` và trích dẫn bằng `\cite{...}`.
8. Cuối cùng cập nhật Chương 7, Chương 8 và Phụ lục A2 dựa trên phiên bản hệ thống đã hoàn thiện.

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
