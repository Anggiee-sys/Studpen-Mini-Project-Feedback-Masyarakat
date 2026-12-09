"""Tampilan (CSS ringan) bersama untuk semua halaman. Hanya mengubah gaya, bukan logika aplikasi."""
import streamlit as st

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
html, body, [class*="css"], .stApp { font-family: 'Inter', 'Source Sans Pro', sans-serif; }
@keyframes naik { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
.block-container > div { animation: naik .45s ease both; }
.block-container { padding-top: 2.2rem; padding-bottom: 3rem; }
h2, h3 { color: #1F4E79 !important; letter-spacing: -0.01em; }
h2 { padding-bottom: .25rem; border-bottom: 2px solid #D6E4F2; margin-top: 1.6rem; }

/* kartu angka */
div[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #DCE6F0; border-radius: 14px;
    padding: 14px 18px; box-shadow: 0 1px 4px rgba(31, 78, 121, .08);
}
div[data-testid="stMetric"]:hover, .langkah:hover {
    transform: translateY(-3px); box-shadow: 0 8px 20px rgba(31, 78, 121, .16);
}
div[data-testid="stMetric"], .langkah { transition: transform .2s ease, box-shadow .2s ease; }
div[data-testid="stMetricLabel"] p { color: #5B6B7B; font-weight: 600; }
div[data-testid="stMetricValue"] { color: #1F4E79; font-size: 1.55rem; }

/* tombol dan tautan halaman */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
    border-radius: 10px; font-weight: 600; padding: .55rem 1.2rem; transition: all .2s ease;
}
.stFormSubmitButton > button[kind="primary"], .stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1F4E79, #2F6F9F); border: none; color: #FFFFFF;
}
.stFormSubmitButton > button:hover, .stButton > button:hover { transform: translateY(-2px); box-shadow: 0 6px 14px rgba(31, 78, 121, .25); }
div[data-baseweb="select"] > div, textarea { border-radius: 10px !important; }
div[data-testid="stSegmentedControl"] button { min-width: 3rem; }
a[data-testid="stPageLink-NavLink"] {
    background: #FFFFFF; border: 1px solid #DCE6F0; border-radius: 10px; padding: .45rem .8rem;
}
a[data-testid="stPageLink-NavLink"]:hover { background: #E8F0F8; border-color: #2F6F9F; }

/* kotak, formulir, tabel */
div[data-testid="stForm"] {
    background: #FFFFFF; border: 1px solid #DCE6F0; border-radius: 16px; padding: 1.2rem 1.4rem;
    box-shadow: 0 2px 8px rgba(31, 78, 121, .06);
}
details { border-radius: 12px !important; background: #FFFFFF; }
div[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 14px; }
table { border-radius: 10px; overflow: hidden; }
thead tr th { background: #E8F0F8 !important; color: #1F4E79 !important; }

/* langkah-langkah */
.langkah {
    background: #FFFFFF; border: 1px solid #DCE6F0; border-radius: 14px; padding: 1rem 1.1rem;
    box-shadow: 0 1px 4px rgba(31, 78, 121, .08); height: 100%;
}
.langkah .no {
    display: inline-block; width: 1.8rem; height: 1.8rem; line-height: 1.8rem; text-align: center;
    border-radius: 50%; background: #2F6F9F; color: #FFFFFF; font-weight: 700; margin-bottom: .4rem;
}
.langkah b { color: #1F4E79; display: block; margin-bottom: .15rem; }
.langkah span { color: #5B6B7B; font-size: .92rem; }

/* banner judul */
.hero {
    background: linear-gradient(135deg, #1F4E79 0%, #2F6F9F 60%, #4C8DBA 100%);
    color: #FFFFFF; border-radius: 18px; padding: 1.8rem 1.8rem 1.5rem; margin-bottom: 1rem;
    box-shadow: 0 6px 18px rgba(31, 78, 121, .25);
}
.hero h1 { color: #FFFFFF; margin: 0 0 .35rem 0; font-size: 1.9rem; }
.hero p { color: #E3EEF8; margin: .2rem 0; font-size: 1.02rem; }
.hero .tag { font-size: .8rem; letter-spacing: .06em; text-transform: uppercase; color: #BCD6EC; }
</style>
"""


def langkah(daftar):
    """Deretan kartu langkah: daftar berisi (judul, keterangan)."""
    kolom = st.columns(len(daftar))
    for i, (k, (judul, ket)) in enumerate(zip(kolom, daftar), start=1):
        k.markdown(
            f'<div class="langkah"><div class="no">{i}</div><b>{judul}</b><span>{ket}</span></div>',
            unsafe_allow_html=True,
        )


def pasang():
    st.markdown(_CSS, unsafe_allow_html=True)


def hero(judul, isi, penanda=""):
    st.markdown(
        f'<div class="hero"><div class="tag">{penanda}</div><h1>{judul}</h1><p>{isi}</p></div>',
        unsafe_allow_html=True,
    )
