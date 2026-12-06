# Repository Guidelines

## Cấu trúc dự án

Repository chứa báo cáo và poster LaTeX cho đồ án drone tải 1 kg.

- `Report_Latex_Template/main.tex`: điểm biên dịch báo cáo; ghép `before_chapters/`, `chapters/S1/` đến `S8/` và `appendices/`.
- `thesis_info.tex`, `style.sty`, `refs_list.bib` trong thư mục báo cáo: thông tin đồ án, định dạng và nguồn BibTeX.
- `Poster_Latex_Template/poster.tex`: poster; mỗi template có thư mục `figures/` riêng.
- `readme.md`: hướng dẫn nội dung; các PDF ở gốc là tài liệu mẫu/tham khảo.

## Biên dịch và phát triển

Cài bản phân phối TeX có hỗ trợ tiếng Việt. Chạy từ thư mục template để đường dẫn tương đối hoạt động:

```powershell
cd Report_Latex_Template
pdflatex -interaction=nonstopmode -file-line-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -file-line-error main.tex
pdflatex -interaction=nonstopmode -file-line-error main.tex
```

Chuỗi lệnh tạo PDF và cập nhật trích dẫn, mục lục, tham chiếu. Có thể dùng `latexmk -pdf main.tex`. Với poster, chạy `latexmk -pdf poster.tex` trong `Poster_Latex_Template/`.

`.vscode/settings.json` cấu hình LaTeX Workshop tự build khi lưu bằng pdfLaTeX và BibTeX.

## Quy ước trình bày

Lưu UTF-8, giữ dấu tiếng Việt. Theo thụt lề của file hiện tại; dùng bốn khoảng trắng cho khối LaTeX mới. Giữ mẫu tên `S6_main.tex`, `S6_01_Bo_Du_Lieu.tex`; đặt hình bằng tên mô tả, không chứa khoảng trắng. Dùng nhãn như `fig:drone_test` và trích dẫn từ `refs_list.bib`. Chưa có formatter hoặc linter được cấu hình.

## Kiểm tra thay đổi

Không có bộ kiểm thử tự động hoặc yêu cầu coverage. Biên dịch template bị ảnh hưởng; kiểm tra log để xử lý lỗi và tham chiếu chưa xác định. Mở PDF kiểm tra dấu tiếng Việt, mục lục, hình, bảng và ngắt trang. Khi sửa chế độ in trong `main.tex`, kiểm tra cả hai chế độ.

## Commit và pull request

Lịch sử dùng thông điệp ngắn như `Khoi phuc template va viet bao cao GD1`; chưa có chuẩn Conventional Commits. Viết commit nêu rõ phần sửa. PR cần mô tả thay đổi, lệnh kiểm tra và kết quả; liên kết issue nếu có, kèm ảnh PDF khi sửa bố cục. Tránh đưa file biên dịch tạm vào commit.

## Trạng thái báo cáo (cập nhật 05/12/2026)

| Phần | Trạng thái | Ghi chú |
|:---|:---|:---|
| Chương 1 (`chapters/S1/`) | **Đã kiểm chứng và chốt** | Tác giả đã duyệt. Không sửa nếu không được yêu cầu rõ ràng. |
| Chương 2 (`chapters/S2/`) | **Đã kiểm chứng và chốt** | Tổng quan nghiên cứu liên quan đã được tác giả duyệt. Không sửa nếu không được yêu cầu rõ ràng. |
| Chương 3 đến 8, phụ lục, `before_chapters/` | Chưa kiểm chứng, còn là bản nháp | Có thể còn số liệu, nhận định hoặc `\todoNhom{...}` chưa xác nhận; chỉ coi là tham khảo. |

Việc đã làm gần đây:

- Mục 5.1 "Các linh kiện của drone" được viết lại theo sheet BOM của nhóm, tách thành file `chapters/S5/S5_01_Linh_Kien.tex` và được `S5_main.tex` gọi bằng `\input`. Nội dung gồm 11 linh kiện chính (chức năng, đặc điểm, nguồn mua, giá), bảng linh kiện phụ, bảng tổng hợp BOM và bảng linh kiện thay thế.
- Hình linh kiện dùng macro `\hinhLinhKien{tên file}{chú thích}{nhãn}` trong `style.sty`: đặt ảnh vào `figures/linhkien/` đúng tên file đã khai báo thì ảnh tự hiện, chưa có ảnh thì hiện khung trống.
- Đã chèn đủ 11 ảnh linh kiện chính (định dạng `.jpg`) vào `Report_Latex_Template/figures/linhkien/` và cập nhật đường dẫn trong `chapters/S5/S5_01_Linh_Kien.tex`. Lưu ý: ảnh FC hiện là ảnh minh họa bộ Pixhawk 6C + PM07 (không phải bản Mini + PM02 V3), ảnh động cơ là bản X4112S 320KV (cùng dòng X4112S).

Điểm còn lệch giữa các phần cần nhóm thống nhất (đã đánh dấu `\todoNhom` ở mục 5.1):

- BOM tạm tính hiện là 24.641.200 đồng, vượt mục tiêu dưới 23 triệu đồng ở Chương 1; phần Tóm tắt (`03_TomTat.tex`) vẫn ghi khoảng 22,3 triệu.
- BOM có mạch chia nguồn Matek PDB-HEX 12S (đã đặt mua), trong khi Chương 4 và Mục 5.2 vẫn ghi phương án dây chia tự hàn, không dùng PDB.
- Giá và nguồn mua trong sheet BOM mới khác bảng BOM cũ (FC, pin, khung, cánh, sạc...); các chương 4, 5, 6 và Phụ lục A2 chưa được rà soát theo giá mới.

Khi viết hoặc sửa các chương chưa chốt, lấy sheet BOM và các số liệu đã đo của nhóm làm nguồn chính; không tự tạo số liệu đo.

## Hướng dẫn cho trợ lý

Trả lời bằng tiếng Việt, có emoji, phong cách Gen Z theo `gpt.md`. Giữ văn phong học thuật trong báo cáo và chuyên nghiệp trong tài liệu hướng dẫn.
