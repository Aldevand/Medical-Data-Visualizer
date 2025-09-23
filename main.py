import medical_data_visualizer
from test_modul import test_plots

# Panggil fungsi-fungsi visualisasi dari medical_data_visualizer.py
# agar plot dapat dibuat dan dikembalikan sebagai objek.
fig_cat = medical_data_visualizer.draw_cat_plot()
fig_heat = medical_data_visualizer.draw_heat_map()

# Jalankan tes otomatis untuk memverifikasi fungsionalitas.
test_plots()