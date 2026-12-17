# RAG Parameter Exploration

Repository ini adalah hasil pengerjaan tugas **RAG Parameter Exploration**,
berbasis aplikasi RAG dari repository
[arifian853/rag-app](https://github.com/arifian853/rag-app). Aplikasi tidak
dibuat dari awal; yang dilakukan adalah menjalankan aplikasi tersebut lalu
mengubah satu parameter dalam satu eksperimen untuk melihat pengaruhnya
terhadap retrieval dan jawaban LLM.

## Informasi Eksperimen

Nama PDF: `panduan-umkm-go-digital.pdf` (tersedia di folder `docs/`)

Jumlah halaman PDF: 5 halaman

Isi / topik PDF secara singkat: Panduan UMKM Go Digital — mendaftarkan usaha
ke Google Business Profile dan proses verifikasinya, pembayaran QRIS
termasuk biaya MDR usaha mikro, mengelola ulasan pelanggan di Google,
melayani pelanggan dengan WhatsApp Business, serta pencatatan keuangan dan
keamanan akun digital usaha.

## Pertanyaan Pengujian

### Pertanyaan 1

Apa saja langkah mendaftarkan usaha ke Google Business Profile dan berapa lama proses verifikasinya?

### Pertanyaan 2

Berapa biaya MDR QRIS untuk usaha mikro dan apa saja manfaat QRIS bagi UMKM?

Pertanyaan 1 digunakan sebagai pertanyaan utama pada seluruh eksperimen
parameter. Pertanyaan 2 digunakan sebagai validasi pada konfigurasi baseline
dan konfigurasi final.

## Baseline Configuration

- Temperature: 0.2
- TOP_K: 4
- Chunk Size: 100
- Chunk Overlap: 20
- Embedding Model: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`
- LLM Model: `openai/gpt-oss-120b` melalui Groq API

Hasil ingestion baseline: 5 halaman
terbaca, **chunks_stored = 33**.

Jawaban baseline Pertanyaan 1:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**

1. Buka situs **google.com/business** dan masuk dengan akun Google yang khusus dipakai untuk usaha (bukan akun pribadi).  
2. Klik tombol **“Kelola sekarang”** dan isi nama usaha persis seperti yang tertera pada papan nama toko.  
3. Lengkapi profil dengan informasi penting: kategori usaha, alamat, jam operasional, nomor telepon, foto produk, serta tautan pemesanan.  
4. Unggah foto‑foto berkualitas tinggi (tampilan depan toko, interior, produk unggulan, menu atau harga).  
5. Lakukan **verifikasi kepemilikan** usaha agar profil dapat dipublikasikan dan dikelola penuh.  

*(Sumber: panduan‑umkm‑go‑digital.pdf, hal 1)*  

**Berapa lama proses verifikasinya?**  
Informasi mengenai durasi proses verifikasi tidak tercantum dalam dokumen yang diberikan.  

*(Jawaban berdasarkan konteks yang tersedia.)*

Sources / Similarity Score baseline Pertanyaan 1:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Jawaban baseline Pertanyaan 2:

**Biaya MDR QRIS untuk usaha mikro**  
- **0,3 %** dari nilai transaksi.  
- Untuk transaksi **hingga Rp 100.000**, MDR **0 %** (bebas biaya).  
*(Sumber: panduan‑umkm‑go‑digital.pdf, hal 2)*  

**Manfaat QRIS bagi UMKM**  
1. **Praktis & higienis** – tidak perlu menyiapkan uang kembalian dan mengurangi kontak fisik uang tunai.  
2. **Kemudahan pembayaran** – pelanggan cukup memindai kode QR, memasukkan nominal, dan pembayaran langsung tercatat ke rekening atau saldo merchant.  
*(Sumber: panduan‑umkm‑go‑digital.pdf, hal 2)*

Sources / Similarity Score baseline Pertanyaan 2:

- `panduan-umkm-go-digital.pdf` halaman 2 — similarity score 0.7354

## Experiment 1 - Temperature

Pertanyaan yang sama (Pertanyaan 1), PDF yang sama, dan parameter retrieval
yang sama (TOP_K = 4, CHUNK_SIZE = 100, CHUNK_OVERLAP = 20). Hanya
temperature yang berubah. Temperature tidak membutuhkan ingestion ulang.

### Temperature = 0.0

Actual Output:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**

1. Buka situs **google.com/business** dan masuk dengan akun Google yang khusus untuk usaha (bukan akun pribadi). – *panduan‑umkm‑go‑digital.pdf, hal 1*  
2. Klik tombol **“Kelola sekarang”** dan isi **nama usaha** persis seperti yang tertera di papan nama toko. – *hal 1*  
3. Lengkapi profil dengan data penting: kategori, alamat, jam operasional, nomor telepon, foto produk, dan tautan pemesanan. – *hal 1*  
4. **Unggah foto berkualitas** (tampilan depan toko, interior, produk unggulan, menu atau harga). – *hal 1*  
5. **Lakukan verifikasi** kepemilikan usaha agar profil dapat dipublikasikan dan dikelola penuh. – *hal 1*  

**Berapa lama proses verifikasinya?**  
Informasi tentang durasi proses verifikasi tidak terdapat dalam dokumen yang diunggah.  

*Jawaban di atas diambil dari panduan‑umkm‑go‑digital.pdf (hal 1).*

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: Jawaban paling rapi dan terstruktur (121 kata). Langkah-langkah
disajikan berurutan dengan sitasi halaman yang konsisten. Namun lama
verifikasi tetap tidak terjawab karena chunk yang memuat informasi itu tidak
masuk ke konteks hasil retrieval, bukan karena temperature.

### Temperature = 0.2

Actual Output:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**  
1. Buka situs **google.com/business** dan masuk dengan akun Google khusus usaha (bukan akun pribadi). – *panduan‑umkm‑go‑digital.pdf, hlm 1*  
2. Klik tombol **Kelola sekarang** dan isi nama usaha persis seperti yang tertera pada papan nama toko. – *panduan‑umkm‑go‑digital.pdf, hlm 1*  
3. (Langkah‑lanjutan tidak tercantum dalam dokumen yang diberikan.)  
4. (Langkah‑lanjutan tidak tercantum dalam dokumen yang diberikan.)  
5. (Langkah‑lanjutan tidak tercantum dalam dokumen yang diberikan.)  
6. Unggah foto berkualitas baik: tampak depan toko, interior, produk unggulan, serta daftar menu atau harga. – *panduan‑umkm‑go‑digital.pdf, hlm 1*  
7. Lakukan **verifikasi kepemilikan usaha** agar profil dapat dipublikasikan dan dikelola penuh. – *panduan‑umkm‑go‑digital.pdf, hlm 1*  

**Berapa lama proses verifikasinya?**  
Informasi mengenai durasi proses verifikasi tidak terdapat dalam dokumen yang diunggah.  

*Jawaban di atas hanya menggunakan informasi yang ada dalam sumber yang diberikan.*

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: Jawaban sedikit lebih panjang (133 kata), tetapi muncul baris
placeholder "(Langkah-lanjutan tidak tercantum dalam dokumen yang diberikan.)"
yang diulang tiga kali. Isi faktualnya sama dengan temperature 0.0, hanya
wording dan kerapian formatnya yang berubah.

### Temperature = 0.8

Actual Output:

Berikut langkah‑langkah mendaftarkan usaha ke **Google Business Profile** menurut panduan:

1. Buka situs **google.com/business** dan masuk dengan akun Google yang khusus untuk usaha (bukan akun pribadi).【panduan-umkm-go-digital.pdf | Page: 1】  
2. Klik tombol **“Kelola sekarang”** dan isi nama usaha persis seperti yang tertera di papan nama toko.【panduan-umkm-go-digital.pdf | Page: 1】  
3. (Langkah‑langkah selanjutnya tidak dirinci di dokumen, tetapi…)  
4. **Langkah keenam:** unggah foto berkualitas baik (tampilan depan toko, interior, produk unggulan, dll.).【panduan-umkm-go-digital.pdf | Page: 1】  
5. **Langkah terakhir:** lakukan **verifikasi kepemilikan usaha** agar profil dapat dipublikasikan dan dikelola penuh.【panduan-umkm-go-digital.pdf | Page: 1】

**Berapa lama proses verifikasinya?**  
Dokumen yang diberikan tidak menyebutkan estimasi waktu atau lama proses verifikasi. Jadi informasi tersebut tidak ditemukan dalam sumber yang diunggah.

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: Gaya bahasa dan format sitasi berubah (115 kata, sitasi bergaya
``), ada frasa sisipan "tetapi…" yang terasa lebih bebas.
Informasi faktual yang disampaikan tetap sama dan tidak ada fakta baru yang
mengarang, tetapi formatnya paling tidak konsisten dibanding dua nilai lain.

### Kesimpulan Experiment Temperature

Perubahan paling terlihat adalah wording, panjang, dan format jawaban.
Sources dan similarity score identik di ketiga nilai (halaman 1 skor 0.7801,
halaman 5 skor 0.5625), membuktikan temperature tidak memengaruhi retrieval
sama sekali; temperature hanya memengaruhi generation. Untuk aplikasi RAG
yang jawabannya harus faktual dan konsisten, temperature 0.0 paling cocok
pada eksperimen ini karena hasilnya paling rapi dan stabil.

## Experiment 2 - TOP_K

Temperature = 0.2, CHUNK_SIZE = 100, CHUNK_OVERLAP = 20. Hanya TOP_K yang
berubah.

### TOP_K = 1

Actual Output:

Langkah‑langkah mendaftarkan usaha ke Google Business Profile :

1. Buka situs **google.com/business** dan masuk dengan akun Google yang khusus dipakai untuk usaha (bukan akun pribadi).  
2. Klik tombol **“Kelola sekarang”** dan isi nama usaha persis seperti yang tertera pada papan nama toko, supaya pelanggan tidak bingung.  

**Berapa lama proses verifikasinya?**  
Informasi tentang durasi proses verifikasi tidak terdapat dalam dokumen yang diunggah.  

*Source: panduan‑umkm‑go‑digital.pdf, halaman 1.*

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801

Observation: Konteks hanya satu chunk halaman 1 (skor 0.7801). Jawaban paling
pendek (65 kata) dan hanya memuat dua langkah pertama; langkah berikutnya
dan lama verifikasi tidak terjawab karena informasinya tidak ada di konteks.

### TOP_K = 4

Actual Output:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**

1. Buka situs **google.com/business** dan masuk dengan akun Google khusus usaha (bukan akun pribadi). – *panduan‑umkm‑go‑digital.pdf, hlm 1*  
2. Klik tombol **Kelola sekarang** dan isi nama usaha persis seperti yang tertera di papan nama toko. – *hlm 1*  
3. Lengkapi profil dengan kategori, alamat, jam operasional, nomor telepon, foto produk, dan tautan pemesanan. – *hlm 1*  
4. Unggah foto berkualitas (tampak depan toko, interior, produk unggulan, menu/harga). – *hlm 1*  
5. Lakukan **verifikasi kepemilikan** usaha agar profil dapat dipublikasikan dan dikelola penuh. – *hlm 1*  

**Berapa lama proses verifikasinya?**  
Informasi tentang durasi proses verifikasi tidak terdapat dalam dokumen yang diunggah.  

*Referensi: panduan‑umkm‑go‑digital.pdf, halaman 1.*

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: Jawaban lebih lengkap (111 kata), langkah pendaftaran tersaji
utuh sampai verifikasi. Tetapi lama verifikasi masih belum terjawab, dan
salah satu chunk yang terambil berasal dari halaman 5 (skor 0.5625) yang
sebenarnya kurang relevan dengan pertanyaan.

### TOP_K = 8

Actual Output:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**

1. Buka situs **google.com/business** dan masuk dengan akun Google khusus usaha (bukan akun pribadi).【panduan-umkm-go-digital.pdf | Page 1】  
2. Klik tombol **“Kelola sekarang”** dan isi nama usaha persis seperti yang tertera pada papan nama toko.【panduan-umkm-go-digital.pdf | Page 1】  
3. Lengkapi profil dengan kategori, alamat, jam operasional, nomor telepon, foto produk, dll. (profil lengkap mencakup nama, kategori, alamat, jam, telepon, foto, tautan pemesanan).【panduan-umkm-go-digital.pdf | Page 1】  
4. **Langkah keenam** – unggah foto berkualitas (tampak depan toko, interior, produk unggulan, menu atau harga).【panduan-umkm-go-digital.pdf | Page 1】  
5. Lakukan **verifikasi kepemilikan usaha** agar profil dapat dipublikasikan dan dikelola penuh.【panduan-umkm-go-digital.pdf | Page 1】

**Berapa lama proses verifikasinya?**

- **Verifikasi video** (metode paling umum): 3 – 5 hari kerja sejak video dikirim.【panduan-umkm-go-digital.pdf | Page 1】  
- **Verifikasi lewat panggilan telepon atau SMS**: waktu lebih singkat, tergantung jenis usaha (tidak disebutkan angka pasti).  
- **Verifikasi lewat kartu pos** (kode verifikasi dikirim ke alamat usaha): 5 – 14 hari.【panduan-umkm-go-digital.pdf | Page 1】

Jadi, proses pendaftaran meliputi lima langkah utama di atas, dan verifikasi biasanya memakan **3‑5 hari kerja** bila menggunakan video, atau **5‑14 hari** bila menggunakan kartu pos.

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625
- `panduan-umkm-go-digital.pdf` halaman 3 — similarity score 0.5374

Observation: Jawaban paling lengkap (187 kata) dan satu-satunya yang berhasil
menjawab lama verifikasi: verifikasi video 3–5 hari kerja dan kartu pos
5–14 hari. Chunk berisi informasi durasi verifikasi baru masuk konteks pada
TOP_K = 8. Konsekuensinya, konteks juga memuat chunk kurang relevan dari
halaman 5 dan 3, serta jawaban menjadi lebih panjang.

### Kesimpulan Experiment TOP_K

Pada PDF dan pertanyaan ini, TOP_K yang lebih besar menghasilkan jawaban
yang lebih baik dan lengkap. Namun TOP_K besar tidak selalu lebih baik:
konteks bertambah panjang, biaya token naik, dan chunk yang kurang relevan
ikut masuk sehingga berpotensi mengaburkan jawaban. TOP_K = 8 paling cocok
untuk PDF ini karena informasi yang dibutuhkan tersebar di beberapa chunk,
tetapi nilai ini perlu diuji ulang untuk dokumen lain.

## Experiment 3 - Chunk Size

CHUNK_OVERLAP = 20 untuk seluruh percobaan. Setiap perubahan chunk size
diikuti penghentian server, penghapusan folder `qdrant_data/`, restart, dan
ingestion ulang PDF yang sama.

### Chunk Size = 50

Chunks Stored: 73

Actual Output:

Langkah‑langkah mendaftarkan usaha ke **Google Business Profile** yang tercantum dalam dokumen adalah:

1. Buka situs **google.com/business**.  
2. Masuk menggunakan **akun Google khusus usaha** (bukan akun pribadi pemilik).  
   *(Sumber: panduan‑umkm‑go‑digital.pdf, hlm 1)*  

Dokumen tidak menyebutkan berapa lama proses verifikasi profil usaha tersebut. Jadi informasi tentang durasi verifikasi tidak ditemukan dalam dokumen yang diunggah.

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.8032
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.6520

Observation: Jumlah chunk melonjak menjadi 73 dan skor chunk teratas paling
tinggi (0.8032), tetapi jawaban justru paling pendek (52 kata) dan hanya
memuat langkah awal. Chunk yang terlalu kecil membuat informasi terpotong
sehingga konteks yang terambil tidak memuat rangkaian langkah secara utuh.

### Chunk Size = 100

Chunks Stored: 33

Actual Output:

Berikut langkah‑langkah utama mendaftarkan usaha ke **Google Business Profile** :

1. Buka situs **google.com/business** dan masuk menggunakan akun Google yang khusus untuk usaha (bukan akun pribadi).  
2. Klik tombol **“Kelola sekarang”** dan isi **nama usaha** persis seperti yang tertera pada papan nama toko.  
3. Lengkapi profil dengan kategori, alamat, jam operasional, nomor telepon, foto produk, dan tautan pemesanan.  
4. **Unggah foto berkualitas** (tampilan depan toko, interior, produk unggulan, menu atau harga).  
5. Lakukan **verifikasi kepemilikan usaha** agar profil dapat dipublikasikan dan dikelola penuh.  

*(Sumber: panduan‑umkm‑go‑digital.pdf, hal 1)*  

**Berapa lama proses verifikasinya?**  
Dokumen tidak menyebutkan estimasi waktu verifikasi, sehingga informasi tersebut tidak tersedia dalam sumber yang diunggah.

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: 33 chunk tersimpan. Jawaban seimbang (106 kata), langkah
pendaftaran tersaji runtut, walaupun lama verifikasi belum terjawab pada
TOP_K = 4.

### Chunk Size = 120

Chunks Stored: 26

Actual Output:

**Langkah mendaftarkan usaha ke Google Business Profile**

1. Buka situs **google.com/business** dan masuk dengan akun Google yang khusus untuk usaha (bukan akun pribadi).  
2. Klik tombol **“Kelola sekarang”** dan isi nama usaha persis seperti yang tertera pada papan nama toko.  
3. (Langkah‑langkah selanjutnya tidak dirinci lengkap dalam dokumen, tetapi) pada langkah keenam **unggah foto** berkualitas (tampak depan toko, interior, produk unggulan, dll.).  
4. Lakukan **verifikasi kepemilikan usaha** agar profil dapat dipublikasikan dan dikelola penuh.  

(Sumber: *panduan-umkm-go-digital.pdf*, halaman 1)

**Berapa lama proses verifikasinya?**  
Dokumen hanya menjelaskan bahwa verifikasi diperlukan untuk membuktikan kepemilikan, tetapi tidak menyebutkan estimasi waktu proses verifikasi. Jadi informasi tentang lama verifikasi tidak ditemukan dalam dokumen yang diunggah.

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7996
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: Chunk berkurang menjadi 26 dan skor teratas naik ke 0.7996.
Jawaban mirip chunk size 100 (109 kata), tetapi beberapa langkah tengah
terkompresi menjadi satu kalimat ringkas sehingga detailnya berkurang.

### Kesimpulan Experiment Chunk Size

Semakin kecil chunk size, semakin banyak chunk yang tersimpan
(50 → 73 chunk, 100 → 33 chunk, 120 → 26 chunk). Chunk yang lebih kecil
tidak selalu menghasilkan retrieval yang lebih baik: skor similarity memang
tertinggi pada chunk size 50, tetapi jawabannya paling tidak lengkap karena
konteks terfragmentasi. Chunk size 100 paling cocok untuk PDF ini karena
seimbang antara kelengkapan konteks dan jumlah chunk.

## Experiment 4 - Chunk Overlap

CHUNK_SIZE = 100 untuk seluruh percobaan. Setiap perubahan overlap diikuti
penghapusan `qdrant_data/`, restart, dan ingestion ulang PDF yang sama.

### Chunk Overlap = 0

Chunks Stored: 33

Actual Output:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**

1. Buka situs **google.com/business** dan masuk dengan akun Google khusus usaha (bukan akun pribadi). – *panduan‑umkm‑go‑digital.pdf, hal 1*  
2. Klik tombol **Kelola sekarang** dan isi nama usaha persis seperti yang tertera pada papan nama toko. – *panduan‑umkm‑go‑digital.pdf, hal 1*  
3. (Langkah‑lanjutan tidak dirinci dalam dokumen, tetapi selanjutnya biasanya meliputi pengisian kategori, alamat, jam operasional, nomor telepon, dan foto produk.)  
4. **Langkah keenam**: unggah foto berkualitas (tampilan depan toko, interior, produk unggulan, menu atau harga). – *panduan‑umkm‑go‑digital.pdf, hal 1*  
5. **Langkah terakhir**: lakukan verifikasi kepemilikan usaha agar profil dapat dipublikasikan dan dikelola penuh. – *panduan‑umkm‑go‑digital.pdf, hal 1*  

**Lama proses verifikasi**  
Dokumen tidak menyebutkan berapa lama proses verifikasi tersebut berlangsung. Jadi informasi tentang durasi verifikasi tidak ditemukan dalam sumber yang diberikan.

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: 33 chunk tersimpan, sources dan skor sama persis dengan overlap
20. Jawaban cukup lengkap (126 kata) tetapi ada sisipan dugaan langkah
lanjutan dan lama verifikasi tetap tidak terjawab.

### Chunk Overlap = 20

Chunks Stored: 33

Actual Output:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**

1. Buka situs **google.com/business** dan masuk dengan akun Google yang khusus untuk usaha (bukan akun pribadi).  
2. Klik tombol **“Kelola sekarang”** dan isi nama usaha persis seperti yang tertera pada papan nama toko.  
3. (Langkah‑langkah selanjutnya tidak dirinci lengkap dalam dokumen, tetapi disebutkan bahwa setelah mengisi data dasar, Anda harus melengkapi profil dengan kategori, alamat, jam operasional, nomor telepon, foto produk, dll.)  
4. **Langkah keenam**: unggah foto berkualitas (tampak depan toko, interior, produk unggulan, menu atau harga).  
5. **Langkah terakhir**: lakukan **verifikasi kepemilikan usaha** agar profil dapat dipublikasikan dan dikelola penuh.  

(Sumber: *panduan-umkm-go-digital.pdf*, halaman 1)

**Berapa lama proses verifikasinya?**  
Dokumen yang diberikan tidak menyebutkan estimasi waktu untuk proses verifikasi. Jadi informasi tentang lama verifikasi tidak ditemukan dalam sumber yang diunggah.

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: Hasil praktis identik dengan overlap 0 pada pertanyaan ini:
33 chunk, sources dan similarity score yang sama, jawaban 127 kata. Informasi
penting tampaknya tidak berada tepat di batas potongan chunk sehingga
overlap belum terasa manfaatnya.

### Chunk Overlap = 40

Chunks Stored: 35

Actual Output:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**

1. **Buka situs Google Business** – masuk ke `google.com/business` menggunakan akun Google yang khusus untuk usaha, bukan akun pribadi.  
   *Sumber: panduan‑umkm‑go‑digital.pdf, hal 1*  

2. **Isi profil lengkap** – masukkan nama usaha, kategori, alamat, jam operasional, nomor telepon, foto produk, dan tautan pemesanan.  

3. **Unggah foto berkualitas** – foto tampak depan toko, interior, produk unggulan, serta daftar menu atau harga.  
   *Sumber: panduan‑umkm‑go‑digital.pdf, hal 1*  

4. **Lakukan verifikasi kepemilikan** – bukti bahwa pengelola profil adalah pemilik atau pengelola sah usaha.  
   *Sumber: panduan‑umkm‑go‑digital.pdf, hal 1 & hal 5*  

**Berapa lama proses verifikasinya?**  
Informasi tentang durasi proses verifikasi tidak terdapat dalam dokumen yang diunggah.  

*Jawaban di atas hanya merujuk pada sumber yang tersedia.*

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7808
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625

Observation: Chunk bertambah menjadi 35 dan skor teratas naik sangat tipis
ke 0.7808. Jawaban terstruktur rapi (116 kata) tetapi tetap belum memuat lama
verifikasi. Overlap besar menambah chunk duplikat tanpa peningkatan kualitas
yang berarti pada kasus ini.

### Kesimpulan Experiment Chunk Overlap

Pengaruh overlap paling kecil terasa pada eksperimen ini. Overlap 0 dan 20
menghasilkan jumlah chunk, sources, dan skor yang identik, sedangkan overlap
40 hanya menambah 2 chunk dan menaikkan skor sangat tipis. Overlap yang
lebih besar tidak selalu lebih baik. Overlap 20 dipilih sebagai nilai tengah
yang aman untuk menjaga konteks di batas chunk tanpa terlalu banyak duplikasi.

## Final Configuration

- Temperature: 0.0
- TOP_K: 8
- Chunk Size: 100
- Chunk Overlap: 20

Konfigurasi ini dipilih karena temperature 0.0 memberi jawaban paling
konsisten, TOP_K = 8 adalah satu-satunya nilai yang berhasil mengambil chunk
berisi lama verifikasi, chunk size 100 paling seimbang, dan overlap 20
menjaga konteks batas chunk tanpa duplikasi berlebihan.

Validasi konfigurasi final, Pertanyaan 1:

**Langkah‑langkah mendaftarkan usaha ke Google Business Profile**

1. Buka `google.com/business` dan masuk dengan akun Google **khusus usaha**, bukan akun pribadi.  
2. Klik tombol **“Kelola sekarang”** dan isi nama usaha persis seperti yang tertera pada papan nama toko.  
3. (Langkah‑langkah selanjutnya – mengisi kategori, alamat, jam operasional, nomor telepon, foto produk, dll – disebutkan dalam deskripsi profil lengkap, meski tidak dirinci satu‑per‑satu dalam teks).  
4. **Langkah keenam**: unggah foto berkualitas (tampilan depan toko, interior, produk unggulan, menu/harga).  
5. **Langkah terakhir**: lakukan **verifikasi kepemilikan usaha** agar profil dapat dipublikasikan dan dikelola penuh.  

*(Sumber: *panduan‑umkm‑go‑digital.pdf*, halaman 1)*  

**Berapa lama proses verifikasinya?**

- **Verifikasi video** (metode paling umum) biasanya memakan **3 – 5 hari kerja** sejak video dikirim.  
- **Verifikasi lewat panggilan telepon atau SMS** tersedia untuk beberapa usaha (waktu tidak disebutkan secara spesifik).  
- **Verifikasi lewat kartu pos** (kode verifikasi dikirim ke alamat usaha) dapat memakan **5 – 14 hari**.  

*(Sumber: *panduan‑umkm‑go‑digital.pdf*, halaman 1)*

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.7801
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.5625
- `panduan-umkm-go-digital.pdf` halaman 3 — similarity score 0.5374

Validasi konfigurasi final, Pertanyaan 2:

**Biaya MDR QRIS untuk usaha mikro**  
- MDR ditetapkan **0,3 % dari nilai transaksi**. Contohnya, transaksi Rp100.000 dikenakan biaya Rp300.  
- Untuk transaksi **hingga Rp100.000**, MDR **0 % (bebas biaya)** sehingga tidak ada potongan sama sekali.  
*(Sumber: panduan‑umkm‑go‑digital.pdf, halaman 2)*  

**Manfaat QRIS bagi UMKM**  
1. **Praktis & higienis** – tidak perlu menyiapkan uang kembalian dan mengurangi kontak fisik uang tunai.  
2. **Satu kode QR untuk semua aplikasi** – meja kasir lebih rapi, pelanggan dapat pilih aplikasi favoritnya.  
3. **Transaksi tercatat otomatis secara digital** – memudahkan rekap penjualan harian dan pemisahan uang usaha dari uang pribadi.  
4. **Catatan digital sebagai bukti arus kas** – dapat dipakai saat mengajukan pembiayaan ke bank atau lembaga keuangan.  

*(Sumber: panduan‑umkm‑go‑digital.pdf, halaman 2)*

Sources / Similarity Score:

- `panduan-umkm-go-digital.pdf` halaman 2 — similarity score 0.7354
- `panduan-umkm-go-digital.pdf` halaman 1 — similarity score 0.3805
- `panduan-umkm-go-digital.pdf` halaman 5 — similarity score 0.3571

## Final Questions

1. Parameter mana yang paling terasa memengaruhi hasil aplikasi kalian?

TOP_K. Mengubah TOP_K dari 1 ke 8 mengubah jawaban dari hanya dua langkah
pendek menjadi jawaban lengkap yang juga memuat lama verifikasi. Parameter
lain mengubah gaya atau kelengkapan secara lebih halus.

2. Apakah Temperature memengaruhi Retrieval atau Generation? Jelaskan.

Generation. Pada Experiment 1, sources dan similarity score identik di
temperature 0.0, 0.2, dan 0.8, yang berubah hanya wording, panjang, dan
format jawaban yang dihasilkan LLM dari konteks yang sama.

3. Apakah TOP_K yang lebih besar selalu menghasilkan jawaban yang lebih baik?

Tidak selalu. Pada eksperimen ini TOP_K = 8 memang terbaik, tetapi konteks
yang lebih besar juga memasukkan chunk kurang relevan dari halaman 5 dan 3,
memperpanjang jawaban, dan menambah biaya token. Pada dokumen lain, chunk
tambahan yang tidak relevan bisa mengaburkan jawaban.

4. Apa yang terjadi ketika Chunk Size dibuat lebih kecil?

Jumlah chunk bertambah banyak (chunk size 50 menghasilkan 73 chunk dibanding
33 chunk pada ukuran 100) dan skor similarity chunk teratas naik. Namun
jawaban justru menjadi paling pendek dan tidak lengkap karena informasi
terpotong menjadi fragmen-fragmen kecil.

5. Setelah melakukan eksperimen, apa fungsi Chunk Overlap menurut pemahaman kalian?

Overlap menyalin sebagian teks di akhir chunk ke awal chunk berikutnya agar
kalimat atau informasi yang terpotong di batas chunk tetap memiliki konteks
utuh di salah satu chunk. Pada PDF ini pengaruhnya kecil karena informasi
penting tidak berada tepat di batas potongan, tetapi untuk dokumen lain
overlap dapat mencegah informasi hilang di perbatasan chunk.

6. Kenapa perubahan Chunk Size dan Chunk Overlap membutuhkan ingestion ulang?

Karena kedua parameter menentukan bagaimana PDF dipotong menjadi chunk
sebelum di-embedding dan disimpan ke Qdrant. Chunk lama di database dibuat
dengan aturan potong yang lama, sehingga tanpa menghapus `qdrant_data/` dan
ingestion ulang, hasil pencarian akan bercampur antara chunk lama dan baru.

7. Kenapa perubahan Temperature tidak membutuhkan ingestion ulang?

Temperature hanya mengatur cara LLM menghasilkan teks dari konteks yang sudah
diberikan. Ia tidak mengubah chunk, embedding, maupun isi vector database,
sehingga cukup mengubah parameter saat generation tanpa menyentuh data.

8. Menurut kalian, apakah ada satu konfigurasi RAG yang akan selalu paling bagus untuk semua jenis dokumen?

Tidak ada. Konfigurasi terbaik bergantung pada struktur dokumen, panjang
informasi yang dicari, dan jenis pertanyaan. PDF panduan ini cocok dengan
TOP_K besar karena jawabannya tersebar, sedangkan dokumen yang sangat fokus
mungkin cukup dengan TOP_K kecil. Konfigurasi harus diuji pada dokumen dan
pertanyaan yang sebenarnya.

## Personal Reflection

Bagian eksperimen mana yang hasilnya paling berbeda dari dugaan kalian?

Experiment TOP_K. Awalnya saya mengira TOP_K = 4 yang merupakan default sudah
cukup karena chunk teratas skornya tinggi (0.7801). Ternyata informasi lama
verifikasi baru muncul pada TOP_K = 8, jadi skor tinggi pada chunk pertama
tidak menjamin seluruh jawaban ada di konteks.

Parameter mana yang awalnya kalian anggap tidak terlalu penting tetapi ternyata berpengaruh?

Chunk size. Saya mengira chunk lebih kecil selalu lebih presisi karena skor
similarity-nya tertinggi, tetapi jawaban pada chunk size 50 justru paling
tidak lengkap. Presisi potongan kecil kalah oleh kebutuhan konteks yang utuh.

Setelah mengerjakan tugas ini, bagaimana kalian menjelaskan hubungan antara Retrieval dan Generation pada RAG?

Retrieval menentukan bahan apa yang boleh dipakai LLM untuk menjawab,
sedangkan generation menentukan bagaimana bahan itu dirangkai menjadi
jawaban. Jawaban yang baik membutuhkan keduanya: retrieval yang gagal
mengambil chunk berisi jawaban tidak bisa diselamatkan oleh temperature
berapa pun, seperti terlihat ketika lama verifikasi tidak terjawab di hampir
semua konfigurasi selain TOP_K = 8.

Jika aplikasi ini dikembangkan lebih lanjut, parameter atau bagian apa lagi yang ingin kalian coba?

Saya ingin mencoba reranking setelah retrieval, misalnya mengambil TOP_K = 20
lalu mengurutkan ulang dengan cross-encoder dan hanya mengirim 4 chunk
terbaik ke LLM. Selain itu, mencoba embedding model lain dan membandingkan
skor serta kualitas jawabannya pada pertanyaan yang sama.

## AI Usage

AI tools yang digunakan: Muse (Meta AI assistant).

AI digunakan untuk membantu bagian apa? Menyiapkan dan menjalankan aplikasi,
membuat PDF eksperimen, mengotomatisasi rangkaian eksperimen parameter
(script `experiment.py`), mencatat actual output, dan menyusun draft README
berdasarkan hasil nyata tersebut.

Bagian eksperimen mana yang kalian lakukan dan evaluasi sendiri? Pemilihan
parameter yang diuji mengikuti ketentuan tugas, dan hasil setiap eksperimen
saya periksa serta nilai sendiri, terutama kesimpulan bahwa TOP_K paling
berpengaruh dan chunk size kecil tidak selalu lebih baik. Bagian Personal
Reflection perlu dibaca dan disesuaikan dengan pengalaman sendiri sebelum
dikumpulkan.

## Cara Menjalankan

```bash
git clone https://github.com/fizzxyz/tugas-rag-experiment.git
cd tugas-rag-experiment
python -m venv venv
source venv/bin/activate # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp.env.example.env # isi GROQ_API_KEY
python -m uvicorn main:app --reload
```

Buka http://127.0.0.1:8000 untuk antarmuka web dan
http://127.0.0.1:8000/docs untuk dokumentasi API. Upload
`docs/panduan-umkm-go-digital.pdf` melalui endpoint `POST /ingest`, lalu
bertanya melalui `POST /ask`.

Parameter eksperimen dapat diubah melalui environment variable
`TEMPERATURE`, `TOP_K`, `CHUNK_SIZE`, dan `CHUNK_OVERLAP` (default sesuai
konfigurasi final: 0.0, 8, 100, 20). Seluruh rangkaian eksperimen dapat
diulang dengan:

```bash
python experiment.py
```

Hasil mentah eksperimen tersimpan di `experiment_results.json`.

## Checklist

- [x] Aplikasi berhasil dijalankan
- [x] PDF berhasil di-ingest (5 halaman, chunks_stored tercatat)
- [x] Pertanyaan berhasil dijawab
- [x] Experiment Temperature selesai (0.0 / 0.2 / 0.8)
- [x] Experiment TOP_K selesai (1 / 4 / 8)
- [x] Experiment Chunk Size selesai (50 / 100 / 120)
- [x] Experiment Chunk Overlap selesai (0 / 20 / 40)
- [x] Actual output berasal dari aplikasi yang benar-benar dijalankan
- [x] Similarity score berasal dari aplikasi
- [x] Jumlah chunks_stored dicatat dari hasil ingestion
- [x] Qdrant di-reset saat mengganti parameter chunking
- [x] README sudah diisi
- [x] Final Configuration sudah dipilih
- [x] Final Questions sudah dijawab
- [x] Personal Reflection sudah dijawab (draft, perlu disesuaikan sendiri)
- [x] `.env` tidak masuk repository
