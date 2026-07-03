import json

notebook = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Analisis Sentimen Program Koperasi Desa Merah Putih (KDMP)\n",
    "\n",
    "Dataset ini berisi komentar TikTok publik terkait program Koperasi Desa Merah Putih (KDMP). Goals dari notebook ini adalah:\n",
    "1. Melakukan preprocessing dan cleaning data komentar (menghilangkan slang, emoji, dll)\n",
    "2. Membuat Word Cloud untuk melihat kata-kata yang sering muncul\n",
    "3. Melakukan Analisis Sentimen (Positif vs Negatif) terhadap kolom komentar\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "import re\n",
    "import matplotlib.pyplot as plt\n",
    "from wordcloud import WordCloud\n",
    "\n",
    "# Pastikan package-package berikut sudah terinstall:\n",
    "# !pip install pandas numpy matplotlib wordcloud transformers torch\n",
    "try:\n",
    "    from transformers import pipeline\n",
    "except ImportError:\n",
    "    print(\"Transformers library is not installed. Please install it using: !pip install transformers\")"
   ],
   "outputs": []
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 1. Load Dataset\n",
    "\n",
    "Kita memuat dataset `KDMP.json` (atau `KDMP.xlsx`) yang berada di dalam folder `data/`."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "source": [
    "# Load dataset JSON\n",
    "import os\n",
    "file_path_json = 'data/KDMP.json'\n",
    "file_path_xlsx = 'data/KDMP.xlsx'\n",
    "\n",
    "if os.path.exists(file_path_json):\n",
    "    try:\n",
    "        df = pd.read_json(file_path_json)\n",
    "    except ValueError:\n",
    "        # Jika JSON lines\n",
    "        df = pd.read_json(file_path_json, lines=True)\n",
    "elif os.path.exists(file_path_xlsx):\n",
    "    df = pd.read_excel(file_path_xlsx)\n",
    "else:\n",
    "    print(\"Dataset tidak ditemukan.\")\n",
    "\n",
    "print(\"Shape dataset:\", df.shape)\n",
    "df.head()"
   ],
   "outputs": []
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 2. Preprocessing & Data Cleaning\n",
    "\n",
    "Komentar TikTok sering mengandung emoji, karakter spesial, typo, dan huruf kapital yang tidak konsisten. Teks yang *noisy* ini akan dibersihkan agar analisis lebih akurat."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "source": [
    "def clean_text(text):\n",
    "    if pd.isna(text):\n",
    "        return \"\"\n",
    "    text = str(text).lower()  # Lowercase\n",
    "    text = re.sub(r'@[A-Za-z0-9_]+', '', text)  # Hapus mention @user\n",
    "    text = re.sub(r'#[A-Za-z0-9_]+', '', text)  # Hapus hashtag\n",
    "    text = re.sub(r'https?:\\/\\/\\S+', '', text)  # Hapus link (URL)\n",
    "    text = re.sub(r'\\d+', '', text)  # Hapus angka\n",
    "    text = re.sub(r'[^\\w\\s]', '', text)  # Hapus karakter spesial dan emoji\n",
    "    text = re.sub(r'\\s+', ' ', text).strip()  # Hapus spasi berlebih\n",
    "    return text\n",
    "\n",
    "# Aplikasikan fungsi cleaning pada kolom comment\n",
    "df['cleaned_comment'] = df['comment'].apply(clean_text)\n",
    "\n",
    "# Tampilkan perbandingan sebelum dan sesudah dibersihkan\n",
    "df[['comment', 'cleaned_comment']].head(10)"
   ],
   "outputs": []
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 3. Word Cloud\n",
    "\n",
    "Berikut ini visualisasi *Word Cloud* untuk melihat kata-kata yang paling sering muncul dari komentar netizen terkait Koperasi Desa Merah Putih."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "source": [
    "# Gabungkan semua komentar bersih menjadi satu string panjang\n",
    "all_comments = ' '.join(df['cleaned_comment'].tolist())\n",
    "\n",
    "# Generate WordCloud\n",
    "wordcloud = WordCloud(width=800, height=400, background_color='white', max_words=200, colormap='inferno').generate(all_comments)\n",
    "\n",
    "plt.figure(figsize=(12, 6))\n",
    "plt.imshow(wordcloud, interpolation='bilinear')\n",
    "plt.axis('off')\n",
    "plt.title('Word Cloud - Komentar KDMP', fontsize=16)\n",
    "plt.show()"
   ],
   "outputs": []
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 4. Analisis Sentimen\n",
    "\n",
    "Untuk mendapatkan sentimen (Positif / Negatif) terhadap program KDMP, kita dapat memanfaatkan model pre-trained Bahasa Indonesia (`w11wo/indonesian-roberta-base-sentiment-classifier`) dari Hugging Face.\n",
    "\n",
    "*Catatan: Jika dataset sangat besar (ratusan ribu baris), disarankan melakukan inferensi pada subset/sampel data terlebih dahulu agar tidak terlalu lama jika tidak menggunakan GPU.*"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "source": [
    "# Menggunakan pipeline sentiment-analysis dari huggingface transformers\n",
    "try:\n",
    "    # Inisialisasi Model\n",
    "    sentiment_model = pipeline(\"sentiment-analysis\", model=\"w11wo/indonesian-roberta-base-sentiment-classifier\")\n",
    "    \n",
    "    # Untuk demonstrasi agar cepat, kita ambil subset 1000 sampel data pertama.\n",
    "    # (Ganti menjadi sample_df = df.copy() untuk menjalankan pada seluruh data)\n",
    "    sample_df = df.head(1000).copy()\n",
    "    \n",
    "    def get_sentiment(text):\n",
    "        if len(text.strip()) == 0:\n",
    "            return \"neutral\" # Jika kosong\n",
    "        \n",
    "        # Prediksi (batas teks 512 token)\n",
    "        res = sentiment_model(text[:512])[0]\n",
    "        return res['label']\n",
    "    \n",
    "    print(\"Memulai prediksi sentimen pada sampel data...\")\n",
    "    sample_df['sentiment'] = sample_df['cleaned_comment'].apply(get_sentiment)\n",
    "    \n",
    "    # Menampilkan hasil distribusi sentimen\n",
    "    sentiment_counts = sample_df['sentiment'].value_counts()\n",
    "    print(\"\\nDistribusi Sentimen:\")\n",
    "    print(sentiment_counts)\n",
    "    \n",
    "    # Visualisasi Bar Chart\n",
    "    plt.figure(figsize=(7, 5))\n",
    "    colors = ['green' if x == 'positive' else 'red' if x == 'negative' else 'gray' for x in sentiment_counts.index]\n",
    "    sentiment_counts.plot(kind='bar', color=colors)\n",
    "    plt.title('Distribusi Sentimen Komentar KDMP', fontsize=14)\n",
    "    plt.xlabel('Kategori Sentimen', fontsize=12)\n",
    "    plt.ylabel('Jumlah Komentar', fontsize=12)\n",
    "    plt.xticks(rotation=0)\n",
    "    plt.show()\n",
    "    \n",
    "    # Simpan hasil sentimen ke file CSV jika diperlukan\n",
    "    # sample_df.to_csv('data/KDMP_sentiment_result.csv', index=False)\n",
    "    \n",
    "except Exception as e:\n",
    "    print(\"Terjadi kesalahan saat memproses model:\", e)\n",
    "    print(\"Pastikan koneksi internet ada atau library transformers telah terinstal.\")"
   ],
   "outputs": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.8.0"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 4
}

with open("sentiment_analysis.ipynb", "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)
