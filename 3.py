import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ======================
# Kết nối cơ sở dữ liệu
# ======================
conn = sqlite3.connect("sinhvien.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sinhvien(
    mssv TEXT PRIMARY KEY,
    hoten TEXT,
    lop TEXT,
    namsinh INTEGER,
    gpa REAL
)
""")
conn.commit()


# ======================
# Chức năng
# ======================

def them_sinh_vien():
    mssv = entry_mssv.get()
    hoten = entry_hoten.get()
    lop = entry_lop.get()
    namsinh = entry_namsinh.get()
    gpa = entry_gpa.get()

    if mssv == "" or hoten == "":
        messagebox.showwarning("Thông báo", "Vui lòng nhập đầy đủ thông tin")
        return

    try:
        cursor.execute(
            "INSERT INTO sinhvien VALUES (?, ?, ?, ?, ?)",
            (mssv, hoten, lop, namsinh, gpa)
        )
        conn.commit()

        messagebox.showinfo("Thành công", "Đã thêm sinh viên")
        hien_thi()

        xoa_o_nhap()

    except:
        messagebox.showerror("Lỗi", "Mã sinh viên đã tồn tại")


def hien_thi():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM sinhvien")

    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)


def xoa_o_nhap():
    entry_mssv.delete(0, tk.END)
    entry_hoten.delete(0, tk.END)
    entry_lop.delete(0, tk.END)
    entry_namsinh.delete(0, tk.END)
    entry_gpa.delete(0, tk.END)


def chon_dong(event):
    selected = tree.focus()

    if selected:
        values = tree.item(selected, "values")

        xoa_o_nhap()

        entry_mssv.insert(0, values[0])
        entry_hoten.insert(0, values[1])
        entry_lop.insert(0, values[2])
        entry_namsinh.insert(0, values[3])
        entry_gpa.insert(0, values[4])


def cap_nhat():
    mssv = entry_mssv.get()

    cursor.execute("""
    UPDATE sinhvien
    SET hoten=?, lop=?, namsinh=?, gpa=?
    WHERE mssv=?
    """,
    (
        entry_hoten.get(),
        entry_lop.get(),
        entry_namsinh.get(),
        entry_gpa.get(),
        mssv
    ))

    conn.commit()
    hien_thi()
    messagebox.showinfo("Thông báo", "Đã cập nhật")


def xoa_sinh_vien():
    mssv = entry_mssv.get()

    cursor.execute("DELETE FROM sinhvien WHERE mssv=?", (mssv,))
    conn.commit()

    hien_thi()
    xoa_o_nhap()

    messagebox.showinfo("Thông báo", "Đã xóa sinh viên")


def tim_kiem():
    keyword = entry_timkiem.get()

    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("""
    SELECT * FROM sinhvien
    WHERE mssv LIKE ? OR hoten LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)


# ======================
# Giao diện
# ======================

root = tk.Tk()
root.title("QUẢN LÝ SINH VIÊN")
root.geometry("850x600")

title = tk.Label(
    root,
    text="HỆ THỐNG QUẢN LÝ SINH VIÊN",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="MSSV").grid(row=0, column=0)
entry_mssv = tk.Entry(frame)
entry_mssv.grid(row=0, column=1)

tk.Label(frame, text="Họ tên").grid(row=1, column=0)
entry_hoten = tk.Entry(frame)
entry_hoten.grid(row=1, column=1)

tk.Label(frame, text="Lớp").grid(row=2, column=0)
entry_lop = tk.Entry(frame)
entry_lop.grid(row=2, column=1)

tk.Label(frame, text="Năm sinh").grid(row=3, column=0)
entry_namsinh = tk.Entry(frame)
entry_namsinh.grid(row=3, column=1)

tk.Label(frame, text="GPA").grid(row=4, column=0)
entry_gpa = tk.Entry(frame)
entry_gpa.grid(row=4, column=1)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Thêm", width=12,
          command=them_sinh_vien).grid(row=0, column=0)

tk.Button(btn_frame, text="Cập nhật", width=12,
          command=cap_nhat).grid(row=0, column=1)

tk.Button(btn_frame, text="Xóa", width=12,
          command=xoa_sinh_vien).grid(row=0, column=2)

tk.Button(btn_frame, text="Hiển thị", width=12,
          command=hien_thi).grid(row=0, column=3)

search_frame = tk.Frame(root)
search_frame.pack(pady=10)

tk.Label(search_frame, text="Tìm kiếm").pack(side=tk.LEFT)

entry_timkiem = tk.Entry(search_frame)
entry_timkiem.pack(side=tk.LEFT, padx=5)

tk.Button(search_frame,
          text="Tìm",
          command=tim_kiem).pack(side=tk.LEFT)

tree = ttk.Treeview(
    root,
    columns=("mssv", "hoten", "lop", "namsinh", "gpa"),
    show="headings"
)

tree.heading("mssv", text="MSSV")
tree.heading("hoten", text="Họ tên")
tree.heading("lop", text="Lớp")
tree.heading("namsinh", text="Năm sinh")
tree.heading("gpa", text="GPA")

tree.column("mssv", width=100)
tree.column("hoten", width=220)
tree.column("lop", width=100)
tree.column("namsinh", width=100)
tree.column("gpa", width=100)

tree.pack(fill="both", expand=True, padx=10, pady=10)

tree.bind("<ButtonRelease-1>", chon_dong)

hien_thi()

root.mainloop()

conn.close()