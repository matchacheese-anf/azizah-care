import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt


pd.set_option('display.max_rows', None)
pd.set_option('display.width', None)

# 1. Load Data
df = pd.read_csv('TGM 2020-2023_eng.csv', sep=';', decimal=',')

# Tampilkan preview data
print("Preview Data:")
print(df.head())

# 2. Clean Data
# Rename columns to match the code expectations
df = df.rename(columns={
    'Provinsi': 'wilayah',
    'Year': 'tahun',
    'Tingkat Kegemaran Membaca (Reading Interest)': 'persentase_minat_baca'
})

# Hapus baris dengan nilai kosong di kolom kunci
df = df.dropna(subset=['tahun', 'wilayah', 'persentase_minat_baca'])

# Hapus duplikat
df = df.drop_duplicates()

# Konversi kolom 'tahun' ke integer jika belum
df['tahun'] = df['tahun'].astype(int)

# Tangani outlier: Misalnya, persentase di luar 0-100
df = df[(df['persentase_minat_baca'] >= 0) & (df['persentase_minat_baca'] <= 100)]

# Tampilkan data setelah cleaning
print("\nData setelah cleaning:")
print(df.info())

# Hitung rata-rata nasional per tahun
avg_per_year = df.groupby('tahun')['persentase_minat_baca'].mean()

# Hitung perubahan rata-rata dari 2022 ke 2023
change_2022_to_2023 = avg_per_year.loc[2023] - avg_per_year.loc[2022]
percentage_change = (change_2022_to_2023 / avg_per_year.loc[2022]) * 100

# Tampilkan hasil
print(f"\nPerubahan rata-rata minat baca dari 2022 ke 2023: {percentage_change:.2f}%")

# Simpan hasil ke file CSV
df.to_csv('minat_baca_diproses.csv', index=False)
print("\nData diproses telah disimpan ke 'minat_baca_diproses.csv'")

# 3. Analisis Lanjutan
# Hitung rata-rata minat baca per tahun
rata_rata_per_tahun = df.groupby('tahun')['persentase_minat_baca'].mean()
print("\nRata-rata Minat Baca per Tahun:")
print(rata_rata_per_tahun)

# Agregasi berdasarkan wilayah dan tahun
agregat_wilayah = df.groupby(['wilayah', 'tahun'])['persentase_minat_baca'].mean().unstack()
print("\nAgregat per Wilayah:")
print(agregat_wilayah)

# Hitung perubahan dari 2022 ke 2023
if 2022 in rata_rata_per_tahun.index and 2023 in rata_rata_per_tahun.index:
    perubahan = rata_rata_per_tahun[2023] - rata_rata_per_tahun[2022]
    print(f"Perubahan rata-rata minat baca dari 2022 ke 2023: {perubahan:.2f}%")

# 4. Visualize Data
# Grafik batang rata-rata per tahun
rata_rata_per_tahun.plot(kind='bar', color=['blue', 'green'])
plt.title('Rata-rata Minat Baca Indonesia (2022 vs 2023)')
plt.ylabel('Persentase Minat Baca (%)')
plt.xlabel('Tahun')
plt.show()

# Grafik garis per wilayah (jika ada beberapa wilayah)
if not agregat_wilayah.empty:
    agregat_wilayah.plot(kind='line', marker='o')
    plt.title('Minat Baca per Wilayah (2022-2023)')
    plt.ylabel('Persentase Minat Baca (%)')
    plt.xlabel('Tahun')
    plt.legend(title='Wilayah')
    plt.show()

# 5. Export Hasil
# Simpan data yang diproses ke CSV baru
df.to_csv('minat_baca_diproses.csv', index=False)
print("\nData diproses telah disimpan ke 'minat_baca_diproses.csv'")