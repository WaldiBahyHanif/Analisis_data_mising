import pandas as pd
import numpy as np

# === 1. BACA DATASET ===
df = pd.read_csv('Mental_Health_and_Social_Media_Balance_Dataset.csv')

# === 2. RAPIKAN NAMA KOLOM ===
# Hilangkan tanda kurung dan angka agar nama kolom mudah digunakan
df.columns = df.columns.str.replace(r'\(.*\)', '', regex=True).str.strip()

print("--- DATA ASLI (BERSIH) ---")
print(df.head())
print("\nCek missing value awal:")
print(df.isnull().sum())

# === 3. MEMBUAT NILAI MISSING SECARA ACACAK ===
# Buat 25% data hilang untuk kolom numerik 'Age'
indeks_hilang_angka = df['Age'].sample(frac=0.25).index
df.loc[indeks_hilang_angka, 'Age'] = np.nan

# Buat 15% data hilang untuk kolom kategorikal 'Gender'
indeks_hilang_kategori = df['Gender'].sample(frac=0.15).index
df.loc[indeks_hilang_kategori, 'Gender'] = np.nan

# Buat 20% data hilang untuk kolom Sleep_Quality
indeks_hilang_sleep = df['Sleep_Quality'].sample(frac=0.13).index
df.loc[indeks_hilang_sleep, 'Sleep_Quality'] = np.nan

# Buat 20% data hilang untuk kolom Stress_Level
indeks_hilang_stress = df['Stress_Level'].sample(frac=0.07).index
df.loc[indeks_hilang_stress, 'Stress_Level'] = np.nan

index_happiness = df['Happiness_Index'].sample(frac=0.09).index
df.loc[index_happiness, 'Happiness_Index'] = np.nan

# === 4. TAMPILKAN HASIL ===
print("\n--- DATA SETELAH DIBERI MISSING VALUE ---")
print(df.head())

print("\nCek missing value baru:")
print(df.isnull().sum().sum())

df.to_csv('mental_health_with_mising_value.csv', index=False)