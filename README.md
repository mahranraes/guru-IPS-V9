# IPS Guru SMP

Aplikasi master perangkat ajar **IPS SMP/MTs Fase D (Kelas VII–IX)** — Kurikulum Merdeka, Pembelajaran Mendalam.
Berjalan offline. Dikembangkan oleh **MHRN_KI**.

## Isi
- 26 modul ajar (VII: 10, VIII: 8, IX: 8) + skenario 2 pertemuan, LKPD, dan asesmen per modul
- CP, TP/ATP, peta materi, program tahunan/semester, bank asesmen, rubrik, LKPD, administrasi guru
- **Penilaian**: input nilai per kelas (kolom nilai bisa ditambah/diganti nama), rata-rata & ketuntasan (KKM) otomatis; cetak per lembar penilaian, per siswa, rekap kelas, dan rekap semua kelas (PDF A4 / Word / Excel)
- Pencarian teks penuh, favorit, mode terang/gelap

## Mendapatkan APK lewat GitHub
1. Buat repository baru di github.com, lalu unggah seluruh isi folder ini (cabang `main`).
2. Buka tab **Actions** → **Build APK** → **Run workflow** (atau cukup push ke `main`).
3. Setelah selesai, unduh **IPS-Guru-SMP-apk** dari bagian *Artifacts*, ekstrak, lalu pasang `app-debug.apk` di Android.

## Memperbarui materi
1. Ganti `scripts/sumber-master-ips.docx` dengan dokumen terbaru (format judul sama).
2. Jalankan `python3 scripts/build_data.py` (perlu `pandoc`) → memperbarui `www/master-data.js`.
3. Commit dan push; GitHub membangun APK baru.

Ikon dibuat ulang dengan `python3 scripts/make_icons.py` (perlu Pillow).
