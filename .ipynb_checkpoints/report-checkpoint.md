# Analisis Sentimen Program Koperasi Desa/Kelurahan Merah Putih (KDMP)

## Background
Program "Koperasi Desa/Kelurahan Merah Putih" (KDMP) merupakan program baru dari pemerintah Indonesia. Masyarakat memberikan beragam opini mengenai program ini melalui berbagai platform media sosial, salah satunya adalah TikTok. Laporan ini disusun untuk mengevaluasi bagaimana sentimen dan respons publik terhadap program ini berdasarkan komentar-komentar yang dikumpulkan.

## Purposes
Tujuan dari analisis ini adalah:
1. Melakukan tahapan preprocessing dan pembersihan data komentar TikTok terkait program KDMP (seperti menghapus mention, emoji, hashtag, dll).
2. Membuat visualisasi Word Cloud untuk mengidentifikasi kata-kata dan topik utama yang sering muncul dalam komentar.
3. Melakukan prediksi Analisis Sentimen (Positif, Netral, dan Negatif) pada data tersebut.

## Methods
Dataset yang digunakan berasal dari kumpulan komentar TikTok publik (dalam format JSON atau XLSX) yang terletak pada direktori data. Tahapan analisis meliputi:
- **Data Preprocessing**: Pembersihan teks yang meliputi normalisasi ke huruf kecil (lowercase), serta penghapusan tagar (hashtag), mention, URL, karakter spesial, dan spasi yang tidak relevan.
- **Visualisasi Teks**: Membangun visualisasi *Word Cloud* menggunakan kumpulan teks bersih guna menemukan kata kunci utama.
- **Prediksi Sentimen**: Memanfaatkan model transformer NLP pre-trained khusus bahasa Indonesia, yakni `w11wo/indonesian-roberta-base-sentiment-classifier` dari Hugging Face untuk menentukan sentimen setiap komentar (Negatif, Netral, Positif).

## Result and Discussion
Dalam percobaan prediksi sentimen dengan sampel 1000 data komentar pertama, didapatkan distribusi sebagai berikut:
- **Negative (Negatif)**: 524 komentar
- **Neutral (Netral)**: 320 komentar
- **Positive (Positif)**: 156 komentar

Berikut adalah visualisasi *Word Cloud* dari kata-kata yang banyak digunakan oleh netizen:
![Word Cloud](/home/alchemista/projects/kdkmp-sentiment/wordcloud.png)

Berikut adalah grafik distribusi hasil sentimen:
![Sentiment Analysis](/home/alchemista/projects/kdkmp-sentiment/sentiment.png)

**Diskusi**:
Hasil prediksi dari model menunjukkan bahwa lebih dari setengah sampel komentar (sekitar 52.4%) bersentimen negatif. Sedangkan komentar bersentimen positif berada pada proporsi paling kecil. Hal ini mengindikasikan bahwa persepsi publik (khususnya pengguna TikTok) cenderung meragukan, pesimis, atau kurang menyetujui detail/program Koperasi Desa Merah Putih pada saat diluncurkan.

## Conclusion
Dari hasil analisis sentimen di atas, dapat disimpulkan bahwa program "Koperasi Desa/Kelurahan Merah Putih" saat ini mendapat respons yang sebagian besar negatif dari publik pengguna TikTok. Pemerintah dan pihak penyelenggara perlu mempertimbangkan evaluasi kembali dalam hal komunikasi publik, pelaksanaan, maupun kejelasan informasi agar program ini dapat diterima dengan lebih baik oleh masyarakat dan sentimen publik dapat lebih positif di kemudian hari.
