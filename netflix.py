# 1. Import Library
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Styling visual
sns.set(style="whitegrid", palette="muted")
plt.rcParams["figure.figsize"] = (10,6)

# 2. Load Dataset
df = pd.read_csv("netflix_titles.csv")
print("Ukuran dataset:", df.shape)
df.head()

# 3. Data Overview
print("\n=== Info Dataset ===")
print(df.info())

print("\n=== Missing Values ===")
print(df.isnull().sum())

print("\n=== Statistik Deskriptif (Numerical) ===")
print(df.describe())

print("\n=== Statistik Deskriptif (Categorical) ===")
print(df.describe(include='object'))

# 4. Data Cleaning
# Mengisi missing value pada 'country' dengan "Unknown"
df["country"].fillna("Unknown", inplace=True)

# Mengisi missing value pada 'rating' dengan modus
df["rating"].fillna(df["rating"].mode()[0], inplace=True)

# Menghapus duplikasi jika ada
df.drop_duplicates(inplace=True)

# 5. Univariate Analysis
# Distribusi Movies vs TV Shows
sns.countplot(x="type", data=df)
plt.title("Distribusi Movies vs TV Shows")
plt.show()

# Top 10 negara dengan konten terbanyak
top_countries = df["country"].value_counts().head(10)
sns.barplot(x=top_countries.values, y=top_countries.index)
plt.title("Top 10 Negara dengan Konten Terbanyak di Netflix")
plt.xlabel("Jumlah Konten")
plt.show()

# Distribusi Rating
sns.countplot(y="rating", data=df, order=df["rating"].value_counts().index)
plt.title("Distribusi Rating Netflix")
plt.show()

# 6. Bivariate Analysis
# Jumlah konten per tahun
df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce")
content_per_year = df["release_year"].value_counts().sort_index()

sns.lineplot(x=content_per_year.index, y=content_per_year.values)
plt.title("Jumlah Konten Netflix per Tahun Rilis")
plt.xlabel("Tahun")
plt.ylabel("Jumlah Konten")
plt.show()

# Distribusi jenis konten per negara (Top 5 negara)
top5 = df["country"].value_counts().head(5).index
sns.countplot(x="country", hue="type", data=df[df["country"].isin(top5)])
plt.title("Distribusi Movies vs TV Shows di Top 5 Negara")
plt.show()

# 7. Insight Sederhana
print("\n=== Insight Awal ===")
print("1. Jumlah Movies lebih banyak dibanding TV Shows di Netflix.")
print("2. Amerika Serikat mendominasi konten terbanyak.")
print("3. Rating TV-MA dan TV-14 adalah yang paling sering muncul.")
print("4. Produksi konten Netflix meningkat signifikan sejak 2010-an.")
