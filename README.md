Medical Visualizer
🩺 Medical Data Visualizer
Proyek ini bertujuan untuk menganalisis dan memvisualisasikan data pemeriksaan medis untuk mengidentifikasi hubungan antara fitur-fitur seperti pengukuran tubuh, hasil tes darah, dan gaya hidup dengan risiko penyakit kardiovaskular. Proyek ini diselesaikan sebagai bagian dari kursus FreeCodeCamp "Data Analysis with Python".

🚀 Fitur Utama
Pembersihan dan Pra-pemrosesan Data: Mengimpor data, menghitung BMI, menormalisasi data, dan memfilter outlier untuk memastikan analisis yang akurat.

Visualisasi Data Kategorikal: Menggunakan Seaborn untuk membuat plot kategorikal yang menunjukkan distribusi fitur-fitur seperti kolesterol, glukosa, dan status merokok untuk pasien dengan dan tanpa penyakit jantung.

Visualisasi Matriks Korelasi: Menggunakan Seaborn untuk membuat heatmap yang menampilkan matriks korelasi antar semua variabel dalam dataset, membantu mengidentifikasi hubungan yang kuat.

📂 Struktur Proyek
Medical-Data-Visualizer/
├── medical_examination.csv
├── medical_data_visualizer.py
├── main.py
├── test_module.py
└── README.md
medical_examination.csv: Berkas ini adalah dataset mentah yang berisi data pemeriksaan medis.

medical_data_visualizer.py: Berisi logika inti proyek. Di sinilah semua kode untuk manipulasi data dan pembuatan visualisasi (termasuk fungsi draw_cat_plot() dan draw_heat_map()) berada.

main.py: Berfungsi sebagai eksekutor. Berkas ini memanggil fungsi-fungsi dari medical_data_visualizer.py untuk menghasilkan plot dan menjalankan tes.

test_module.py: Berisi tes otomatis yang memverifikasi bahwa kode di medical_data_visualizer.py berfungsi dengan benar sesuai dengan spesifikasi proyek.

README.md: Berkas ini, yang kamu baca, memberikan deskripsi, panduan, dan dokumentasi untuk proyek ini.

🛠️ Cara Menjalankan Proyek
Klon Repositori:

Bash

git clone https://github.com/[nama_pengguna]/Medical-Data-Visualizer.git
cd Medical-Data-Visualizer
Instal Dependensi: Pastikan kamu memiliki pandas, seaborn, dan numpy terinstal.

Bash

pip install pandas seaborn numpy
Jalankan Skrip:

Bash

python main.py
Skrip ini akan menghasilkan dua file gambar: catplot.png dan heatmap.png di direktori proyek.

📈 Hasil Visualisasi
Plot Kategorikal: Menunjukkan jumlah pasien dengan kategori tertentu (misalnya, cholesterol=1 atau smoke=1) untuk kelompok cardio=0 dan cardio=1.

Peta Panas Korelasi: Menampilkan hubungan korelasi antar variabel. Korelasi positif digambarkan dengan warna yang lebih gelap, sedangkan korelasi negatif dengan warna yang lebih terang.
