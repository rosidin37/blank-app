import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, date
import time

# Page configuration
st.set_page_config(
    page_title="Apa yang Bisa Saya Lakukan?",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar navigation
st.sidebar.title("📋 Menu Navigasi")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Pilih Halaman:",
    [
        "🏠 Beranda",
        "📊 Visualisasi Data",
        "🎮 Widget Interaktif",
        "📁 File & Data",
        "🖼️ Media & Grafik",
        "📝 Form & Input"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("**Aplikasi Demo Streamlit**\n\nMenampilkan berbagai kemampuan dan fitur yang tersedia.")

# Main content based on page selection
if page == "🏠 Beranda":
    st.title("🚀 Apa yang Bisa Saya Lakukan?")
    st.markdown("### Selamat datang di aplikasi demo Streamlit!")
    
    st.markdown("""
    Aplikasi ini mendemonstrasikan berbagai kemampuan yang dapat dilakukan dengan Streamlit.
    Gunakan menu di sidebar untuk menjelajahi fitur-fitur yang tersedia.
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="📊 Visualisasi", value="6+", delta="Chart Types")
        st.markdown("Berbagai jenis grafik dan visualisasi data")
    
    with col2:
        st.metric(label="🎮 Widget", value="15+", delta="Interactive")
        st.markdown("Widget interaktif untuk input pengguna")
    
    with col3:
        st.metric(label="🎨 Media", value="10+", delta="Formats")
        st.markdown("Dukungan berbagai format media")
    
    st.markdown("---")
    
    st.subheader("✨ Kemampuan Utama:")
    
    capabilities = {
        "📊 Visualisasi Data": [
            "Line charts, Area charts, Bar charts",
            "Scatter plots, Map visualizations",
            "Custom Altair/Plotly charts"
        ],
        "🎮 Widget Interaktif": [
            "Buttons, Sliders, Checkboxes",
            "Text inputs, Number inputs",
            "Date pickers, Time inputs"
        ],
        "📁 Data Handling": [
            "File upload (CSV, JSON, Excel)",
            "Data tables dengan sorting/filtering",
            "Data download dalam berbagai format"
        ],
        "🖼️ Media Display": [
            "Images (JPG, PNG, SVG)",
            "Audio & Video playback",
            "LaTeX & Code highlighting"
        ],
        "📝 Form & Layout": [
            "Forms dengan validasi",
            "Multi-column layouts",
            "Tabs, Expanders, Containers"
        ],
        "⚡ Lainnya": [
            "Progress bars & Spinners",
            "Session state management",
            "Caching untuk performa optimal"
        ]
    }
    
    col1, col2 = st.columns(2)
    
    items = list(capabilities.items())
    for i, (title, features) in enumerate(items):
        with col1 if i % 2 == 0 else col2:
            with st.expander(title, expanded=False):
                for feature in features:
                    st.markdown(f"✓ {feature}")

elif page == "📊 Visualisasi Data":
    st.title("📊 Visualisasi Data")
    st.markdown("### Berbagai cara untuk memvisualisasikan data")
    
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Line Chart", "📊 Bar Chart", "🗺️ Map", "🎯 Scatter"])
    
    with tab1:
        st.subheader("Line Chart - Data Time Series")
        chart_data = pd.DataFrame(
            np.random.randn(20, 3),
            columns=['Produk A', 'Produk B', 'Produk C']
        )
        st.line_chart(chart_data)
        st.caption("Grafik garis menampilkan trend data sepanjang waktu")
    
    with tab2:
        st.subheader("Bar Chart - Perbandingan Data")
        bar_data = pd.DataFrame(
            np.random.randn(10, 3),
            columns=['Q1', 'Q2', 'Q3']
        )
        st.bar_chart(bar_data)
        st.caption("Grafik batang untuk membandingkan nilai antar kategori")
    
    with tab3:
        st.subheader("Map - Visualisasi Geografis")
        map_data = pd.DataFrame(
            np.random.randn(100, 2) / [50, 50] + [-6.2, 106.8],
            columns=['lat', 'lon']
        )
        st.map(map_data)
        st.caption("Peta interaktif menampilkan data lokasi (contoh: area Jakarta)")
    
    with tab4:
        st.subheader("Scatter Plot - Korelasi Data")
        scatter_data = pd.DataFrame({
            'x': np.random.randn(50),
            'y': np.random.randn(50),
            'size': np.random.randint(10, 100, 50)
        })
        st.scatter_chart(scatter_data, x='x', y='y', size='size')
        st.caption("Scatter plot untuk melihat hubungan antar variabel")

elif page == "🎮 Widget Interaktif":
    st.title("🎮 Widget Interaktif")
    st.markdown("### Berbagai widget untuk interaksi pengguna")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Input Widget")
        
        text_input = st.text_input("📝 Text Input", "Ketik sesuatu...")
        st.write(f"Anda mengetik: {text_input}")
        
        number = st.number_input("🔢 Number Input", min_value=0, max_value=100, value=50)
        st.write(f"Nilai: {number}")
        
        slider = st.slider("🎚️ Slider", 0, 100, 50)
        st.write(f"Slider value: {slider}")
        
        select = st.selectbox("📋 Select Box", ["Pilihan 1", "Pilihan 2", "Pilihan 3"])
        st.write(f"Dipilih: {select}")
        
        multiselect = st.multiselect(
            "✅ Multi Select",
            ["Apel", "Jeruk", "Mangga", "Pisang"],
            ["Apel"]
        )
        st.write(f"Dipilih: {', '.join(multiselect)}")
    
    with col2:
        st.subheader("Button & Checkbox")
        
        if st.button("🔘 Klik Saya!"):
            st.success("✅ Button diklik!")
            st.balloons()
        
        checkbox = st.checkbox("☑️ Checkbox", value=False)
        if checkbox:
            st.info("✓ Checkbox dicentang")
        
        radio = st.radio("🔘 Radio Button", ["Opsi A", "Opsi B", "Opsi C"])
        st.write(f"Dipilih: {radio}")
        
        toggle = st.toggle("🔄 Toggle Switch")
        if toggle:
            st.success("Toggle ON")
        else:
            st.error("Toggle OFF")
        
        st.subheader("Date & Time")
        
        date_input = st.date_input("📅 Pilih Tanggal", date.today())
        st.write(f"Tanggal: {date_input}")
        
        time_input = st.time_input("⏰ Pilih Waktu", datetime.now().time())
        st.write(f"Waktu: {time_input}")

elif page == "📁 File & Data":
    st.title("📁 File & Data")
    st.markdown("### Upload, tampilkan, dan download data")
    
    st.subheader("📤 Upload File")
    uploaded_file = st.file_uploader("Pilih file CSV atau text", type=['csv', 'txt'])
    
    if uploaded_file is not None:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
            st.success(f"✅ File '{uploaded_file.name}' berhasil diupload!")
            
            st.subheader("📊 Preview Data")
            st.dataframe(df, use_container_width=True)
            
            st.subheader("📈 Statistik Data")
            st.write(df.describe())
        else:
            content = uploaded_file.read().decode('utf-8')
            st.text_area("Isi File", content, height=200)
    
    st.markdown("---")
    
    st.subheader("💾 Sample Data & Download")
    
    # Create sample data
    sample_df = pd.DataFrame({
        'Nama': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
        'Usia': [25, 30, 35, 28, 32],
        'Kota': ['Jakarta', 'Bandung', 'Surabaya', 'Medan', 'Yogyakarta'],
        'Gaji': [5000000, 6000000, 7000000, 5500000, 6500000]
    })
    
    st.dataframe(sample_df, use_container_width=True)
    
    # Download buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        csv = sample_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name='sample_data.csv',
            mime='text/csv'
        )
    
    with col2:
        json_data = sample_df.to_json(orient='records', indent=2).encode('utf-8')
        st.download_button(
            label="📥 Download JSON",
            data=json_data,
            file_name='sample_data.json',
            mime='application/json'
        )
    
    with col3:
        text_data = sample_df.to_string()
        st.download_button(
            label="📥 Download TXT",
            data=text_data,
            file_name='sample_data.txt',
            mime='text/plain'
        )

elif page == "🖼️ Media & Grafik":
    st.title("🖼️ Media & Grafik")
    st.markdown("### Menampilkan berbagai jenis media dan konten")
    
    tab1, tab2, tab3 = st.tabs(["🎨 Grafik", "💻 Code", "📐 LaTeX"])
    
    with tab1:
        st.subheader("Warna & Grafik")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.color_picker("Pilih Warna", "#00ff00")
        with col2:
            st.write("**Progress Bar:**")
            progress_bar = st.progress(0)
            for i in range(100):
                time.sleep(0.01)
                progress_bar.progress(i + 1)
            st.success("✅ Selesai!")
        with col3:
            st.write("**Spinner:**")
            with st.spinner("Loading..."):
                time.sleep(2)
            st.success("✅ Done!")
    
    with tab2:
        st.subheader("Syntax Highlighting")
        
        code = '''def hello_world():
    """Function untuk menyapa dunia"""
    print("Hello, World!")
    return True

# Panggil function
result = hello_world()
'''
        st.code(code, language='python')
        
        st.markdown("**Inline code:** Gunakan `st.write()` untuk menampilkan output")
    
    with tab3:
        st.subheader("LaTeX & Mathematical Expressions")
        
        st.latex(r'''
        E = mc^2
        ''')
        
        st.latex(r'''
        \int_{0}^{\infty} x^2 dx = \frac{1}{3}x^3 \Big|_{0}^{\infty}
        ''')
        
        st.latex(r'''
        \sum_{i=1}^{n} i = \frac{n(n+1)}{2}
        ''')

elif page == "📝 Form & Input":
    st.title("📝 Form & Input")
    st.markdown("### Form untuk mengumpulkan input pengguna")
    
    with st.form("my_form"):
        st.subheader("📋 Formulir Pendaftaran")
        
        col1, col2 = st.columns(2)
        
        with col1:
            nama = st.text_input("Nama Lengkap *", placeholder="John Doe")
            email = st.text_input("Email *", placeholder="john@example.com")
            telp = st.text_input("Nomor Telepon", placeholder="+62 xxx")
        
        with col2:
            umur = st.number_input("Umur", min_value=0, max_value=120, value=25)
            gender = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan", "Lainnya"])
            kota = st.text_input("Kota", placeholder="Jakarta")
        
        hobi = st.multiselect(
            "Hobi (pilih minimal 1)",
            ["Membaca", "Olahraga", "Musik", "Traveling", "Gaming", "Memasak"]
        )
        
        pesan = st.text_area("Pesan/Catatan", placeholder="Tulis pesan Anda di sini...", height=100)
        
        agree = st.checkbox("Saya setuju dengan syarat dan ketentuan *")
        
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            submitted = st.form_submit_button("✅ Submit", use_container_width=True)
        with col2:
            reset = st.form_submit_button("🔄 Reset", use_container_width=True)
    
    if submitted:
        if not nama or not email or not agree:
            st.error("❌ Mohon lengkapi field yang wajib diisi (bertanda *)")
        else:
            st.success("✅ Form berhasil disubmit!")
            
            st.subheader("📊 Data yang Disubmit:")
            data = {
                "Nama": nama,
                "Email": email,
                "Telepon": telp if telp else "-",
                "Umur": umur,
                "Jenis Kelamin": gender,
                "Kota": kota if kota else "-",
                "Hobi": ", ".join(hobi) if hobi else "-",
                "Pesan": pesan if pesan else "-"
            }
            
            for key, value in data.items():
                st.write(f"**{key}:** {value}")
            
            st.balloons()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Dibuat dengan ❤️ menggunakan Streamlit</p>
    <p><small>Aplikasi demo untuk menampilkan berbagai kemampuan Streamlit</small></p>
</div>
""", unsafe_allow_html=True)
