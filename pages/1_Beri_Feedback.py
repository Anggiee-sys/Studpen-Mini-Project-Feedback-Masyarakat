import time
from datetime import datetime, timedelta, timezone

import streamlit as st

import tampilan

import sheets
from config import ASPEK, LAYANAN, MAKS_KRITIK, SUMBER_FORM, SUMBER_VALID
from validasi import validasi_input

WIB = timezone(timedelta(hours=7))
try:  # mode pengumpulan: isi [mode] sumber_form = "real" di Secrets saat mengumpulkan feedback warga sungguhan
    SUMBER_SAAT_INI = st.secrets.get("mode", {}).get("sumber_form", SUMBER_FORM)
except Exception:
    SUMBER_SAAT_INI = SUMBER_FORM
if SUMBER_SAAT_INI not in SUMBER_VALID or SUMBER_SAAT_INI == "dummy":
    SUMBER_SAAT_INI = SUMBER_FORM
JEDA_DETIK = 20  # jeda minimal antar pengiriman dari satu sesi (pencegah kirim ganda)

st.set_page_config(page_title="Beri Feedback", page_icon="📝", layout="centered")

tampilan.pasang()
st.title("Beri Feedback")
st.write("Ceritakan pengalaman Anda dilayani di Kelurahan Geluran. Cukup 1 menit dan **tanpa nama**.")

with st.expander("Privasi data Anda"):
    st.markdown(
        "- Kami **tidak** meminta nama atau identitas Anda.\n"
        "- Data yang disimpan: jenis layanan, penilaian, dan kritik/saran.\n"
        "- Data dipakai untuk mengevaluasi dan meningkatkan pelayanan kelurahan. "
        "Hasil yang ditampilkan ke publik hanya berupa angka rangkuman.\n"
        "- **Jangan menulis data pribadi** (nama, NIK, alamat, nomor HP) pada kritik/saran."
    )

# Tampilan setelah berhasil mengirim
if st.session_state.get("terkirim"):
    st.success("Terima kasih! Feedback Anda sudah terkirim.")
    if st.button("Kirim feedback lagi"):
        for kunci in (*ASPEK.keys(), "f_layanan", "f_kritik"):  # kosongkan isian sebelumnya
            st.session_state.pop(kunci, None)
        st.session_state["terkirim"] = False
        st.rerun()
    st.stop()

with st.form("form_feedback"):
    layanan = st.selectbox(
        "Layanan yang Anda terima", LAYANAN, index=None, placeholder="Pilih layanan...", key="f_layanan",
        help=(
            "Surat Keterangan: surat keterangan umum, usaha, ahli waris. "
            "SKTM: surat keterangan tidak mampu (termasuk untuk rumah sakit). "
            "Perubahan Data/Dokumen Kependudukan: akta kelahiran, akta kematian, pindah masuk, pindah keluar."
        ),
    )
    st.caption("Beri penilaian untuk tiap aspek: 1 = sangat buruk, 5 = sangat baik")
    ratings = {}
    for kolom, label in ASPEK.items():
        ratings[kolom] = st.segmented_control(label, [1, 2, 3, 4, 5], selection_mode="single", default=None, key=kolom)
    kritik = st.text_area(
        "Kritik dan saran (opsional)",
        max_chars=MAKS_KRITIK,
        key="f_kritik",
        placeholder="Tuliskan pengalaman atau saran Anda untuk perbaikan layanan.",
    )
    kirim = st.form_submit_button("Kirim Feedback", type="primary")

if kirim:
    galat = validasi_input(layanan, ratings, kritik)
    sekarang = time.time()
    if sekarang - st.session_state.get("terakhir_kirim", 0) < JEDA_DETIK:
        galat.append("Mohon tunggu sebentar sebelum mengirim lagi.")

    if galat:
        for pesan in galat:
            st.error(pesan)
    else:
        waktu = datetime.now(WIB)
        baris = {
            "Timestamp": waktu.strftime("%Y-%m-%d %H:%M:%S"),
            "Periode": waktu.strftime("%Y-%m"),
            "Layanan": layanan,
            **ratings,
            "Kritik_Saran": (kritik or "").strip(),
            "Sumber_Data": SUMBER_SAAT_INI,
        }
        try:
            sheets.tambah_feedback(baris)
        except Exception:
            st.error("Maaf, feedback belum berhasil terkirim. Silakan coba lagi beberapa saat lagi.")
        else:
            st.session_state["terkirim"] = True
            st.session_state["terakhir_kirim"] = sekarang
            st.rerun()

st.page_link("app.py", label="Kembali ke beranda", icon="🏠")
