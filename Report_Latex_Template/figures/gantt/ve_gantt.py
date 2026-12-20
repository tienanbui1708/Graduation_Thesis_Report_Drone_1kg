"""Vẽ biểu đồ Gantt giai đoạn 1 (tiến độ thực tế) và giai đoạn 2 (dự kiến).

Chạy: python ve_gantt.py  ->  gantt_gd1.pdf, gantt_gd1_chi_tiet.pdf, gantt_gd2.pdf cùng thư mục.
Sửa ngày hoặc người phụ trách trong hai bảng GD1, GD2 rồi chạy lại.
"""
from datetime import date, timedelta
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle

plt.rcParams.update({"font.family": "Times New Roman", "font.size": 9, "pdf.fonttype": 42})

OUT = Path(__file__).resolve().parent
MAU = {"A": "#c0392b", "Hi": "#2e5fa8", "Hu": "#2f8a4c", "N": "#b8732f"}
TEN = {"A": "An", "Hi": "Hiển", "Hu": "Hưng", "N": "Cả nhóm"}

# (hạng mục, bắt đầu, kết thúc, người phụ trách, dự kiến?)
GD1 = [
    ("Viết báo cáo, poster", date(2026, 10, 14), date(2026, 12, 21), ["N"], False),
    ("Nghiên cứu lý thuyết vật lý", date(2026, 10, 15), date(2026, 10, 25), ["Hi"], False),
    ("Tính toán, chốt cấu hình", date(2026, 10, 15), date(2026, 10, 18), ["A"], False),
    ("Mô phỏng SITL, Gazebo, ROS 2", date(2026, 11, 5), date(2026, 12, 19), ["A"], False),
    ("Đặt và nhận linh kiện", date(2026, 11, 7), date(2026, 11, 27), ["Hi", "Hu"], False),
    ("Lắp ráp cơ khí, hàn và đấu dây", date(2026, 11, 19), date(2026, 12, 4), ["N"], False),
    ("Cấu hình, hiệu chuẩn, kiểm tra không cánh", date(2026, 11, 20), date(2026, 12, 2), ["N"], False),
    ("Lập trình bay, cầu WiFi ESP32", date(2026, 12, 15), date(2026, 12, 19), ["N"], False),
    ("Cân drone, đo lực đẩy một động cơ", date(2026, 12, 25), date(2027, 1, 5), ["N"], True),
]
MOC1 = [
    (date(2026, 9, 7), "Bắt đầu\n07/09"),
    (date(2026, 10, 18), "Chốt cấu hình\n18/10"),
    (date(2026, 12, 21), "Nộp báo cáo\n21/12"),
    (date(2027, 1, 6), "Bảo vệ\n06/01"),
]

# Chi tiết 05/11-21/12: (hàng trong GD1, ngày, mô tả). Ngày lấy từ Chương 4-7 và ảnh chụp.
SU_KIEN = [
    ("Đặt và nhận linh kiện", date(2026, 11, 12), "Ráp thử khung Tarot 650"),
    ("Đặt và nhận linh kiện", date(2026, 11, 14), "Nhận FC, PM02 V3, GPS M10"),
    ("Đặt và nhận linh kiện", date(2026, 11, 19), "Nhận động cơ, pin, máy thu, sạc, cánh"),
    ("Cấu hình, hiệu chuẩn, kiểm tra không cánh", date(2026, 11, 20), "Nối thử FC, GPS, máy thu trên bàn"),
    ("Lắp ráp cơ khí, hàn và đấu dây", date(2026, 11, 21), "Gá động cơ lên tấm gá"),
    ("Cấu hình, hiệu chuẩn, kiểm tra không cánh", date(2026, 11, 26), "Hiệu chuẩn FC, ELRS; test động cơ"),
    ("Lắp ráp cơ khí, hàn và đấu dây", date(2026, 11, 27), "Hàn ESC vào PDB"),
    ("Cấu hình, hiệu chuẩn, kiểm tra không cánh", date(2026, 11, 27), "Đủ 4 động cơ; failsafe mất sóng đạt"),
    ("Lắp ráp cơ khí, hàn và đấu dây", date(2026, 11, 30), "Gắn FC lên khung"),
    ("Cấu hình, hiệu chuẩn, kiểm tra không cánh", date(2026, 12, 2), "Hiệu chuẩn dải ga 4 ESC đạt"),
    ("Lắp ráp cơ khí, hàn và đấu dây", date(2026, 12, 4), "Lắp cột GPS"),
    ("Mô phỏng SITL, Gazebo, ROS 2", date(2026, 12, 7), "Chạy ba tầng mô phỏng (06–07/12)"),
    ("Mô phỏng SITL, Gazebo, ROS 2", date(2026, 12, 17), "Chuyển sang SITL 4.7.2, chạy lại (16–17/12)"),
    ("Lập trình bay, cầu WiFi ESP32", date(2026, 12, 18), "Cầu WiFi: B2, B3 đạt"),
    ("Lập trình bay, cầu WiFi ESP32", date(2026, 12, 19), "tha_tai.lua đạt trên SITL 4.7.2"),
    ("Mô phỏng SITL, Gazebo, ROS 2", date(2026, 12, 19), "Chạy lại MP3.2 trên Gazebo"),
]

