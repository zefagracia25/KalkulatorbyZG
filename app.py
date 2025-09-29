import streamlit as st

st.title("📊 Kalkulator Tabungan by Zefa Gracia")

menu = st.radio(
    "Pilih jenis kalkulator:",
    ["Proyeksi Saldo Tabungan (Future Value)",
     "Tabungan Berencana (Present Value)",
     "Menabung Harian"]
)

# =========================
# 1. PROYEKSI SALDO TABUNGAN
# =========================
if menu == "Proyeksi Saldo Tabungan (Future Value)":
    jenis = st.selectbox(
        "Pilih jenis tabungan:",
        ["Menabung per bulan", "Menabung per tahun", "Menabung per semester", "Menabung per triwulan"]
    )
    gaji = st.number_input("Masukkan gaji per bulan (Rp):", min_value=0.0, step=100000.0)
    persentase = st.number_input("Masukkan persentase iuran (% dari gaji bulanan):", min_value=0.0, step=1.0)
    bunga_tahunan = st.number_input("Masukkan bunga/imbal hasil tahunan (%):", min_value=0.0, step=0.5)
    n = st.number_input("Masukkan jangka waktu (tahun):", min_value=1, step=1)

    if st.button("Hitung Proyeksi"):
        if jenis == "Menabung per bulan":
            x = gaji * persentase / 100
            i = bunga_tahunan / 100 / 12
            y = 12 * n
        elif jenis == "Menabung per tahun":
            x = gaji * persentase / 100 * 12
            i = bunga_tahunan / 100
            y = n
        elif jenis == "Menabung per semester":
            x = gaji * persentase / 100 * 6
            i = bunga_tahunan / 100 / 2
            y = 2 * n
        else:  # triwulan
            x = gaji * persentase / 100 * 3
            i = bunga_tahunan / 100 / 4
            y = 4 * n

        if i == 0:
            FV = x * y
        else:
            FV = x * (((1 + i) ** y - 1) / i)

        st.success(f"Proyeksi saldo tabungan setelah {n} tahun adalah Rp {FV:,.0f}")

# =========================
# 2. TABUNGAN BERENCANA
# =========================
elif menu == "Tabungan Berencana (Present Value)":
    target = st.number_input("Masukkan target nominal (Rp):", min_value=0.0, step=100000.0)
    n = st.number_input("Masukkan jangka waktu (tahun):", min_value=1, step=1)
    bunga_tahunan = st.number_input("Masukkan bunga/imbal hasil tahunan (%):", min_value=0.0, step=0.5)

    if st.button("Hitung Iuran per Bulan"):
        i = bunga_tahunan / 100 / 12
        y = 12 * n

        if i == 0:
            PMT = target / y
        else:
            PMT = target * i / ((1 + i) ** y - 1)

        st.success(f"Anda perlu menabung Rp {PMT:,.0f} per bulan selama {n} tahun untuk mencapai Rp {target:,.0f}")

# =========================
# 3. MENABUNG HARIAN
# =========================
elif menu == "Menabung Harian":
    nominal = st.number_input("Masukkan nominal tabungan per hari (Rp):", min_value=0.0, step=1000.0)
    n = st.number_input("Masukkan jangka waktu (tahun):", min_value=1, step=1)
    bunga_tahunan = st.number_input("Masukkan bunga/imbal hasil tahunan (%):", min_value=0.0, step=0.5)

    if st.button("Hitung Proyeksi Harian"):
        i = bunga_tahunan / 100 / 365
        y = n * 365

        if i == 0:
            FV = nominal * y
        else:
            FV = nominal * (((1 + i) ** y - 1) / i)

        st.success(f"Jika Anda menabung Rp {nominal:,.0f} setiap hari, maka setelah {n} tahun tabungan menjadi Rp {FV:,.0f}")
