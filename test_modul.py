import unittest
import pandas as pd
import medical_data_visualizer
import os
# Class untuk menjalankan tes
class MedicalDataVisualizerTest(unittest.TestCase):
    def setUp(self):
        # Memuat data untuk tes
        self.df = pd.read_csv('medical_examination.csv')
        self.df_cat = medical_data_visualizer.draw_cat_plot()
        self.df_heat = medical_data_visualizer.draw_heat_map()

    def test_overweight_column(self):
        # Tes apakah kolom 'overweight' sudah ditambahkan dengan benar
        expected_values = [0, 1, 0, 1, 0]
        actual_values = list(medical_data_visualizer.df['overweight'].head())
        self.assertEqual(actual_values, expected_values)

    def test_cholesterol_gluc_normalization(self):
        # Tes apakah normalisasi cholesterol dan gluc sudah benar
        self.assertIn(0, medical_data_visualizer.df['cholesterol'].unique())
        self.assertIn(1, medical_data_visualizer.df['cholesterol'].unique())
        self.assertIn(0, medical_data_visualizer.df['gluc'].unique())
        self.assertIn(1, medical_data_visualizer.df['gluc'].unique())

    def test_cat_plot_saved(self):
        # Tes apakah catplot.png sudah disimpan
        self.assertTrue(os.path.exists('catplot.png'))

    def test_heat_map_saved(self):
        # Tes apakah heatmap.png sudah disimpan
        self.assertTrue(os.path.exists('heatmap.png'))

    def test_heat_map_size(self):
        # Tes apakah ukuran heatmap sudah benar
        self.assertEqual(self.df_heat.get_size_inches().tolist(), [12, 12])

# Fungsi untuk menjalankan tes
def test_plots():
    suite = unittest.TestLoader().loadTestsFromTestCase(MedicalDataVisualizerTest)
    unittest.TextTestRunner(verbosity=2).run(suite)

if __name__ == '__main__':
    test_plots()