# Theo Bảng kế hoạch giai đoạn 2 (Chương 8): (bước, tuần bắt đầu, tuần kết thúc, người)
GD2 = [
    ("1  Hoàn tất giai đoạn 1, đăng ký, xin phép bay", 1, 3, ["A"]),
    ("2  Tổng quan, khí động học X8, chốt cấu hình", 2, 5, ["A", "Hi"]),
    ("3  Giá thử an toàn, thử cụm động lực 25 kgf", 5, 9, ["A", "Hi"]),
    ("4  Mạch phân phối, giám sát nguồn 3 pin 14S", 3, 10, ["A"]),
    ("5  Mạch mở rộng ESP32 điều khiển thả tải", 3, 10, ["Hu"]),
    ("6  Mô phỏng drone 100 kg, tối ưu tham số", 5, 9, ["A"]),
    ("7  Lắp ráp, kiểm tra không cánh, xin phép bay", 9, 12, ["N"]),
    ("8  Bay thử tăng tải, viết báo cáo", 12, 16, ["N"]),
]


def chu_giai(fig, them=None):
    h = [Patch(facecolor=MAU[p], label=TEN[p]) for p in ("A", "Hi", "Hu", "N")]
    if them:
        h.append(them)
    fig.legend(handles=h, loc="lower center", ncol=len(h), frameon=False, fontsize=8.5)


def ve_gd1():
    t0 = date(2026, 9, 7)
    d = lambda x: (x - t0).days
    fig, ax = plt.subplots(figsize=(6.6, 3.7))
    n = len(GD1)
    for i, (ten, a, b, ng, dk) in enumerate(GD1):
        y = n - 1 - i
        k = len(ng)
        for j, p in enumerate(ng):
            ax.add_patch(Rectangle((d(a), y - 0.28 + j * 0.56 / k), d(b) - d(a) + 1, 0.56 / k,
                                   facecolor=MAU[p], alpha=0.45 if dk else 1,
                                   hatch="///" if dk else None, edgecolor="white", linewidth=0.6))
        ax.text(d(b) + 2, y, f"{a:%d/%m}–{b:%d/%m}", va="center", fontsize=7.5)
    for m, ten in MOC1:
        ax.axvline(d(m), color="0.35", ls="--", lw=0.8)
        ax.plot(d(m), n - 0.35, marker="D", color="0.2", ms=6, clip_on=False)
        canh = {"Nộp báo cáo\n21/12": "right", "Bảo vệ\n06/01": "left"}.get(ten, "center")
        ax.text(d(m) + {"right": 1.5, "left": -1.5}.get(canh, 0), n + 0.05, ten,
                ha=canh, va="bottom", fontsize=7.5)
    ax.set_yticks(range(n))
    ax.set_yticklabels([g[0] for g in GD1][::-1])
    tick = [t0 + timedelta(weeks=k) for k in range(0, 19)]
    ax.set_xticks([d(t) for t in tick])
    ax.set_xticklabels([t.strftime("%d/%m") for t in tick], rotation=60, fontsize=7.5)
    ax.set_xlim(-3, d(date(2027, 1, 28)))
    ax.set_ylim(-0.6, n - 0.35)
    ax.set_xlabel("Ngày (2026–2027), mỗi vạch là thứ Hai đầu tuần")
    ax.grid(axis="x", color="0.9")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    chu_giai(fig, Patch(facecolor=MAU["N"], alpha=0.45, hatch="///", edgecolor="white", label="Dự kiến"))
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(OUT / "gantt_gd1.pdf")


