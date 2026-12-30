import streamlit as st

st.set_page_config(
    page_title="UAS Logika Pemrograman - UPB",
    page_icon="🎓",
    layout="centered",
)

# DEMO: akun/password di bawah tersimpan di source code.
# Ganti dengan autentikasi yang aman sebelum dipublikasikan untuk penggunaan nyata.
DATA_AKUN = {
    "muhamad syehan bayhaqy": "352510244",
    "malikul mulki": "352510193",
    "muhammad ihsan naufal": "352510203",
    "iqsal alfaruq": "352510249",
    "rifki eka putra": "352510205",
}

ANGGOTA_KELOMPOK = [
    ("MUHAMAD SYEHAN BAYHAQY", "NIM 352510244"),
    ("MALIKUL MULKI", "NIM 352510193"),
    ("MUHAMMAD IHSAN NAUFAL", "NIM 352510203"),
    ("IQSAL ALFARUQ", "NIM 352510249"),
    ("RIFKI EKA PUTRA", "NIM 352510205"),
]

MAX_PERCOBAAN = 3

if "percobaan_gagal" not in st.session_state:
    st.session_state.percobaan_gagal = 0
if "user_aktif" not in st.session_state:
    st.session_state.user_aktif = None
if "halaman" not in st.session_state:
    st.session_state.halaman = "utama"


def ke_utama():
    st.session_state.halaman = "utama"


def logout():
    st.session_state.user_aktif = None
    st.session_state.percobaan_gagal = 0
    st.session_state.halaman = "utama"


st.markdown(
    """
    <div style="text-align:center; padding: 8px 0 18px;">
      <div style="font-size:42px;">🎓</div>
      <h3 style="color:#14237A; margin-bottom:4px;">UJIAN AKHIR SEMESTER</h3>
      <div style="color:#14237A; font-weight:700;">MATA KULIAH LOGIKA PEMROGRAMAN</div>
      <div style="color:#14237A;">TEKNIK INDUSTRI · UNIVERSITAS PELITA BANGSA</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.divider()

if st.session_state.halaman == "utama":
    st.header("Menu Utama")
    sisa = MAX_PERCOBAAN - st.session_state.percobaan_gagal
    if sisa <= 0:
        st.error("Akun terkunci (maksimal 3 kali percobaan login tercapai).")
        st.button("Login", disabled=True, use_container_width=True)
    else:
        st.caption(f"Sisa kesempatan login: {sisa}x")
        if st.button("Login", type="primary", use_container_width=True):
            st.session_state.halaman = "login"
            st.rerun()

    st.button("Keluar", use_container_width=True, disabled=True)
    st.caption("Aplikasi web demo. Tutup tab browser untuk keluar.")

elif st.session_state.halaman == "login":
    if st.session_state.percobaan_gagal >= MAX_PERCOBAAN:
        st.error("Batas maksimal percobaan login telah tercapai.")
        if st.button("Kembali ke Menu Utama"):
            ke_utama()
            st.rerun()
    else:
        st.header("Login")
        with st.form("form_login"):
            nama = st.text_input("Nama Mahasiswa").strip().lower()
            password = st.text_input("Password", type="password")
            ingat = st.checkbox("Ingat saya")
            masuk = st.form_submit_button("Masuk", type="primary", use_container_width=True)

        if masuk:
            if not nama or not password:
                st.warning("Nama mahasiswa dan password wajib diisi.")
            elif nama in DATA_AKUN and DATA_AKUN[nama] == password:
                st.session_state.percobaan_gagal = 0
                st.session_state.user_aktif = nama
                st.session_state.halaman = "setelah_login"
                st.rerun()
            else:
                st.session_state.percobaan_gagal += 1
                sisa = MAX_PERCOBAAN - st.session_state.percobaan_gagal
                if sisa > 0:
                    st.error(f"Username atau password tidak cocok. Sisa percobaan: {sisa}x")
                else:
                    st.error("Gagal login 3 kali. Akun terkunci.")
                    st.session_state.halaman = "utama"

        with st.expander("Lupa kata sandi?"):
            st.info("Silakan hubungi pengelola aplikasi untuk bantuan kata sandi.")

        if st.button("Kembali ke Menu Utama"):
            ke_utama()
            st.rerun()

elif st.session_state.halaman == "setelah_login":
    st.header("Menu Setelah Login")
    st.success(f"Login sebagai: {st.session_state.user_aktif}")
    if st.button("Informasi Anggota Kelompok", type="primary", use_container_width=True):
        st.session_state.halaman = "anggota"
        st.rerun()
    if st.button("Logout (Kembali ke Menu Utama)", use_container_width=True):
        logout()
        st.rerun()

elif st.session_state.halaman == "anggota":
    st.header("Informasi Anggota Kelompok")
    for nomor, (nama, nim) in enumerate(ANGGOTA_KELOMPOK, start=1):
        st.markdown(f"**{nomor}. {nama}**  \n{nim}")
        st.divider()

    if st.button("Kembali ke Menu Login", type="primary", use_container_width=True):
        st.session_state.halaman = "setelah_login"
        st.rerun()
    if st.button("Logout", use_container_width=True):
        logout()
        st.rerun()
