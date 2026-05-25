import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit.components.v1 as components

# Config Halaman Utama
st.set_page_config(page_title="SPK Pemilihan Karakter Game RPG Terbaik", layout="wide")

# Styling Layout & Sidebar
st.markdown("""
    <style>
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #11141a 0%, #1a1f2c 100%);
            border-right: 2px solid #ffaf00;
        }
        [data-testid="stSidebar"] .stRadio p {
            color: #e0e0e0 !important;
            font-weight: 500;
            font-size: 16px;
        }
        footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# Load Dataset Sesuai Berkas RPG.csv Asli
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("RPG.csv")
        # Jaminan tipe data numerik sesuai kolom di file CSV agar tidak error
        kolom_numerik = ["Armor", "Weapon", "Physical", "Magic", "Level"]
        for col in kolom_numerik:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        return df
    except FileNotFoundError:
        return pd.DataFrame()

df = load_data()

# Navigation Sidebar
st.sidebar.markdown("""
    <div style="text-align: center; padding-bottom: 10px;">
        <h2 style="color: #ffaf00; margin-bottom: 5px;">RPG ANALYTICS</h2>
        <p style="color: #8892b0; font-size: 12px; margin-top: 0;">Dashboard Sistem Pengambil Keputusan</p>
        <hr style="border-color: #ffaf00; margin: 10px 0;">
    </div>
""", unsafe_allow_html=True)

menu = st.sidebar.radio("Menu Navigasi:", ["Halaman Awal", "Data & Analitik", "Kalkulator SPK (WP)"])

# 1. HALAMAN AWAL
if menu == "Halaman Awal":
    html_landing = """
    <div style="text-align: center; font-family: 'Source Sans Pro', sans-serif; background-color: #0e1117; padding: 40px 10px;">
        <h1 style="color: #ffffff; margin-bottom: 5px; font-size: 26px; font-weight: 700;">SISTEM PENDUKUNG KEPUTUSAN PEMILIHAN KARAKTER GAME RPG</h1>
        <p style="color: #ffaf00; margin: 0; font-size: 16px; font-weight: 500;">METODE WEIGHTED PRODUCT (WP)</p>
        <hr style="border-color: #333; width: 80%; margin: 20px auto;">
        
        <div style="display: flex; justify-content: center; align-items: center; margin: 40px 0;">
            <div style="border: 4px solid #ffaf00; border-radius: 50%; width: 220px; height: 220px; display: flex; flex-direction: column; justify-content: center; align-items: center; background-color: #161a22; box-shadow: 0px 0px 25px rgba(255,175,0,0.25);">
                <h1 style="color: #ffaf00; margin: 0; font-size: 32px; font-weight: bold;">⚔️ IF-C ⚔️</h1>
                <p style="color: #8892b0; margin: 5px 0 0 0; font-size: 11px;">UPN "Veteran" Yogyakarta</p>
            </div>
        </div>
        
        <hr style="border-color: #333; width: 90%; margin: 40px auto 20px auto;">
        <div style="display: flex; justify-content: space-around; text-align: center;">
            <div>
                <h4 style="color: #ffffff; margin: 0; font-size: 14px;">Muhammad Ikhsan Firdaus Saelan</h4>
                <p style="font-size: 12px; color: #8892b0; margin: 2px 0;">123240202</p>
            </div>
            <div>
                <h4 style="color: #ffffff; margin: 0; font-size: 14px;">Muhammad Daffa Lindhuaji</h4>
                <p style="font-size: 12px; color: #8892b0; margin: 2px 0;">12324</p>
            </div>
        </div>
    </div>
    """
    components.html(html_landing, height=500, scrolling=False)

# 2. HALAMAN DATA & ANALITIK
elif menu == "Data & Analitik":
    st.title("Data Mentah & Analitik Dataset")
    st.write("---")
    
    if df.empty:
        st.warning("File 'RPG.csv' tidak ditemukan atau kosong. Harap taruh di direktori proyek Anda.")
    else:
        filter_class = st.selectbox("Saring Berdasarkan Class Karakter:", ["Semua Class"] + list(df["Class"].unique()))
        df_filtered = df if filter_class == "Semua Class" else df[df["Class"] == filter_class]
            
        st.subheader(f"Dataset Mentah Terintegrasi ({len(df_filtered)} Baris Data)")
        st.dataframe(df_filtered, use_container_width=True)
        
        st.write("---")
        st.subheader("Visualisasi Data Analitik Lengkap")
        
        # Grafik 1: Barplot
        st.markdown("#### **1. Komposisi Persebaran Berdasarkan Class Karakter**")
        fig1, ax1 = plt.subplots(figsize=(10, 3.5))
        class_counts = df_filtered["Class"].value_counts()
        sns.barplot(x=class_counts.index, y=class_counts.values, palette="viridis", ax=ax1)
        ax1.set_ylabel("Jumlah Karakter")
        ax1.set_xlabel("Class RPG")
        st.pyplot(fig1)
        plt.close(fig1)
        
        st.write("<br>", unsafe_allow_html=True)
        
        # Grafik 2: Diagram Bulat (Pie Chart)
        st.markdown("#### **2. Diagram Bulat: Persentase Distribusi Kelas Karakter**")
        fig2, ax2 = plt.subplots(figsize=(6, 5))
        df_filtered["Class"].value_counts().plot.pie(autopct='%1.1f%%', colors=sns.color_palette("Set2"), startangle=90, ax=ax2, textprops={'fontsize': 10})
        ax2.set_ylabel("")  
        st.pyplot(fig2)
        plt.close(fig2)
        
        st.write("<br>", unsafe_allow_html=True)
        
        # Grafik 3: Diagram Garis Tren
        st.markdown("#### **3. Diagram Garis Tren: Rata-rata Nilai Magic Berdasarkan Tingkat Level**")
        fig3, ax3 = plt.subplots(figsize=(10, 3.5))
        if "Level" in df_filtered.columns and "Magic" in df_filtered.columns:
            tren_magic = df_filtered.groupby("Level")["Magic"].mean().reset_index()
            sns.lineplot(data=tren_magic, x="Level", y="Magic", marker="o", color="#ffaf00", linewidth=2.5, ax=ax3)
            ax3.set_xlabel("Tingkat Level")
            ax3.set_ylabel("Rata-rata Magic Power")
            st.pyplot(fig3)
            plt.close(fig3)
        else:
            st.error("Kolom tidak mencukupi untuk memuat diagram garis.")

# 3. HALAMAN KALKULATOR SPK
elif menu == "Kalkulator SPK (WP)":
    st.title("Perankingan Metode Weighted Product (WP)")
    st.write("---")
    
    if df.empty:
        st.warning("Data tidak tersedia. Pastikan berkas 'RPG.csv' berada di direktori aktif.")
    else:
        st.subheader("Atur Bobot Kriteria Utama Secara Proporsional")
        
        st.markdown("##### **Kriteria Utama Karakter (3 Atribut Pertama Menggunakan Slider Geser):**")
        col1, col2, col3 = st.columns(3)
        with col1:
            c_armor = st.slider("Bobot Armor (C1 - Benefit):", min_value=0.0, max_value=1.0, value=0.20, step=0.05, format="%.2f")
        with col2:
            c_weapon = st.slider("Bobot Weapon (C2 - Benefit):", min_value=0.0, max_value=1.0, value=0.20, step=0.05, format="%.2f")
        with col3:
            c_physical = st.slider("Bobot Physical (C3 - Benefit):", min_value=0.0, max_value=1.0, value=0.20, step=0.05, format="%.2f")
            
        st.markdown("##### **Kriteria Pendukung & Tingkat Progresi (2 Atribut Berikutnya):**")
        col4, col5 = st.columns(2)
        with col4:
            c_magic = st.number_input("Bobot Magic (C4 - Benefit):", 0.0, 1.0, 0.20, 0.05, format="%.2f")
        with col5:
            c_level = st.number_input("Bobot Level (C5 - Cost/Aturan Game):", 0.0, 1.0, 0.20, 0.05, format="%.2f")
            
        total_bobot = c_armor + c_weapon + c_physical + c_magic + c_level
        st.info(f"Total Nilai Akumulasi Bobot Saat Ini: **{total_bobot:.2f}**")
        
        if st.button("Jalankan Perhitungan WP Sekarang"):
            if total_bobot == 0:
                st.error("Total bobot tidak boleh sama dengan 0!")
            else:
                # Normalisasi Bobot Kriteria ke Desimal Berjumlah Total 1
                w_armor = c_armor / total_bobot
                w_weapon = c_weapon / total_bobot
                w_physical = c_physical / total_bobot
                w_magic = c_magic / total_bobot
                w_level = -(c_level / total_bobot) 
                
                df_wp = df.copy()
                
                # Hindari nilai nol mutlak agar fungsi pangkat matematis tidak macet
                for col in ["Armor", "Weapon", "Physical", "Magic", "Level"]:
                    df_wp[col] = df_wp[col].apply(lambda x: x if x > 0 else 0.1)
                
                # Perhitungan rumus Vektor S murni metode WP
                df_wp["Vektor_S"] = (
                    (df_wp["Armor"] ** w_armor) *
                    (df_wp["Weapon"] ** w_weapon) *
                    (df_wp["Physical"] ** w_physical) *
                    (df_wp["Magic"] ** w_magic) *
                    (df_wp["Level"] ** w_level)
                )
                
                # Perhitungan Vektor V untuk hasil perankingan akhir
                total_s = df_wp["Vektor_S"].sum()
                df_wp["Skor_Akhir"] = df_wp["Vektor_S"] / total_s if total_s != 0 else 0
                
                kolom_tampil = ["Class", "Armor", "Weapon", "Physical", "Magic", "Level", "FBoss", "Skor_Akhir"]
                hasil_akhir = df_wp[kolom_tampil].sort_values(by="Skor_Akhir", ascending=False).reset_index(drop=True)
                hasil_akhir.index = hasil_akhir.index + 1
                hasil_akhir.index.name = "Peringkat"
                
                st.markdown("### Hasil Rekomendasi Terbaik Berdasarkan Metode WP:")
                st.dataframe(hasil_akhir, use_container_width=True)