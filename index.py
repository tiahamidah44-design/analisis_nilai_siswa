import tkinter as tk
from tkinter import messagebox
from tkinter.scrolledtext import ScrolledText
from statistics import mean, median, multimode

BATAS_LULUS = 70


def analisis_nilai():
    try:
        data = entry_nilai.get().strip()

        if not data:
            messagebox.showwarning(
                "Peringatan",
                "Masukkan nilai siswa terlebih dahulu!"
            )
            return

        # Membaca semua nilai siswa
        nilai = [float(x.strip()) for x in data.split(",")]

        # Validasi nilai
        if any(n < 0 or n > 100 for n in nilai):
            messagebox.showerror(
                "Kesalahan",
                "Nilai harus antara 0 sampai 100!"
            )
            return

        # Menghitung statistik
        jumlah = len(nilai)
        rata_rata = mean(nilai)
        nilai_median = median(nilai)
        modus = multimode(nilai)
        tertinggi = max(nilai)
        terendah = min(nilai)

        # Mengelompokkan kelulusan
        lulus = [n for n in nilai if n >= BATAS_LULUS]
        belum_lulus = [n for n in nilai if n < BATAS_LULUS]

        # Menghitung persentase
        persen_lulus = len(lulus) / jumlah * 100
        persen_belum = len(belum_lulus) / jumlah * 100

        # Kategori rata-rata
        if rata_rata >= 85:
            kategori = "Sangat Baik"
        elif rata_rata >= 75:
            kategori = "Baik"
        elif rata_rata >= 65:
            kategori = "Cukup"
        else:
            kategori = "Kurang"

        # Mengubah modus menjadi teks
        teks_modus = ", ".join(
            f"{n:g}" for n in modus
        )

        # Daftar nilai belum lulus
        teks_belum = ", ".join(
            f"{n:g}" for n in belum_lulus
        ) if belum_lulus else "Tidak ada"

        # Daftar nilai lulus
        teks_lulus = ", ".join(
            f"{n:g}" for n in lulus
        ) if lulus else "Tidak ada"

        # Menampilkan hasil
        hasil = f"""
========================================
       HASIL ANALISIS NILAI SISWA
========================================

Jumlah Siswa       : {jumlah}
Rata-rata          : {rata_rata:.2f}
Median             : {nilai_median:.2f}
Modus              : {teks_modus}
Nilai Tertinggi    : {tertinggi:g}
Nilai Terendah     : {terendah:g}

========================================
           ANALISIS KELULUSAN
========================================

Batas Kelulusan    : 70
Siswa Lulus        : {len(lulus)}
Siswa Belum Lulus  : {len(belum_lulus)}

Persentase Lulus   : {persen_lulus:.2f}%
Persentase Belum Lulus : {persen_belum:.2f}%

========================================
          DAFTAR NILAI SISWA
========================================

Nilai Siswa Lulus:
{teks_lulus}

Nilai Siswa Kurang dari 70:
{teks_belum}

========================================
Kategori Rata-rata: {kategori}
========================================
"""

        text_hasil.delete("1.0", tk.END)
        text_hasil.insert(tk.END, hasil)

    except ValueError:
        messagebox.showerror(
            "Kesalahan",
            "Masukkan angka yang benar dan pisahkan dengan koma!"
        )


def hapus_data():
    entry_nilai.delete(0, tk.END)
    text_hasil.delete("1.0", tk.END)


# ==============================
# MEMBUAT JENDELA APLIKASI
# ==============================

root = tk.Tk()
root.title("Aplikasi Analisis Data Nilai Siswa")
root.geometry("700x750")
root.configure(bg="#F0F4F8")

# Judul
judul = tk.Label(
    root,
    text="ANALISIS DATA NILAI SISWA",
    font=("Arial", 18, "bold"),
    bg="#F0F4F8",
    fg="#1E3A5F"
)
judul.pack(pady=15)

# Keterangan input
label_input = tk.Label(
    root,
    text="Masukkan nilai siswa (pisahkan dengan koma):",
    font=("Arial", 11),
    bg="#F0F4F8"
)
label_input.pack(pady=5)

# Kolom input
entry_nilai = tk.Entry(
    root,
    font=("Arial", 11),
    width=70
)
entry_nilai.pack(padx=15, pady=10, ipady=8)

# Tombol
frame_tombol = tk.Frame(root, bg="#F0F4F8")
frame_tombol.pack(pady=10)

btn_analisis = tk.Button(
    frame_tombol,
    text="ANALISIS NILAI",
    font=("Arial", 10, "bold"),
    bg="#2878B5",
    fg="white",
    width=18,
    command=analisis_nilai
)
btn_analisis.pack(side=tk.LEFT, padx=8)

btn_hapus = tk.Button(
    frame_tombol,
    text="HAPUS DATA",
    font=("Arial", 10, "bold"),
    bg="#D9534F",
    fg="white",
    width=18,
    command=hapus_data
)
btn_hapus.pack(side=tk.LEFT, padx=8)

# Judul hasil
label_hasil = tk.Label(
    root,
    text="HASIL PERHITUNGAN",
    font=("Arial", 12, "bold"),
    bg="#F0F4F8",
    fg="#1E3A5F"
)
label_hasil.pack(pady=8)

# Kotak hasil dengan scrollbar
text_hasil = ScrolledText(
    root,
    font=("Consolas", 10),
    width=80,
    height=30,
    wrap=tk.WORD
)
text_hasil.pack(
    padx=15,
    pady=5,
    fill=tk.BOTH,
    expand=True
)

# Menjalankan jendela aplikasi
root.mainloop()