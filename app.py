
import streamlit as st
import math

st.set_page_config(
    page_title="Kalkulator Kecepatan Unduh",
    page_icon="📥",
    layout="centered"
)

st.title("📥 Kalkulator Estimasi Kecepatan Unduh")
st.subheader("Estimasi Waktu Unduh Berkas Berdasarkan Mbps")

st.write(
    "Masukkan kecepatan internet dan ukuran file "
    "untuk menghitung estimasi waktu unduh."
)

st.divider()

kecepatan = st.number_input(
    "Kecepatan Internet (Mbps)",
    min_value=0.0,
    value=20.0,
    step=1.0
)

ukuran = st.number_input(
    "Ukuran File (MB)",
    min_value=0.0,
    value=100.0,
    step=10.0
)

if st.button("Hitung Waktu Unduh", use_container_width=True):

    if not math.isfinite(kecepatan) or not math.isfinite(ukuran):
        st.error("Masukkan angka yang valid!")

    elif kecepatan <= 0:
        st.error("Kecepatan internet harus lebih dari 0!")

    elif ukuran < 0:
        st.error("Ukuran file tidak boleh negatif!")

    else:
        kecepatan_mb = kecepatan / 8

        total_detik = ukuran / kecepatan_mb

        menit = int(total_detik // 60)
        detik = math.ceil(total_detik % 60)

        if detik == 60:
            menit += 1
            detik = 0

        st.success("Perhitungan berhasil!")

        st.metric(
            "Kecepatan Unduh",
            f"{kecepatan_mb:.2f} MB/s"
        )

        st.metric(
            "Estimasi Waktu Unduh",
            f"{menit} menit {detik} detik"
        )

        st.info(
            "Waktu unduh merupakan estimasi "
            "dan dapat berubah sesuai kondisi jaringan."
        )

st.divider()

st.caption("Aplikasi PTI 12 - Dibuat menggunakan Python dan Streamlit")
