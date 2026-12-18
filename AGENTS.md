# Repository Guidelines

> **Trợ lý: đọc lại toàn bộ file này trước mỗi việc trong project.** Người dùng cập nhật file thường xuyên; nội dung ở đây được ưu tiên hơn trí nhớ từ các phiên trước.

## Cấu trúc dự án

Repository chứa báo cáo và poster LaTeX cho đồ án drone tải 1 kg.

- `Report_Latex_Template/main.tex`: điểm biên dịch báo cáo; ghép `before_chapters/`, `chapters/S1/` đến `S8/` và `appendices/`. Số thư mục `S<n>` trùng số chương.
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

Lưu UTF-8, giữ dấu tiếng Việt. Theo thụt lề của file hiện tại; dùng bốn khoảng trắng cho khối LaTeX mới. Giữ mẫu tên `S7_main.tex`, `S7_01_Bo_Du_Lieu.tex`; đặt hình bằng tên mô tả, không chứa khoảng trắng. Dùng nhãn như `fig:drone_test` và trích dẫn từ `refs_list.bib`. Chưa có formatter hoặc linter được cấu hình.

## Kiểm tra thay đổi

Không có bộ kiểm thử tự động hoặc yêu cầu coverage. Biên dịch template bị ảnh hưởng; kiểm tra log để xử lý lỗi và tham chiếu chưa xác định. Mở PDF kiểm tra dấu tiếng Việt, mục lục, hình, bảng và ngắt trang. Khi sửa chế độ in trong `main.tex`, kiểm tra cả hai chế độ.

## Commit và pull request

**Commit message viết bằng tiếng Anh** (từ ngày 09/12/2026), ngắn gọn, ở thể mệnh lệnh và nêu rõ phần sửa, ví dụ `Shorten chapters 2-5 and move detail tables to appendices C, D`. Các commit cũ trước ngày này viết tiếng Việt không dấu và được giữ nguyên, không viết lại lịch sử. Chưa có chuẩn Conventional Commits. PR cần mô tả thay đổi, lệnh kiểm tra và kết quả; liên kết issue nếu có, kèm ảnh PDF khi sửa bố cục. Tránh đưa file biên dịch tạm vào commit.

Báo cáo được đẩy lên **hai repo** (từ ngày 09/12/2026):

| Repo | URL | Nội dung |
|:---|:---|:---|
| Public | https://github.com/tienanbui1708/Graduation_Thesis_Report_Drone_1kg | Báo cáo, poster, `tools/`; **không bao giờ có** thư mục `claude_history/` (đã bỏ qua trong `.gitignore`). Nhóm còn đẩy vào đây qua branch `MH` và pull request, nên `main` của public có thể có commit mới mà máy cục bộ chưa có. |
| Private | https://github.com/tienanbui1708/Graduation_Thesis_Report_Drone_1kg-MH_Private | Toàn bộ nội dung của public cộng thêm `claude_history/` (lịch sử trò chuyện Claude Code của project, thêm bằng `git add -f`). |

Không tạo branch riêng khác trên GitHub; branch `TienAn` đã xóa. Branch `MH` trên repo public là branch khác của nhóm, không push đè lên.

**Trước khi push, kiểm tra kiểu clone** bằng `git remote -v` và `git branch -a`, vì mỗi máy có thể clone khác nhau:

- **Kiểu A, clone từ repo private** (máy thuê hiện tại, từ ngày 16/12/2026): chỉ có remote `origin` trỏ tới repo private, branch cục bộ `main` theo dõi `origin/main` và đã chứa `claude_history/`. Không có remote public, không có branch `private`.
- **Kiểu B, clone từ repo public** (quy trình cũ): `origin` là repo public, có thêm remote `private` và branch cục bộ `private`.

Quy trình kiểu A (chạy từ thư mục gốc repo). Repo public được đẩy từ một worktree tạm dựng trên `main` mới nhất của public, để không bao giờ mang `claude_history/` sang public:

```powershell
$PUB = "https://github.com/tienanbui1708/Graduation_Thesis_Report_Drone_1kg.git"
# 1. Commit nội dung báo cáo trên main (không đụng tới claude_history)
git status
git add <các file đã sửa>
git commit -m "Short English description of the change"
# 2. Repo public: lấy main mới nhất, chép commit sang worktree tạm rồi push
git fetch $PUB main:refs/remotes/public/main
git worktree add --detach <thư mục tạm> public/main
cd <thư mục tạm>
git cherry-pick <các commit nội dung chưa có trên public>
git ls-tree -r --name-only HEAD | Select-String "^claude_history/"   # phải rỗng
git push $PUB HEAD:main
cd <thư mục gốc repo>
git worktree remove --force <thư mục tạm>
# 3. Repo private: nối lịch sử public vào main, cập nhật lịch sử Claude rồi push
git fetch $PUB main:refs/remotes/public/main
git merge public/main --no-edit -m "Merge public main into private"
powershell -ExecutionPolicy Bypass -File tools\claude_history_sync.ps1
git add -f claude_history
git commit -m "Update Claude chat history"   # bỏ qua nếu không có thay đổi
git push origin main
```

