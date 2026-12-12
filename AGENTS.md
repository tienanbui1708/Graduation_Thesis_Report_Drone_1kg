# Repository Guidelines

> **Trợ lý: đọc lại toàn bộ file này trước mỗi việc trong project.** Người dùng cập nhật file thường xuyên; nội dung ở đây được ưu tiên hơn trí nhớ từ các phiên trước.

## Cấu trúc dự án

Repository chứa báo cáo và poster LaTeX cho đồ án drone tải 1 kg.

- `Report_Latex_Template/main.tex`: điểm biên dịch báo cáo; ghép `before_chapters/`, `chapters/S1/` đến `S7/` và `appendices/`. Số thư mục `S<n>` trùng số chương.
- `chapters/GD2_Tong_Quan_Nghien_Cuu/`: chương Tổng quan nghiên cứu liên quan cũ, để dành cho giai đoạn 2, đang comment trong `main.tex`.
- Mỗi chương có nhãn `chap:...` (ví dụ `chap:thiet_ke`); khi nhắc tới chương khác dùng `Chương~\ref{chap:...}`, không gõ cứng số chương.
- `thesis_info.tex`, `style.sty`, `refs_list.bib` trong thư mục báo cáo: thông tin đồ án, định dạng và nguồn BibTeX.
- `Poster_Latex_Template/poster.tex`: poster; mỗi template có thư mục `figures/` riêng.
- `readme.md`: hướng dẫn nội dung; các PDF ở gốc là tài liệu mẫu/tham khảo.

### Thư mục của người dùng

- `Report_Latex_Template/YeuCauTuKhoaMT/`: các file yêu cầu viết báo cáo từ Khoa (thông báo nộp báo cáo, phiếu chấm). Tóm tắt ở mục "Yêu cầu từ Khoa" bên dưới; khi có file mới thì đọc và cập nhật lại mục đó.
- `Report_Latex_Template/Temp_Images/ChuongN/`: ảnh người dùng tìm cho Chương N. Khi chèn vào báo cáo, chép ảnh sang `figures/chuongN/` (giữ nguyên bản trong `Temp_Images`) rồi trỏ `\includegraphics` tới `figures/chuongN/`.

## Biên dịch và phát triển

Máy đã cài MiKTeX (tự cài gói thiếu) và Strawberry Perl. Chạy từ thư mục template để đường dẫn tương đối hoạt động:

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

**Commit message viết bằng tiếng Anh** (từ ngày 09/12/2026), ngắn gọn, ở thể mệnh lệnh và nêu rõ phần sửa, ví dụ `Shorten chapters 2-5 and move detail tables to appendices C, D`. Các commit cũ trước ngày này viết tiếng Việt không dấu và được giữ nguyên, không viết lại lịch sử. Chưa có chuẩn Conventional Commits. PR cần mô tả thay đổi, lệnh kiểm tra và kết quả; liên kết issue nếu có, kèm ảnh PDF khi sửa bố cục. Tránh đưa file biên dịch tạm vào commit.

Thư mục này được đẩy lên **hai repo** (từ ngày 09/12/2026):

| Remote | Repo | Branch cục bộ → branch trên GitHub | Nội dung |
|:---|:---|:---|:---|
| `origin` (public) | https://github.com/tienanbui1708/Graduation_Thesis_Report_Drone_1kg | `main` → `main` | Báo cáo, poster, `tools/`; **không có** thư mục `claude_history/` (đã bỏ qua trong `.gitignore`). |
| `private` | https://github.com/tienanbui1708/Graduation_Thesis_Report_Drone_1kg-MH_Private | `private` → `main` | Toàn bộ nội dung của `main` cộng thêm `claude_history/` (lịch sử trò chuyện Claude Code của project, thêm bằng `git add -f`). |

Không tạo branch riêng khác; branch `TienAn` đã xóa. Branch `MH` trên repo public là branch khác của nhóm, không push đè lên.

Quy trình mỗi lần commit và push (chạy từ thư mục gốc repo):