def ve_gd1_chi_tiet():
    hang = ["Đặt và nhận linh kiện", "Lắp ráp cơ khí, hàn và đấu dây",
            "Cấu hình, hiệu chuẩn, kiểm tra không cánh", "Mô phỏng SITL, Gazebo, ROS 2",
            "Lập trình bay, cầu WiFi ESP32"]
    g = {r[0]: r for r in GD1}
    t0 = date(2026, 11, 2)
    d = lambda x: (x - t0).days
    fig = plt.figure(figsize=(6.6, 4.9))
    ax = fig.add_axes((0.37, 0.47, 0.61, 0.50))
    n = len(hang)
    for i, ten in enumerate(hang):
        _, a, b, ng, _ = g[ten]
        y = n - 1 - i
        k = len(ng)
        for j, p in enumerate(ng):
            ax.add_patch(Rectangle((d(a), y - 0.3 + j * 0.6 / k), d(b) - d(a) + 1, 0.6 / k,
                                   facecolor=MAU[p], alpha=0.35, edgecolor="white", linewidth=0.6))
    truoc = {}
    for s, (ten, ngay, _) in enumerate(SU_KIEN, 1):
        y = n - 1 - hang.index(ten)
        x = d(ngay) + 0.5
        # Hai sự kiện cùng hàng cách nhau dưới 2,5 ngày: đặt cái sau lệch lên trên.
        if ten in truoc and x - truoc[ten][0] < 2.5 and truoc[ten][1] == 0:
            dy = 0.32
        else:
            dy = 0
        truoc[ten] = (x, dy)
        y += dy
        ax.plot(x, y, "o", ms=11, mfc="white", mec="0.15", mew=0.9, zorder=3)
        ax.text(x, y, str(s), ha="center", va="center", fontsize=6.5, zorder=4)
    ax.set_yticks(range(n))
    ax.set_yticklabels(hang[::-1], fontsize=8)
    tick = [t0 + timedelta(days=k) for k in range(0, 50, 7)]
    ax.set_xticks([d(x) for x in tick])
    ax.set_xticklabels([x.strftime("%d/%m") for x in tick], fontsize=8)
    ax.set_xticks(range(0, 50), minor=True)
    ax.set_xlim(0, d(date(2026, 12, 22)))
    ax.set_ylim(-0.6, n - 0.25)
    ax.set_xlabel("Ngày (từ 02/11 đến 21/12/2026), vạch nhỏ là từng ngày", fontsize=8)
    ax.grid(axis="x", color="0.85")
    ax.grid(axis="x", which="minor", color="0.95")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    nua = (len(SU_KIEN) + 1) // 2
    for s, (_, ngay, mo_ta) in enumerate(SU_KIEN):
        cot, dong = divmod(s, nua)
        fig.text(0.03 + cot * 0.49, 0.345 - dong * 0.043,
                 f"{s + 1:>2}.  {ngay:%d/%m}  {mo_ta}", fontsize=7.8, va="top")
    fig.savefig(OUT / "gantt_gd1_chi_tiet.pdf")


def ve_gd2():
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    n = len(GD2)
    for i, (ten, a, b, ng) in enumerate(GD2):
        y = n - 1 - i
        k = len(ng)
        for j, p in enumerate(ng):
            ax.add_patch(Rectangle((a - 0.5, y - 0.28 + j * 0.56 / k), b - a + 1, 0.56 / k,
                                   facecolor=MAU[p], edgecolor="white", linewidth=0.6))
        nhan = "Cả nhóm" if ng == ["N"] else "+".join(TEN[p] for p in ng)
        ax.text(b + 0.65, y, nhan, va="center", fontsize=8)
    ax.set_yticks(range(n))
    ax.set_yticklabels([g[0] for g in GD2][::-1])
    ax.set_xticks(range(1, 17))
    ax.set_xlim(0.5, 18.3)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xlabel("Tuần của giai đoạn 2 (dự kiến, bắt đầu từ tháng 01/2027)")
    ax.grid(axis="x", color="0.9")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    chu_giai(fig)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(OUT / "gantt_gd2.pdf")


if __name__ == "__main__":
    ve_gd1()
    ve_gd1_chi_tiet()
    ve_gd2()