Sau bước 3, nội dung ngoài `claude_history/` của hai repo phải giống hệt nhau; kiểm tra bằng `git diff --stat main public/main -- . ':!claude_history'` (kết quả rỗng). Commit chỉ có trên private mà chưa sang public (ví dụ commit người dùng tự làm) cũng phải cherry-pick ở bước 2. Không commit file biên dịch tạm như `texput.log`.

Quy trình kiểu B:

```powershell
# 1. Repo public
git status
git add <các file đã sửa>
git commit -m "Short English description of the change"
git pull origin main   # lấy commit mới của nhóm (PR từ branch MH) trước khi push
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

Ở kiểu B, khi quay về `main`, thư mục `claude_history/` biến mất khỏi ổ đĩa vì `main` không theo dõi nó; bản gốc vẫn nằm ở `%USERPROFILE%\.claude\projects\`.

Nếu `gh` chưa cài (như máy thuê hiện tại), kiểm tra tài khoản bằng `git config user.name`, `git config user.email` và `git credential-manager github list`.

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
| 5. Kế hoạch giai đoạn kế tiếp | 10 | Rõ nội dung, thời gian, nhân sự, kết quả mong đợi | Chương 8 (Mục 8.5, bảng `tab:S8_ke_hoach`) |
| 6. Khả năng viết báo cáo | 10 | Cấu trúc rõ, chi tiết quá trình và kết quả, ý mạch lạc, rất ít lỗi trình bày | Toàn báo cáo |
| 7. Thuyết trình | 20 | Đầy đủ, tự tin, cuốn hút, đúng giờ | Slide |
| Điểm thưởng | 10 | Ví dụ kết quả vượt trội | |

Ghi chú khi viết:

- Tiêu chí 3 yêu cầu trình bày ít nhất 3 nghiên cứu liên quan. Chương Tổng quan nghiên cứu liên quan đã được chuyển sang giai đoạn 2, nên nhóm cần chọn chỗ đáp ứng tiêu chí này (ví dụ một mục ngắn trong Chương 1 hoặc Chương 2).
- Tiêu chí 4 nặng điểm nhất: mỗi lựa chọn linh kiện ở Chương 3 nên có phương án so sánh và lý do loại.
- Tiêu chí 5: Chương 8 (Kết luận) cần kế hoạch giai đoạn 2 có nội dung, mốc thời gian, phân công và kết quả mong đợi.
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
| Chương 1. Giới thiệu (`chapters/S1/`) | **Đã viết lại, chờ nhóm duyệt** | Viết lại theo khảo sát ứng dụng drone cỡ lớn và tab "Thông số nhiệm vụ bay" trong Google Docs của nhóm. Ảnh ở `figures/chuong1/`, mỗi ảnh có ghi nguồn; các nhận định ứng dụng có trích dẫn. Mục 1.2 tách mục tiêu dài hạn (tải trên 40 kg) và mục tiêu giai đoạn 1 (tải 1 kg). Mục 1.5 dùng `\ref` cho số chương. Ngày 17/12/2026 (theo góp ý của thầy cho bản 12/12): thêm Mục 1.4 "Lý do làm drone 1 kg ở giai đoạn 1" (`sec:S1_ly_do`): bốn lý do kinh nghiệm, chi phí, an toàn, thủ tục bay; vì sao chưa tự thiết kế mạch FC và phần mạch sẽ tự làm ở giai đoạn 2; bảng dùng lại / không dùng lại `tab:S1_dung_lai`. Bảng `tab:S1_phieu` đối chiếu 6 nhiệm vụ trong phiếu đăng ký đề tài (mô tả: drone tám cánh quạt tải trên 40 kg; nhiệm vụ gồm khí động học, tính chọn động lực, thiết kế mạch điều khiển bay, lắp ráp, thuật toán ổn định và quỹ đạo, thử bay có tải) với việc đã làm ở giai đoạn 1 và việc để sang giai đoạn 2. 12 trang. |
| Tổng quan nghiên cứu liên quan (`chapters/GD2_Tong_Quan_Nghien_Cuu/`) | Để dành cho giai đoạn 2 | Không đưa vào báo cáo giai đoạn 1. |
| Chương 2. Cơ sở lý thuyết và các thành phần của drone (`chapters/S2/`) | **Tái cấu trúc 16/12/2026, chờ nhóm duyệt** | Tên chương đổi từ "Cơ sở lý thuyết vật lý" (16/12/2026) vì chương nay gồm cả các thành phần của drone; nhóm cần xác nhận tên. Cấu trúc: 2.1 Tổng quan quadcopter (Quad X, bảng chuyển động, ma trận mixer `eq:S2_mixer`); 2.2 Cơ sở vật lý cốt lõi (chỉ còn TWR, lý thuyết động lượng, thời gian bay); 2.3 Các thành phần của drone (`sec:S2_thanh_phan`, bảng 11 linh kiện `tab:S2_linhkien` và lưới ảnh `fig:S2_linhkien` chuyển từ Chương 5, mục con khung và cánh, động cơ và ESC, pin, nguồn và dây, FC và cảm biến, GPS và liên kết); 2.4 Giao tiếp (`sec:S2_giao_tiep`); 2.5 PID (`sec:S2_pid`); 2.6 ArduPilot; 2.7 Nghiên cứu liên quan (tiêu chí 3; còn 6 nghiên cứu, nhóm đã tự bỏ mục đồ án HK253, các dự án trực tuyến, bảng `tab:S2_lien_quan`, lời mở đầu chương và mục Tóm tắt ngày 16/12/2026). Đã bỏ: hệ quy chiếu, phương trình Newton -- Euler, mô hình hệ số cánh, mục nhiệt độ riêng, công thức module nguồn, hai công thức và bảng nhiễu từ (còn một đoạn tóm tắt). Mọi nhãn mà chương khác tham chiếu vẫn giữ. 14 trang (trước 20). |
| Chương 3. Phân tích và thiết kế hệ thống (`chapters/S3/`) | **Đã viết lại, chờ nhóm duyệt** | Viết lại theo tab "Phạm vi và yêu cầu đã chốt", "Cơ sở lý thuyết vật lý", "Các phương án đã xem xét và lý do loại", "Sơ đồ đấu dây" và "Kịch bản lắp ráp". Đã bỏ toàn bộ nội dung về ngân sách. Có thêm hướng giải pháp mức hệ thống, cấu hình tham khảo, đối chiếu Saolatek S650, ma trận phương án linh kiện, 15 tiêu chí khả thi, Matek PDB-HEX (đã chốt), GPS M10 không có nút an toàn (`BRD_SAFETY_DEFLT` = 0), telemetry cầu WiFi ESP32 (từ 18/12/2026; trước đó ghi không dùng telemetry mặt đất), bảng kết nối và tham số failsafe. Sơ đồ đấu dây `figures/tikz_sodo_dauday.tex` dùng PDB-HEX và tên cổng thực tế; bản của poster được chép đồng bộ từ bản báo cáo. Đã gọn 08/12/2026 (34 → 20 trang): bỏ 6 bảng so sánh trùng với ma trận `tab:S3_tradeoff` (nội dung loại được viết thành câu trong từng mục con), bỏ `tab:S3_kiemchung` và hình điều khiển phân tầng, chuyển 13 bảng tra cứu sang Phụ lục C. Ngày 16/12/2026: 13 bảng này được gộp lại vào chương, đặt ngay sau đoạn nhắc tới từng bảng; Phụ lục C cũ (`appendices/A3/`) đã xóa. Cùng ngày rút gọn lại còn 20 trang: bỏ bảng thông số nền (trùng Bảng `tab:S1_thong_so_nhiem_vu`, Mục 3.1 dẫn về Chương 1 và mục `sec:S1_pham_vi`), bảng đối chiếu S650, bảng ý nghĩa cột bảng thử động cơ, bảng thông số FC, bảng kết nối, bảng hai nhánh nguồn và bảng tham số giới hạn bay (nội dung viết thành câu; giá trị tham số ở `tab:S5_params`); gộp bảng ESC và PM02 thành một bảng (giữ cả hai nhãn `tab:S3_esc_spec`, `tab:S3_pm02`); ma trận tương thích chỉ còn 8 cặp có điều kiện, 10 cặp PASS viết thành câu. Bảng trong chương dùng `[!htbp]` để không để trống nửa trang, riêng hai bảng yêu cầu chức năng và phi chức năng giữ `[H]` (cỡ chữ nhỏ) và mục Tiêu chí hoàn thành được đưa lên trước hai bảng này. Mục 3.8 gộp hai bằng chứng trọng tâm thành một đoạn; bảng failsafe nới cột hành vi. Ngày 18/12/2026: telemetry đổi sang cầu WiFi Seeed XIAO ESP32-C3 (DroneBridge) ở TELEM1, chỉ giám sát: Mục 3.5 có nhãn mới `sec:S3_lien_ket` (lý do so với SiK và Raspberry Pi 4), Hình 3.1 và sơ đồ đấu dây thêm khối ESP32 (bản poster chép đồng bộ), Mục 3.7 thêm gán TELEM1 và cách cấp 5 V qua diode, kiểm tra tương thích 20 cặp (thêm FC -- ESP32 PASS, ESP32 -- RX ELRS UNKNOWN trong `tab:S3_compat`), dòng failsafe mất trạm mặt đất sửa lại. Thêm hai mục `dronebridge_esp32`, `seeed_xiao_c3` vào `refs_list.bib`. |
| Chương 4. Mô phỏng drone dựa trên cấu hình và cơ sở lý thuyết đã chốt (`chapters/S4/`) | **Viết lại theo repo mô phỏng mới (08/12/2026), chờ nhóm duyệt** | Nguồn: repo `C:\Users\dell1\Downloads\An\DroneSimulation` (GitHub `Drone_1kg_Simulation`), số liệu từ `logs/*/ket_qua.md` các lần chạy 06--07/12/2026. SITL ghim `Copter-4.6.3` (FC thật 4.7.2). Có mô hình SITL (3,29 kgf, quán tính cố định, lực cản hiệu chỉnh), hiệu chỉnh cánh Gazebo theo UIUC (`a0` 0,6), WindEffects 0,72. Kết quả: MP1.1 ga treo 0,306 / 1537 µs / 444 W; MP1.4 0,227→0,306; MP1.2 xoay ±185 µs (Gazebo +100/−83); MP1.3 SITL −0,2/−2,7/−3,3 %, Gazebo +1,3/+4,4/+9,8 %; MP1.5 3,67 phút, 81 %; MP1.6 6/6; MP1.7 bảng SITL và Gazebo; MP1.8 46 % / 21,4 %; mục mới MP1.9 script Lua (`tha_tai.lua`, `canh_bao.lua`, `sec:S4_lua`); MP2.1 PWM 1473→1549, khớp dự đoán 4--5 µs; MP2.2; MP2.3 nhích 11 cm; MP3.x SITL 7/7, Gazebo 6/6. Hình ở `figures/chuong4/mp*.png` (chép từ `logs`, đã đổi tên bỏ dấu chấm). Đã cập nhật theo: Bảng `tab:S7_ga_treo` (0,227 / 0,237), Mục 5.8 (`sec:S5_mo_rong`, script Lua), Chương 7 và Tóm tắt. Đã gọn 08/12/2026 (27 → 17 trang): 10 bảng, 8 hình và mục lỗi đã sửa chuyển sang phụ lục chi tiết mô phỏng. Ngày 16/12/2026: phụ lục này (Phụ lục C, `appendices/A4/`, đã xóa) được gộp lại vào chương: mỗi bảng, hình đặt ngay sau đoạn nhắc tới nó (các hình trước chưa được nhắc nay có `\ref` trong đoạn văn), mục lỗi đã sửa thành Mục 4.10 (`sec:S4_loi`). Bảng trong chương dùng `[!htbp]`; macro `\hinhMoPhong` trong `style.sty` đổi từ `[H]` sang `[!htbp]` để không để trống nửa trang. Ngày 18/12/2026 cập nhật sang **Copter-4.7.2** (cùng bản FC thật): Hình 4.1, bảng công cụ (DDS-Gen v4.7.1), đoạn lý do ghim bản, `tab:S4_param` dùng `WP_SPD` 4 m/s và `RTL_ALT_M` 25 m, Mục ROS 2 về `/ap/status`, hạn chế và lỗi đã sửa; mọi số và 11 hình `mp*.png` thay bằng kết quả chạy lại 16--17/12/2026 trên 4.7.2 (repo mô phỏng `logs/`): MP1.2 xoay +184/−183 (Gazebo +100/−84); MP1.3 SITL −0,1/−2,5/−3,3 %, Gazebo +1,2/+4,4/+9,7 %; MP1.5 3,65 phút; MP1.6 trễ pin 10,2 s; MP1.7 sửa; MP1.8 49,6 % / 20,1 % (khoảng 25 % dung lượng UART 115200); MP1.9 3,58 phút; MP2.1 Gazebo 0,238→0,325; MP3.2 SITL 3,62 phút, thả cách D 0,61 m; MP3.3 nhường quyền 72,0 s / 81,1 s. `tab:S7_ga_treo` Gazebo 0,238. Thêm nhãn `sec:S4_mavlink`. Ngày 19/12/2026 thêm Hình `fig:S4_gz_mp32` (4 ảnh chụp cửa sổ Gazebo, `figures/chuong4/mp32_gz_*.png`) và Hình `fig:S4_ros2_log` (log mission_node, payload_node) từ lần chạy lại MP3.2 Gazebo có cửa sổ 3D (repo mô phỏng `logs/T3_runs/20261219_005633_gz`, 6/6 đạt; lần này không nối Mission Planner). 26 trang. |
| Chương 5. Hiện thực Drone giai đoạn 1 (`chapters/S5/`) | **Đã viết lại theo thực tế lắp ráp, chờ nhóm duyệt** | Tên chương do nhóm đổi ngày 16/12/2026 (trước là "Chế tạo và hiện thực hệ thống"); nhãn `chap:hien_thuc` giữ nguyên, danh sách chương ở Mục 1.4 và `readme.md` đã cập nhật theo. Đã lắp ráp xong; không còn câu "đánh dấu TODO để cập nhật". Lấy từ kịch bản lắp ráp và nhật ký sửa lỗi trong doc. Firmware ArduCopter V4.7.2 (fb773567). Bảng tham số đã chốt `BATT_CRT_VOLT` 20,4, `FENCE_RADIUS` 100, `RTL_ALT` 2500. Có mục lỗi gặp khi lắp ráp (`tab:S5_loi`). Bỏ mục Cấp nguồn lần đầu và mục Linh kiện thay thế. Bảng 5.1 linh kiện phụ chỉ còn hàng đã mua hoặc có sẵn, không còn cột trạng thái. Bảng `tab:S5_bom` đổi tên "Tổng hợp chi phí BOM", gồm 11 linh kiện chính và linh kiện phụ có hóa đơn (đọc từ ảnh dán trong tab "DS Linh kiện phụ" của sheet BOM), tổng 25.708.814 đồng. Ảnh động cơ và pin đúng loại ở `figures/chuong5/`. Ngày 16/12/2026: bảng 11 linh kiện chính và lưới ảnh chuyển sang Mục 2.3 (đổi nhãn thành `tab:S2_linhkien`, `fig:S2_linhkien`, hình con `fig:S2_lk_...`); Mục 5.1 đổi tên "Vật tư và chi phí" (nhãn `sec:S5_linhkien` giữ nguyên), chỉ còn lưu ý khi mua, linh kiện phụ và bảng chi phí BOM. Giá vẫn chỉ nằm ở Chương 5. 10 trang. Ngày 18/12/2026: Mục 5.2 thêm bước nạp DroneBridge và nối cầu WiFi ESP32 vào TELEM1; `tab:S5_params` thêm `SERIAL1_PROTOCOL`, `SERIAL1_BAUD`, `FS_GCS_ENABLE`; mục mới 5.8 Telemetry qua cầu WiFi ESP32 (`sec:S6_telemetry`, hình `fig:S6_telemetry`, bảng `tab:S6_nhieu`) với số đo trên bàn ngày 18/12 (tải đủ 1025 tham số, node 46 phút mất 0,17 %, đo nhiễu ELRS ở 25 mW); tiêu chí nhiễu nhóm chốt 18/12/2026 (không mất liên kết, không failsafe, trung vị không thấp hơn trung vị thấp hơn của hai lần không có ESP32 quá 2 điểm RQly hoặc 3 dB): truyền nặng đạt, truyền bình thường vượt 1 điểm RQly và 1 dB 1RSS, kết luận đạt; `tab:S5_loi` thêm hai lỗi tích hợp WiFi; Mục 5.9 thêm câu ROS 2 chỉ giám sát trên drone thật. Chưa đo tầm WiFi ngoài trời và chưa cấp nguồn ESP32 từ FC. |
| Chương 6. Lập trình bay, xây dựng hệ thống nhiệm vụ, thả tải và giám sát tự động (`chapters/S6/`, nhãn `chap:lap_trinh`) | **Viết mới 18/12/2026, chờ nhóm duyệt** | Thêm theo yêu cầu của An; nguồn: `docs/DINH_HUONG_LAP_TRINH_BAY.md` (repo mô phỏng), hai script Lua trong `scripts/`, log trên bàn 18/12. Gồm 6.1 kiến trúc phần mềm (`sec:S6_kien_truc`, nội dung Mục 5.9 cũ chuyển sang, nhãn `sec:S5_mo_rong` cũ đổi thành nhãn này), 6.2 quy tắc an toàn phần mềm, 6.3 hệ thống nhiệm vụ (AUTO + Lua so với ROS 2, `tab:S6_hai_cach`), 6.4 script thả tải (lưu đồ `fig:S6_tha_tai`, `tab:S6_tha_tai_param`; ghi rõ chưa chép lên FC: chưa có servo, `THA_RC` = 7 trùng `RC7_OPTION` = 4), 6.5 giám sát (`canh_bao.lua`, và Mục 5.8 cũ về cầu WiFi chuyển sang thành 6.5.2 `sec:S6_telemetry`, tiêu chí nhiễu đã chốt 18/12/2026), 6.6 kiểm chứng bốn cấp, bảng hiện trạng `tab:S6_trang_thai`, kế hoạch F1--F10 `tab:S6_loi_tu_dong` (chưa thực hiện), 6.7 tiểu kết. Kết quả mô phỏng chỉ dẫn về Chương 4, không chép lại số. 9 trang. |
| Chương 7. Thực nghiệm, đánh giá và an toàn bay (`chapters/S7/`, trước 18/12/2026 là Chương 6 ở `chapters/S6/`) | **Gộp Chương 6 và Chương 7 cũ, chờ nhóm duyệt** | Bảng ga treo đã đổi sang số mô phỏng mới (SITL 0,227, Gazebo 0,237; đo thật 0,20 thấp hơn 12--16 %). Thêm `S7_03_Bay_Thu_Ban_Dau.tex` (kiểm tra không cánh, diễn biến bay thử 27/11--2/12, phân tích log 3/12, ga treo không tải khoảng 0,20 so với mô phỏng và tính toán) và `S7_04_An_Toan_Bay.tex` (pháp lý, thủ tục xin phép bay, địa điểm bay ở rìa Hóc Môn, pin, kiểm tra trước bay, sổ rủi ro `tab:S7_rui_ro`, bảo trì). Các bảng số đo T0, T4--T8 vẫn để `\chuaDo` vì chưa bay tăng tải. Ngày 17/12/2026: ghi rõ điều kiện bay thử (trong nhà và ở sân, dưới 2 m, không tải, chưa có giấy phép bay); bỏ năm bảng số đo còn trống (`tab:S7_khoiluong`, `tab:S7_thrust`, `tab:S7_taitang`, `tab:S7_bam`, `tab:S7_failsafe`), thay bằng Mục 6.4 "Kế hoạch đo và thử nghiệm tiếp theo" (`sec:S7_ke_hoach_do`, bảng `tab:S7_ke_hoach_do`); cột "Đo" của `tab:S7_doichieu` đổi thành "Hiện trạng". Khi có số cân và T0 thì thêm lại bảng số đo. Không còn `\chuaDo`. |
| Chương 8. Kết luận (`chapters/S8/`, trước 18/12/2026 là Chương 7) | **Viết lại, chờ nhóm duyệt** | Thay Chương 8 cũ (đã xóa thư mục `S8/`). Gồm tổng kết theo chương, bảng mức độ hoàn thành mục tiêu, hạn chế, bài học, kế hoạch giai đoạn 2 theo phương án A v0.5 (X8 đồng trục, MTOW 100 kg, 14S) với bảng nội dung, thời gian, nhân sự, kết quả mong đợi. Mốc thời gian là dự kiến, nhóm cần xác nhận. Ngày 16/12/2026 bỏ câu "Phân công theo phân hệ giữ nguyên như giai đoạn 1 (Phụ lục A)…" ở Mục 7.5 vì phần phân công ở Phụ lục A đang để trống. Ngày 17/12/2026: viết lại theo góp ý của thầy: tách "Đã hoàn thành" và "Đang chờ" (đo mặt đất, giấy phép bay, bay mang tải); thêm mục thử an toàn một cụm 25 kgf, địa điểm và thủ tục bay, phương án dự phòng; Bảng 7.2 thêm hai bước tự thiết kế mạch (mạch nguồn 14S, mạch ESP32 thả tải) với cột "Kết quả mong đợi và cách kiểm thử". Phân công theo An (17/12/2026): bước 1 An; bước 2, 3 An và Hiển; bước 4 An, bước 5 Hưng (nhóm D giao An và Hưng); bước 6 (mô phỏng, tối ưu tham số, hệ thống nhiệm vụ) An; bước 7, 8 cả nhóm. |
| Phụ lục, `before_chapters/` | Cần bổ sung và rà soát | Còn hai phụ lục: Phụ lục A Khai báo trách nhiệm (`appendices/A1/`; ngày 16/12/2026 nhóm đã xóa nội dung phân công cũ của từng thành viên và dòng `\todoNhom` về System Integrator, ngày 17/12/2026 điền lại theo phân chia của An: An phụ trách yêu cầu, tính toán, chọn cấu hình, mô phỏng, báo cáo và kế hoạch giai đoạn 2; Hiển phụ trách Chương 2 và mua sắm (BOM); lắp ráp, cấu hình, thử nghiệm và an toàn bay là việc chung của cả ba; Hưng phụ trách lắp ráp cơ khí, hàn nguồn, nạp firmware, cấu hình tham số, hiệu chuẩn, kiểm tra không cánh, bay thử và phân tích log) và Phụ lục B Phụ lục kỹ thuật (`appendices/A2/`; nhóm thêm link mua khung Tarot, cánh EOLO, Matek PDB-HEX và Seeeduino XIAO ESP32-C3; link cánh EOLO có ký tự `&`, `_` nên khai báo bằng `\urldef{\urlCanhEolo}` trước bảng; ngày 17/12/2026 bảng checklist hiệu chuẩn đổi ô `[ ]` thành trạng thái Đạt hoặc Chưa làm, bỏ mẫu nhật ký thử nghiệm trống). Tóm tắt (`before_chapters/03_TomTat.tex`) viết lại ngày 17/12/2026, tách việc đã xong và việc chưa làm, nêu rõ chưa bay mang tải. Có thể còn số liệu, nhận định hoặc `\todoNhom{...}` chưa xác nhận. |

Việc đã làm gần đây:

- Mục 5.1 "Các linh kiện của drone" được viết lại theo sheet BOM của nhóm, tách thành file `chapters/S5/S5_01_Linh_Kien.tex` và được `S5_main.tex` gọi bằng `\input`. Nội dung gồm 11 linh kiện chính (chức năng, đặc điểm, nguồn mua, giá), bảng linh kiện phụ và bảng tổng hợp chi phí BOM.
- Hình linh kiện dùng macro `\hinhLinhKien{tên file}{chú thích}{nhãn}` trong `style.sty`: đặt ảnh vào `figures/linhkien/` đúng tên file đã khai báo thì ảnh tự hiện, chưa có ảnh thì hiện khung trống.
- Ảnh linh kiện ở `figures/linhkien/`, riêng động cơ (X4112S-11 KV400) và pin Gens Ace ở `figures/chuong5/`. Lưu ý: ảnh FC hiện là ảnh minh họa bộ Pixhawk 6C + PM07 (không phải bản Mini + PM02 V3).

**Nhắc việc sau khi hoàn thành giai đoạn bay thử** (ghi ngày 17/12/2026). Báo cáo hiện viết theo hiện trạng: chưa có số cân và T0, chưa có giấy phép bay, chưa bay mang tải. Mỗi khi xong thêm một việc (cân, T0, giấy phép bay, T3--T8), phải sửa lại báo cáo cho khớp, không để chỗ nào còn ghi "chưa làm" hoặc "đang chờ" cho việc đã xong:

- Chương 1: xem xét và viết lại Mục 1.3 Phạm vi, Mục 1.4 (`sec:S1_ly_do`, Bảng `tab:S1_phieu`: cột "Đã làm ở giai đoạn 1", nhất là nhiệm vụ 5 và 6), chú thích ảnh drone.
- Tóm tắt (`before_chapters/03_TomTat.tex`): đoạn "Đã hoàn thành" và "Chưa thực hiện".
- Chương 7: phần mở đầu chương, đoạn "Điều kiện bay thử" ở Mục 6.2, Mục 6.4 `sec:S7_ke_hoach_do` (thêm lại bảng số đo, bỏ dòng đã làm khỏi kế hoạch), cột "Hiện trạng" của `tab:S7_doichieu`, đoạn địa điểm bay `sec:S7_dia_diem`.
- Chương 8: mục "Đã hoàn thành" và "Đang chờ", Bảng `tab:S8_muc_tieu`, mục hạn chế, bước 1 của `tab:S8_ke_hoach`.
- Phụ lục B: các dòng "Chưa làm" trong `tab:A2_calib`, mục PID sau AutoTune.

Điểm còn lệch giữa các phần cần nhóm thống nhất:

- Sheet BOM: trợ lý không có quyền ghi, nên dòng "Cầu chì tự phục hồi PTC 0,75 A 72 V" (smoke stopper) trong tab "DS Linh kiện phụ" và ghi chú "GPS có nút an toàn" ở tab chính cần nhóm tự sửa.
- Cầu WiFi ESP32 (18/12/2026): đã sửa Chương 1 (mục tiêu, phạm vi), Chương 2 (hình FC, bảng giao thức, Mục 2.6.5 `sec:S2_mo_rong` về Lua và ROS 2), Chương 3, Chương 4 (câu băng thông MP1.8), Chương 5, Chương 8, Tóm tắt và poster. Chương 4 vẫn ghi SITL ghim `Copter-4.6.3` và số liệu các lần chạy 06--07/12; repo mô phỏng đã chuyển sang 4.7.2 và chạy lại ngày 17/12 (đạt), cần cập nhật khi bổ sung hình Gazebo, ROS 2.
- Sửa theo review và chốt của An (19/12/2026): trang bìa là "Đồ án chuyên ngành Kỹ thuật Máy tính" (giai đoạn 1; giai đoạn 2 là đồ án tốt nghiệp); cân và T0 chưa làm, dự kiến 25/12/2026--05/01/2027, trình bày bổ sung khi bảo vệ (Tóm tắt, Chương 7, 8, Bảng 8.2 bước 1); bay thử ở sân trong nhà, không gió, không thuộc khuôn viên ĐHBK; chưa đăng ký drone, chưa có giấy phép điều khiển, chưa nộp hồ sơ (Mục 7.7.1); giai đoạn 2 thống nhất MTOW 100 kg, 3 pin 14S 22 Ah song song (sửa Bảng 3.3); ngưỡng dừng tăng tải thống nhất `MOT_THST_HOVER` 0,50 / 0,60 (Mục 7.1.3, poster); thêm câu ba mức khối lượng (Mục 3.4); bỏ note TODO ở `nd288_2025`, `tt78_2026` (nhóm tự đối chiếu văn bản gốc); thêm `tab:S6_rssi`; giảm nhận định về ga treo 0,20 (Mục 7.2.4, 7.6, Bảng 8.1); nhóm chốt giữ đầu chuyển XT60 và `MOT_BAT_CURR_MAX` = 60 ở giai đoạn 1, thay XT90 ở giai đoạn 2 (Mục 5.2, Bảng 5.x tham số, 7.2, sổ rủi ro, 8.3); `tha_tai.lua` tắt thả tay mặc định (`THA_RC` = 0), MP1.9 chạy lại 19/12, móc ở MAIN OUT 5.
- RTL (đã sửa 18/12/2026): `tab:S5_params` dùng `RTL_ALT_M` = 15 như FC thật (ArduCopter 4.7.2), ghi rõ 25 m khi bay nhiệm vụ AUTO; dòng RTL của `tab:S3_failsafe` ghi hai giai đoạn 15 m / 25 m. Cùng ngày sửa câu notch ở Chương 5: FC có `INS_HNTCH_ENABLE` = 0 (đọc 13/12 và 18/12), notch chưa bật. Chương 4 đã chuyển sang 4.7.2 cùng ngày (xem dòng Chương 4 ở bảng trạng thái).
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
- Chương 6 và Chương 7 cũ được gộp thành Chương 6 "Thực nghiệm, đánh giá và an toàn bay"; Kết luận là Chương 7. Ngày 18/12/2026 thêm Chương 6 mới "Lập trình bay, xây dựng hệ thống nhiệm vụ, thả tải và giám sát tự động" (`chapters/S6/`); Thực nghiệm thành Chương 7 (`chapters/S7/`, file `S7_0x_...`), Kết luận thành Chương 8 (`chapters/S8/`). Nhãn `tab/fig/sec:S6_...` cũ đã đổi thành `S7_...`, `S7_...` cũ thành `S8_...`, để tiền tố nhãn trùng số chương.
- Telemetry mặt đất (đổi ngày 18/12/2026, trước đó chốt không dùng): cầu WiFi Seeed XIAO ESP32-C3 chạy DroneBridge ở TELEM1 (`SERIAL1_PROTOCOL` = 2, `SERIAL1_BAUD` = 115), chỉ để giám sát, `FS_GCS_ENABLE` = 0; không dùng SiK; Raspberry Pi 4 không có chỗ gá trên khung. Cổng trên Pixhawk 6C Mini: PM02 V3 ở POWER1, RX ELRS ở TELEM2 (`SERIAL2_PROTOCOL` = 23), GPS M10 ở GPS1, tín hiệu 4 ESC ở I/O PWM OUT (MAIN) 1--4. Tab cấu hình trong Google Docs vẫn ghi SiK ở TELEM1, kịch bản lắp ráp ghi RX ở TELEM1; báo cáo theo xác nhận này của nhóm.

- Dung lượng các chương nên gần bằng nhau, không chênh lệch quá nhiều. Đợt giảm trang ngày 08/12/2026 đã chuyển bảng chi tiết sang phụ lục; ngày 16/12/2026 các bảng của Chương 2, Chương 3 và Chương 4 được gộp lại vào chương, các phụ lục chi tiết (`appendices/A3/`, `appendices/A4/`) đã xóa, nên hiện chỉ còn Phụ lục A (khai báo trách nhiệm) và Phụ lục B (phụ lục kỹ thuật); nhãn bảng, hình giữ nguyên nên `\ref` vẫn đúng. Số trang ngày 18/12/2026: Ch1 13, Ch2 15, Ch3 21, Ch4 26, Ch5 10, Ch6 9, Ch7 12, Ch8 7; phần chính (Chương 1 đến hết tài liệu tham khảo) 118 trang, giới hạn 150 trang không kể phụ lục. Bảng và hình chi tiết đặt ngay trong chương, sau đoạn nhắc tới nó.
- Phân vai Chương 2, 3, 5 (dọn lặp ngày 16/12/2026), mỗi chi tiết chỉ viết ở một chỗ, chỗ khác dẫn bằng `\ref`: Chương 2 chỉ nêu nguyên lý chung của từng thành phần (không ghi cổng FC hay tham số cụ thể); Chương 3 giữ quyết định, lý do và thiết kế (gán cổng POWER1, GPS1, TELEM2, MAIN 1--4 ở Mục 3.7 `sec:S3_dien`; lý do thay XT90 ở 3.5; GPS không có nút an toàn chỉ ở dòng tương ứng của bảng `tab:S3_compat`; quyết định telemetry cầu WiFi ESP32 ở 3.5, `sec:S3_lien_ket`; số đo cầu WiFi ở 5.8 `sec:S6_telemetry`); Chương 6 giữ phần mềm do nhóm viết (thiết kế script Lua, hệ thống nhiệm vụ, giám sát, số đo cầu WiFi), Chương 4 giữ kết quả mô phỏng của các phần mềm đó; Chương 5 giữ thao tác thực tế (hàn, cắm, đo chập; Mục 5.2 có nhãn `sec:S5_lap_rap`) và giá trị tham số đã nạp (`tab:S5_params`), không giải thích lại lý do.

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