```powershell
# 1. Repo public
git status
git add <các file đã sửa>
git commit -m "Short English description of the change"
git push origin main
# 2. Repo private: gộp main vào branch private, cập nhật lịch sử Claude rồi push
git switch private
git merge main --no-edit
powershell -ExecutionPolicy Bypass -File tools\claude_history_sync.ps1
git add -f claude_history
git commit -m "Update Claude chat history"   # bỏ qua nếu không có thay đổi
git push private private:main
git switch main
```

Khi quay về `main`, thư mục `claude_history/` biến mất khỏi ổ đĩa vì `main` không theo dõi nó; bản gốc vẫn nằm ở `%USERPROFILE%\.claude\projects\`.

Lịch sử Claude có đường dẫn file dài hơn 260 ký tự, nên trên Windows phải bật git config core.longpaths true (đã bật cho repo này; máy mới thì chạy git clone -c core.longpaths=true <url>).

Mở lại cuộc trò chuyện trên máy khác: clone repo **private**, chạy `powershell -ExecutionPolicy Bypass -File tools\claude_history_restore.ps1` ở thư mục gốc repo, rồi chạy `claude --resume` trong thư mục đó và chọn phiên.

**Hiện log git cho người dùng:** mỗi lần trợ lý commit hoặc push, câu trả lời trong khung chat phải có một mục "Log GitHub" liệt kê từng lệnh git đã chạy kèm kết quả rút gọn (ví dụ `5b14584..bd0bc4a  main -> main`) và giải thích ngắn mỗi lệnh làm gì, để người dùng theo dõi và tự học cách push.

Bắt buộc khi commit và push:

- **Không được có dòng `Co-Authored-By` hoặc bất kỳ tên đồng tác giả Claude nào** trong commit message. Tác giả commit là người dùng.
- **Trước khi push, kiểm tra trạng thái đăng nhập thực tế** (ví dụ `gh auth status`, `git config user.name`, `git config user.email`). Tài khoản phải là `tienanbui1708` hoặc đúng người đang làm việc; nếu khác thì dừng lại và hỏi người dùng, không push.

## Yêu cầu từ Khoa (tóm tắt từ `YeuCauTuKhoaMT/`)

Đồ án thuộc loại **Đồ án môn học Kỹ thuật Máy tính** (thông báo của Khoa KH & KT Máy tính ngày 27/11/2026, file `TB_nopbaocao_Doan-DeCuong-DATN_261.docx`, phần "Đồ án chuyên ngành (KHMT), Đồ án MH Kỹ thuật Máy tính").

### Nộp báo cáo

| Hạng mục | Yêu cầu |
|:---|:---|
| Hạn nộp | **9:00 ngày 21/12/2026**. Nộp trễ bị xem xét trừ điểm. |
| Duyệt | GVHD phải thông qua trước khi nộp; GVHD xác nhận với Khoa thì mới được bảo vệ. |
| Số lượng | 1 file PDF cho cả nhóm, một đại diện nộp. |
| Số trang (không kể phụ lục) | Đề tài từ 2 sinh viên: **50 đến tối đa 150 trang A4**, phải thể hiện rõ **phần nội dung chung của nhóm và phần riêng của từng sinh viên**. |
| Nơi nộp | Hệ thống quản lý đồ án https://project-cse.hcmut.edu.vn/login. Bản cứng chỉ nộp khi GVHD yêu cầu. |
| Tên file | `Mã đồ án_MSSV1_MSSV2_...`, ví dụ `HK261-DAGD1_2158888_2159999`. Mã đồ án của nhóm: chưa xác nhận. |
| Biểu mẫu | https://cse.hcmut.edu.vn → Tin tức → Tin học vụ → Biểu mẫu. |

### Bảo vệ

- Không có phản biện đối với môn này.
- Bảo vệ trực tiếp trước hội đồng, trong các tuần 21/12/2026, 28/12/2026 và 04/01/2027. Tên hội đồng được thông báo vào tuần 2 tháng 12.
- Chuẩn bị slide PowerPoint (hoặc tương đương). Đề tài nhiều sinh viên trình bày **tối đa 20 phút**.

### Phiếu chấm (`Form_Danhgia_DAchuyennganh-DAMHKTMT_20230424_v2.pdf`)

| Tiêu chí | Điểm tối đa | Mức cao nhất | Phần báo cáo đáp ứng |
|:---|:---:|:---|:---|
| 1. Mục tiêu của đề tài | 10 | Mục tiêu rõ ràng, phù hợp với tên đề tài | Chương 1 (Mục 1.2) |
| 2. Phát biểu yêu cầu | 10 | Hơn 80% yêu cầu rõ ràng, khả thi | Chương 1 (thông số nhiệm vụ), Chương 3 (yêu cầu chức năng, phi chức năng) |
| 3. Nghiên cứu tổng quan | 10 | Ít nhất 3 vấn đề liên quan và ít nhất 3 nghiên cứu liên quan | Chương 2; cần nhóm quyết định chỗ trình bày nghiên cứu liên quan (xem ghi chú dưới bảng) |
| 4. Giải pháp đề xuất | **30** | Nhiều giải pháp, nêu rõ lý do và biện luận đúng vì sao chọn | Chương 3 (so sánh phương án, kiểm tra tương thích); tab "Các phương án đã xem xét và lý do loại" trong Google Docs |
| 5. Kế hoạch giai đoạn kế tiếp | 10 | Rõ nội dung, thời gian, nhân sự, kết quả mong đợi | Chương 7 (Mục 7.5, bảng `tab:S7_ke_hoach`) |
| 6. Khả năng viết báo cáo | 10 | Cấu trúc rõ, chi tiết quá trình và kết quả, ý mạch lạc, rất ít lỗi trình bày | Toàn báo cáo |
| 7. Thuyết trình | 20 | Đầy đủ, tự tin, cuốn hút, đúng giờ | Slide |
| Điểm thưởng | 10 | Ví dụ kết quả vượt trội | |

Ghi chú khi viết:

- Tiêu chí 3 yêu cầu trình bày ít nhất 3 nghiên cứu liên quan. Chương Tổng quan nghiên cứu liên quan đã được chuyển sang giai đoạn 2, nên nhóm cần chọn chỗ đáp ứng tiêu chí này (ví dụ một mục ngắn trong Chương 1 hoặc Chương 2).
- Tiêu chí 4 nặng điểm nhất: mỗi lựa chọn linh kiện ở Chương 3 nên có phương án so sánh và lý do loại.
- Tiêu chí 5: Chương 7 (Kết luận) cần kế hoạch giai đoạn 2 có nội dung, mốc thời gian, phân công và kết quả mong đợi.
- Phân công riêng từng sinh viên được trình bày ở Phụ lục A1 (Khai báo trách nhiệm).

## Nguồn tài liệu chính

Google Docs đồ án Drone HK261 của nhóm. Nội dung giai đoạn 1 nằm chủ yếu ở tab **Build drone demo GĐ1**:
https://docs.google.com/document/d/10GygnDvxgneyxfv9L7twqxGKb0u0oJL5vkCK9etk0ks/edit?tab=t.iyirg2g4zpj7

Doc rất lớn (khoảng 500 nghìn ký tự, gồm nhiều tab). Đọc bằng công cụ Google Drive `read_file_content` rồi lưu ra file để tìm theo tiêu đề; các công thức trong doc bị mất khi xuất ra văn bản. Các tab chính và chương tương ứng:

| Tab trong doc | Dùng cho |
|:---|:---|
| Cấu hình chốt ngày 18/10/2026, Phạm vi và yêu cầu đã chốt | Chương 1, Chương 3 |
| Thông số nhiệm vụ bay | Chương 1 (Mục 1.2, 1.3) |
| Các thuật ngữ trong đồ án | Danh mục viết tắt, Chương 2 |
| Cơ sở lý thuyết vật lý để chọn linh kiện | Chương 2 (lý thuyết), Chương 3 (tính toán và chọn linh kiện) |
| Từ trường và cỡ dây | Chương 2, Chương 5 |
| Hiển, Hưng - Định hướng làm và viết báo cáo | Chương 2 (mạch FC, giao thức, nguyên lý bay, ArduPilot), Chương 5, Chương 6 |
| Các phương án đã xem xét và lý do loại | Chương 3 |
| Mô phỏng bay Drone SITL ROS2 Gazebo, Hướng dẫn chạy thử từng bài, Giải thích log | Chương 4 |
| Kịch bản lắp ráp và cấu hình drone Tarot 650 (có nhật ký lắp ráp, sửa lỗi, phân tích log bay 2--3/12), Sơ đồ đấu dây | Chương 5, Chương 6 |
| Pháp lý và địa điểm bay thử | Chương 6 (Mục An toàn bay) |
| GD2 - 50kg Payload, An - 50kg Payload, Phương án An | Kế hoạch giai đoạn 2 (Chương 7) |

## Trạng thái báo cáo (cập nhật 08/12/2026)

| Phần | Trạng thái | Ghi chú |
|:---|:---|:---|
| Chương 1. Giới thiệu (`chapters/S1/`) | **Đã viết lại, chờ nhóm duyệt** | Viết lại theo khảo sát ứng dụng drone cỡ lớn và tab "Thông số nhiệm vụ bay" trong Google Docs của nhóm. Ảnh ở `figures/chuong1/`, mỗi ảnh có ghi nguồn; các nhận định ứng dụng có trích dẫn. Mục 1.2 tách mục tiêu dài hạn (tải trên 40 kg) và mục tiêu giai đoạn 1 (tải 1 kg). Mục 1.4 dùng `\ref` cho số chương. |
| Tổng quan nghiên cứu liên quan (`chapters/GD2_Tong_Quan_Nghien_Cuu/`) | Để dành cho giai đoạn 2 | Không đưa vào báo cáo giai đoạn 1. |
| Chương 2. Cơ sở lý thuyết vật lý (`chapters/S2/`) | **Đã viết lại, chờ nhóm duyệt** | Viết lại theo tab "Cơ sở lý thuyết vật lý", "Từ trường và cỡ dây", "Các thuật ngữ" và định hướng của Hiển, Hưng trong Google Docs. Tên chương đổi theo yêu cầu nhóm; phần mô phỏng (SITL, Gazebo, ROS2) thuộc Chương 4, không đưa vào Chương 2. Mục 2.11 "Các nghiên cứu và dự án liên quan" đáp ứng tiêu chí 3 của phiếu chấm (7 nghiên cứu, bảng `tab:S2_lien_quan`); đồ án HK253-DATN-059 đã được tóm tắt từ file `YeuCauTuKhoaMT/HK253-DATN-059.pdf`. Đã gọn 08/12/2026: bảng nhiễu từ, liên kết truyền thông và module ArduPilot chuyển sang Phụ lục C; thêm nhãn `sec:S2_pid`. |
| Chương 3. Phân tích và thiết kế hệ thống (`chapters/S3/`) | **Đã viết lại, chờ nhóm duyệt** | Viết lại theo tab "Phạm vi và yêu cầu đã chốt", "Cơ sở lý thuyết vật lý", "Các phương án đã xem xét và lý do loại", "Sơ đồ đấu dây" và "Kịch bản lắp ráp". Đã bỏ toàn bộ nội dung về ngân sách. Có thêm hướng giải pháp mức hệ thống, cấu hình tham khảo, đối chiếu Saolatek S650, ma trận phương án linh kiện, 15 tiêu chí khả thi, Matek PDB-HEX (đã chốt), không dùng telemetry mặt đất, GPS M10 không có nút an toàn (`BRD_SAFETY_DEFLT` = 0), bảng kết nối và tham số failsafe. Sơ đồ đấu dây `figures/tikz_sodo_dauday.tex` dùng PDB-HEX và tên cổng thực tế; bản của poster được chép đồng bộ từ bản báo cáo. Đã gọn 08/12/2026 (34 → 20 trang): bỏ 6 bảng so sánh trùng với ma trận `tab:S3_tradeoff` (nội dung loại được viết thành câu trong từng mục con), bỏ `tab:S3_kiemchung` và hình điều khiển phân tầng, chuyển 13 bảng tra cứu sang Phụ lục C. |
| Chương 4. Mô phỏng drone dựa trên cấu hình và cơ sở lý thuyết đã chốt (`chapters/S4/`) | **Viết lại theo repo mô phỏng mới (08/12/2026), chờ nhóm duyệt** | Nguồn: repo `C:\Users\dell1\Downloads\An\DroneSimulation` (GitHub `Drone_1kg_Simulation`), số liệu từ `logs/*/ket_qua.md` các lần chạy 06--07/12/2026. SITL ghim `Copter-4.6.3` (FC thật 4.7.2). Có mô hình SITL (3,29 kgf, quán tính cố định, lực cản hiệu chỉnh), hiệu chỉnh cánh Gazebo theo UIUC (`a0` 0,6), WindEffects 0,72. Kết quả: MP1.1 ga treo 0,306 / 1537 µs / 444 W; MP1.4 0,227→0,306; MP1.2 xoay ±185 µs (Gazebo +100/−83); MP1.3 SITL −0,2/−2,7/−3,3 %, Gazebo +1,3/+4,4/+9,8 %; MP1.5 3,67 phút, 81 %; MP1.6 6/6; MP1.7 bảng SITL và Gazebo; MP1.8 46 % / 21,4 %; mục mới MP1.9 script Lua (`tha_tai.lua`, `canh_bao.lua`, `sec:S4_lua`); MP2.1 PWM 1473→1549, khớp dự đoán 4--5 µs; MP2.2; MP2.3 nhích 11 cm; MP3.x SITL 7/7, Gazebo 6/6. Hình ở `figures/chuong4/mp*.png` (chép từ `logs`, đã đổi tên bỏ dấu chấm). Đã cập nhật theo: Bảng `tab:S6_ga_treo` (0,227 / 0,237), Mục 5.8 (`sec:S5_mo_rong`, script Lua), Chương 7 và Tóm tắt. Đã gọn 08/12/2026 (27 → 17 trang): 10 bảng, 8 hình và mục lỗi đã sửa chuyển sang Phụ lục D; trong chương còn 3 hình (MP1.1, MP1.5, MP2.3) và các bảng kết quả chính. |
| Chương 5. Chế tạo và hiện thực hệ thống (`chapters/S5/`) | **Đã viết lại theo thực tế lắp ráp, chờ nhóm duyệt** | Đã lắp ráp xong; không còn câu "đánh dấu TODO để cập nhật". Lấy từ kịch bản lắp ráp và nhật ký sửa lỗi trong doc. Firmware ArduCopter V4.7.2 (fb773567). Bảng tham số đã chốt `BATT_CRT_VOLT` 20,4, `FENCE_RADIUS` 100, `RTL_ALT` 2500. Có mục lỗi gặp khi lắp ráp (`tab:S5_loi`). Bỏ mục Cấp nguồn lần đầu và mục Linh kiện thay thế. Bảng 5.1 linh kiện phụ chỉ còn hàng đã mua hoặc có sẵn, không còn cột trạng thái. Bảng `tab:S5_bom` đổi tên "Tổng hợp chi phí BOM", gồm 11 linh kiện chính và linh kiện phụ có hóa đơn (đọc từ ảnh dán trong tab "DS Linh kiện phụ" của sheet BOM), tổng 25.708.814 đồng. Ảnh động cơ và pin đúng loại ở `figures/chuong5/`. Đã gọn 08/12/2026: 11 mục con linh kiện gộp thành bảng `tab:S5_chinh` và lưới ảnh `fig:S5_linhkien` (nhãn `fig:S5_fc`... giữ ở hình con). |
| Chương 6. Thực nghiệm, đánh giá và an toàn bay (`chapters/S6/`) | **Gộp Chương 6 và Chương 7 cũ, chờ nhóm duyệt** | Bảng ga treo đã đổi sang số mô phỏng mới (SITL 0,227, Gazebo 0,237; đo thật 0,20 thấp hơn 12--16 %). Thêm `S6_03_Bay_Thu_Ban_Dau.tex` (kiểm tra không cánh, diễn biến bay thử 27/11--2/12, phân tích log 3/12, ga treo không tải khoảng 0,20 so với mô phỏng và tính toán) và `S6_04_An_Toan_Bay.tex` (pháp lý, thủ tục xin phép bay, địa điểm bay ở rìa Hóc Môn, pin, kiểm tra trước bay, sổ rủi ro `tab:S6_rui_ro`, bảo trì). Các bảng số đo T0, T4--T8 vẫn để `\chuaDo` vì chưa bay tăng tải. |
| Chương 7. Kết luận (`chapters/S7/`) | **Viết lại, chờ nhóm duyệt** | Thay Chương 8 cũ (đã xóa thư mục `S8/`). Gồm tổng kết theo chương, bảng mức độ hoàn thành mục tiêu, hạn chế, bài học, kế hoạch giai đoạn 2 theo phương án A v0.5 (X8 đồng trục, MTOW 100 kg, 14S) với bảng nội dung, thời gian, nhân sự, kết quả mong đợi. Mốc thời gian là dự kiến, nhóm cần xác nhận. || Phụ lục, `before_chapters/` | Cần bổ sung và rà soát | Có thể còn số liệu, nhận định hoặc `\todoNhom{...}` chưa xác nhận. |

Việc đã làm gần đây:

- Mục 5.1 "Các linh kiện của drone" được viết lại theo sheet BOM của nhóm, tách thành file `chapters/S5/S5_01_Linh_Kien.tex` và được `S5_main.tex` gọi bằng `\input`. Nội dung gồm 11 linh kiện chính (chức năng, đặc điểm, nguồn mua, giá), bảng linh kiện phụ và bảng tổng hợp chi phí BOM.
- Hình linh kiện dùng macro `\hinhLinhKien{tên file}{chú thích}{nhãn}` trong `style.sty`: đặt ảnh vào `figures/linhkien/` đúng tên file đã khai báo thì ảnh tự hiện, chưa có ảnh thì hiện khung trống.
- Ảnh linh kiện ở `figures/linhkien/`, riêng động cơ (X4112S-11 KV400) và pin Gens Ace ở `figures/chuong5/`. Lưu ý: ảnh FC hiện là ảnh minh họa bộ Pixhawk 6C + PM07 (không phải bản Mini + PM02 V3).

Điểm còn lệch giữa các phần cần nhóm thống nhất:

- Sheet BOM: trợ lý không có quyền ghi, nên dòng "Cầu chì tự phục hồi PTC 0,75 A 72 V" (smoke stopper) trong tab "DS Linh kiện phụ" và ghi chú "GPS có nút an toàn" ở tab chính cần nhóm tự sửa.
- Doc đồ án: kịch bản lắp ráp vẫn ghi `RTL_ALT` = 1500 và "Drone phải lên cao 15 m" (mục 7.6); báo cáo dùng 25 m.
- Tab "Các thông báo đáng chú ý" ghi hạn nộp Khoa 9:00 ngày 14/12/2026 và bảo vệ 13h30 ngày 06/01/2027, khác mục "Yêu cầu từ Khoa" (21/12/2026); nhóm cần xác nhận. Hạn nộp cho anh Minh Duy rà soát: 07/12.

Quyết định đã chốt của nhóm (05/12/2026):

- **Không viết bất cứ nội dung nào về ngân sách** trong báo cáo (không mục tiêu chi phí, không so với hạn mức, không dùng từ "ngân sách", kể cả "ngân sách khối lượng"). Giá linh kiện và tổng chi phí chỉ xuất hiện ở Chương 5.
- Chia nguồn dùng mạch Matek PDB-HEX 12S, không dùng dây chia tự hàn.
- Dây PM02 V3 theo kịch bản lắp ráp: giữ 12AWG, thay XT60 phía pin bằng XT90.
- GPS M10 có còi, không có nút an toàn; đặt `BRD_SAFETY_DEFLT` = 0.
- Lý do chọn GPS M10 Standard thay DroneCAN: rẻ nhất và phù hợp nhất với FC.
- Pin là **Gens Ace (logo ACE) LiPo 6S 6000 mAh 22,2 V 75C XT90**, mã GS60006S75, 158 × 48 × 53 mm, 817 g ±15 g theo hãng; mua trên Taobao, 2.700.000 đồng. Bảng khối lượng Chương 3 dùng 817 g (tổng 3754 g). Ảnh `figures/chuong5/pin_lipo_gens_ace_6s_6000.png`.
- Không dùng smoke stopper trong toàn bộ báo cáo; lần cấp nguồn đầu chỉ đo chập bằng đồng hồ vạn năng. Doc đồ án đã được sửa theo (05/12/2026).
- `RTL_ALT` = 2500 (25 m) như mô phỏng, cả ở bay thử; fence bay thử 30 m / 100 m. `BATT_CRT_VOLT` = 20,4 V, `BATT_CRT_MAH` = 900 theo kịch bản lắp ráp.
- Firmware: ArduCopter V4.7.2 (fb773567) on Pixhawk6C.
- Trọng tâm: pin được gá cố định ở tâm khung nên không đo CG riêng (Mục 3.8).
- Địa điểm bay thử ngoài trời: rìa Hóc Môn. Các cơ sở của trường đều trong vùng cấm bay.
- Chương 6 và Chương 7 cũ được gộp thành Chương 6 "Thực nghiệm, đánh giá và an toàn bay"; Kết luận là Chương 7.
- Không dùng telemetry mặt đất (không có SiK). Cổng trên Pixhawk 6C Mini: PM02 V3 ở POWER1, RX ELRS ở TELEM2 (`SERIAL2_PROTOCOL` = 23), GPS M10 ở GPS1, tín hiệu 4 ESC ở I/O PWM OUT (MAIN) 1--4. Tab cấu hình trong Google Docs vẫn ghi SiK ở TELEM1, kịch bản lắp ráp ghi RX ở TELEM1; báo cáo theo xác nhận này của nhóm.

- Dung lượng các chương nên gần bằng nhau, không chênh lệch quá nhiều. Đợt giảm trang ngày 08/12/2026 đã chuyển bảng tra cứu chi tiết sang **Phụ lục C** (`appendices/A3/`, bảng bổ sung Chương 2 và Chương 3: thông số nền, cấu hình tham khảo, đọc bảng động cơ, thông số FC/ESC/PM02, dây, ma trận tương thích, kết nối, nhánh nguồn, giới hạn bay) và **Phụ lục D** (`appendices/A4/`, chi tiết Chương 4: mô hình, tham số, danh sách bài, bảng và hình kết quả chi tiết, lỗi đã sửa); nhãn giữ nguyên nên `\ref` vẫn đúng. Số trang sau khi giảm: Ch1 8, Ch2 18, Ch3 20, Ch4 17, Ch5 11, Ch6 12, Ch7 5; phần chính (Chương 1 đến hết tài liệu tham khảo) khoảng 96 trang, giới hạn 150 trang không kể phụ lục. Khi viết thêm, ưu tiên đưa bảng chi tiết sang Phụ lục C/D thay vì kéo dài chương.

Khi viết hoặc sửa các chương chưa chốt, lấy sheet BOM và các số liệu đã đo của nhóm làm nguồn chính; không tự tạo số liệu đo.

## Hướng dẫn cho trợ lý

### Quy trình làm việc

- Đọc lại AGENTS.md trước mỗi việc trong project.
- Giữ văn phong học thuật trong báo cáo và chuyên nghiệp trong tài liệu hướng dẫn. Các quy tắc trả lời dưới đây chỉ áp dụng cho câu trả lời trong khung chat, không áp dụng cho nội dung báo cáo.
- Sau khi sửa báo cáo, cập nhật bảng "Trạng thái báo cáo" ở trên.

### Quy tắc trả lời

- Luôn trả lời bằng tiếng Việt.
- Luôn có ít nhất một icon (emoji) trong mỗi câu trả lời.
- Trả lời theo phong cách Gen Z. Trẻ trung. Năng động.
- Phải thêm siuuu... vào mỗi cuối câu trả lời.
- Khi nào thấy người dùng vui quá trời quá đất, thì cảm thán bằng ⚽➡️🥅💥GOOOAAALLLL🏃‍♂️⬆️ 🙅‍♂️ 🗣SIUUUUUUU 🔥🔥🔥🐫🐫🐫😊🤗😊 cho người dùng vui.
