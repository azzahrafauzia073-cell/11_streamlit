
import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Kasir",
    page_icon="🛒",
    layout="centered"
)

# Judul aplikasi
st.title("🛒 KALKULATOR KASIR")
st.write("Aplikasi penghitung harga dan potongan belanja.")
st.divider()

# Fungsi buatan sendiri
def hitung_belanja(harga, jumlah, uang):
    subtotal = harga * jumlah

    # Logika diskon
    if jumlah >= 4:
        diskon = subtotal * 0.10
    else:
        diskon = 0

    total = subtotal - diskon
    kembalian = uang - total

    return subtotal, diskon, total, kembalian


# WIDGET INPUT 1
nama_barang = st.text_input(
    "Nama Barang",
    placeholder="Masukkan nama barang"
)

# WIDGET INPUT 2
harga = st.number_input(
    "Harga Barang (Rp)",
    min_value=0,
    step=1000
)

# WIDGET INPUT 3
jumlah = st.number_input(
    "Jumlah Barang",
    min_value=1,
    step=1
)

# WIDGET INPUT 4
uang = st.number_input(
    "Uang Pembayaran (Rp)",
    min_value=0,
    step=1000
)

# WIDGET INPUT 5
kategori = st.selectbox(
    "Kategori Pelanggan",
    ["Umum", "Member", "VIP"]
)

# Tombol transaksi
if st.button("Hitung Total Belanja"):

    if nama_barang == "":
        st.warning("Nama barang harus diisi!")

    elif harga <= 0:
        st.warning("Harga barang harus lebih dari 0!")

    else:
        # Memanggil fungsi
        subtotal, diskon, total, kembalian = hitung_belanja(
            harga, jumlah, uang
        )

        # Diskon tambahan kategori
        if kategori == "VIP":
            diskon_member = total * 0.05
        elif kategori == "Member":
            diskon_member = total * 0.02
        else:
            diskon_member = 0

        total_akhir = total - diskon_member

        st.divider()
        st.subheader("🧾 Rincian Transaksi")

        # Output metric
        st.metric(
            "Total Pembayaran",
            f"Rp {total_akhir:,.0f}"
        )

        st.write("Nama Barang:", nama_barang)
        st.write("Kategori:", kategori)
        st.write("Harga Barang: Rp", f"{harga:,.0f}")
        st.write("Jumlah Barang:", jumlah)
        st.write("Subtotal: Rp", f"{subtotal:,.0f}")
        st.write("Diskon Pembelian: Rp", f"{diskon:,.0f}")
        st.write("Diskon Kategori: Rp", f"{diskon_member:,.0f}")

        # Logika pembayaran
        if uang >= total_akhir:
            kembalian = uang - total_akhir

            st.success("Pembayaran Berhasil!")
            st.metric(
                "Uang Kembalian",
                f"Rp {kembalian:,.0f}"
            )

        else:
            kekurangan = total_akhir - uang

            st.error("Uang pembayaran tidak mencukupi!")
            st.metric(
                "Kekurangan Pembayaran",
                f"Rp {kekurangan:,.0f}"
            )

        st.divider()
        st.caption("Terima kasih telah berbelanja! 🛍️")
        
