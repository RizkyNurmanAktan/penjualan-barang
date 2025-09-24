import streamlit as st
import sqlite3
import datetime

# --- Setup Database ---
conn = sqlite3.connect("pembelian.db")
c = conn.cursor()
c.execute("""
    CREATE TABLE IF NOT EXISTS transaksi (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_barang TEXT,
        jumlah INTEGER,
        harga_satuan INTEGER,
        total_harga INTEGER,
        tanggal TEXT
    )
""")
conn.commit()

# --- Data Barang (contoh) ---
barang_list = {
    "Beras 5kg": 75000,
    "Minyak Goreng 1L": 18000,
    "Gula 1kg": 15000,
    "Telur 1kg": 28000,
    "Mie Instan (dus)": 95000,
}

st.title("🛒 Aplikasi Pembelian Barang")

# --- Pilih Barang ---
nama_barang = st.selectbox("Pilih Barang", list(barang_list.keys()))
harga_satuan = barang_list[nama_barang]
st.write(f"💰 Harga Satuan: Rp{harga_satuan:,}")

# --- Input Jumlah ---
jumlah = st.number_input("Masukkan Jumlah", min_value=1, step=1, value=1)

# --- Hitung Total ---
total_harga = jumlah * harga_satuan
st.subheader(f"Total Harga: Rp{total_harga:,}")

# --- Tombol Simpan Transaksi ---
if st.button("Simpan Transaksi"):
    tanggal = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO transaksi (nama_barang, jumlah, harga_satuan, total_harga, tanggal) VALUES (?,?,?,?,?)",
              (nama_barang, jumlah, harga_satuan, total_harga, tanggal))
    conn.commit()
    st.success("✅ Transaksi berhasil disimpan!")

# --- Riwayat Transaksi ---
st.subheader("📋 Riwayat Transaksi")
c.execute("SELECT * FROM transaksi ORDER BY id DESC")
data = c.fetchall()

if data:
    for row in data:
        st.write(f"🆔 {row[0]} | {row[5]} | {row[1]} x{row[2]} | Rp{row[4]:,}")
else:
    st.info("Belum ada transaksi.")
