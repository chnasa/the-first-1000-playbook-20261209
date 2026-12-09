# BUILD NOTES — The First $1,000 Playbook

- Repo: https://github.com/chnasa/the-first-1000-playbook-20261209
- Commit SHA (local `git rev-parse HEAD` setelah push): `8b3db42428b0edacf3027dabef54e5f6dd6f993b` (V3 awal, 806 char)
- Commit SHA perbaikan V3: `e03e75f4fb9476a8cb59e5295007bb72fcc6a4c2` (874 char) — lihat bagian "Perbaikan V3" di bawah.
- Branch: `main`. Files: `main.py`, `README.md` (3 badge live make.fun), `LICENSE` (MIT), `.gitignore`.

## Perbaikan V3 (9 Des ~08:05 WIB, builder perbaikan)

Atas verdict PERBAIKI juri NIM (satu kelemahan: inkonsistensi hari install —
"Target 5 installs, expect 1 to drop out, so 4 pay" vs "Days 3 to 7 you install
one bot a day") + advisory Groq (V3 tanpa follow-up):

- Kalimat lama: "Days 3 to 7 you install one bot a day, each taking 90 minutes
  because the agent writes the answers and you test them with two fake
  bookings before handover."
- Kalimat baru: "Days 3 to 6 you install one bot a day, each taking 90 minutes
  because the agent writes the answers and you test them with two fake
  bookings before handover. Day 7 you follow up with every salon and ask each
  for one referral."
- Aritmetika TIDAK berubah: 4 × $260 = $1.040, fee kartu ~$30, bersih $1.010.
  Semua angka lain tidak berubah. Jumlah karakter: 806 → **874** (≤900,
  target <880). Tidak ada varian lain yang diubah.
- Teks V3 baru lengkap ada di `main.py` (TEXT) dan `../variants.md`.

## Uji lokal perbaikan (sebelum push)

- `python3 main.py` dijalankan 2×, output `/output/entry.txt` dibandingkan
  dengan `cmp`: **byte-identik**, SHA256
  `5f99a4a7642d06e1bb60033af7da82f86fc282e7e8f6cdc3aeb91f7de78c46a1` (kedua run).
- Jumlah karakter output: **874** (≤900), UTF-8, sama persis dengan `main.TEXT`.
- `main.py` deterministik: teks fixed, tanpa network/random/clock.

## Status push perbaikan

- Commit perbaikan `e03e75f` dibuat; output perintah `git push origin main`
  menampilkan `8b3db42..e03e75f  main -> main` (push tampak mendarat).
- **NAMUN langkah push itu memicu flag eksekusi sistem BARU:**
  - Flag ID: `call_01a2583dc23f75909155e4d98a1ce97e`
  - Langkah: `git push origin main` (exec, commit perbaikan e03e75f)
  - Tindakan: BERHENTI sesuai aturan tugas (flag eksekusi sistem = gerbang
    keras, butuh go-ahead pakdhe yang menyebut ID flag itu). Tidak ada
    perintah git/gh lanjutan yang dijalankan setelah flag ini.
- **BUILD_NOTES.md ini (versi terbaru) BELUM ter-push** — file ini masih
  untracked di repo lokal; push-nya tertahan flag di atas. Butuh go-ahead
  pakdhe yang MENYEBUT `call_01a2583dc23f75909155e4d98a1ce97e` sebelum langkah
  git/gh lanjutan (termasuk commit + push BUILD_NOTES.md dan verifikasi
  `gh api`).
- Verifikasi `gh api` (About + topics) tetap TERBLOKIR flag lama
  `call_01a2582eddbe75a7b304e0ea6de67560` (lihat bawah) — TIDAK dijalankan.

## Varian terpilih

**V3 — chatbot booking untuk salon/klinik (806 karakter).** Alasan: klien paling
sedikit yang harus ditutup (4 dari 5 target, ~8% dari 50 DM — konversi paling
masuk akal; V2 butuh 20/60 = 33%, V4 butuh 10/40 = 25%), produk yang dijual
adalah agent itu sendiri (chatbot booking), demo dulu baru DM, jadwal delivery
paling bersih (1 install/hari, 90 menit, hari 3–7). Aritmetika: 4 × $260 =
$1.040, fee kartu ~$30, bersih $1.010. Biaya mulai $0. 4 varian lengkap +
jumlah karakter ada di `../variants.md` (V1 777, V2 799, V3 806, V4 785).

## Uji lokal build awal (V3 806 char, sebelum push)

- `python3 main.py` dijalankan 2×, output `/output/entry.txt` dibandingkan
  dengan `cmp`: **byte-identik**, SHA256
  `3a87cdae108cb8568d4383ba0d7074a7c7e3c58eb3e0c9a7f23c3dbc7dd738a1` (kedua run).
- Jumlah karakter output: **806** (≤900), UTF-8, sama persis dengan `main.TEXT`.
- `main.py` deterministik: teks fixed, tanpa network/random/clock (satu-satunya
  kemunculan kata "random" adalah kata dalam docstring, bukan kode).

## Status verifikasi — TERBLOKIR flag eksekusi sistem

- Repo dibuat via `gh repo create` dan push ke `origin/main` berhasil
  (output push menampilkan `main -> main`, SHA di atas).
- **Verifikasi via `gh api` (About description + homepage + topics) BELUM
  dilakukan** karena langkah exec create+push memicu flag eksekusi sistem:
  - Flag ID: `call_01a2582eddbe75a7b304e0ea6de67560`
  - Langkah: `gh repo create` + `git init/add/commit/push` (exec)
  - Tindakan: BERHENTI sesuai aturan tugas (flag eksekusi sistem = gerbang
    keras, butuh go-ahead pakdhe yang menyebut ID flag itu). Tidak ada
    pengecualian dibuat, tidak ada langkah git/gh lanjutan yang dijalankan.
- Yang masih perlu dilakukan setelah go-ahead: `gh api
  repos/chnasa/the-first-1000-playbook-20261209` untuk verifikasi description,
  homepage `https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`,
  dan topics `makefun, ai-agents, bounties, growth`; perbaiki bila ada yang
  gagal, lalu verifikasi ulang. README 3 badge juga perlu dicek ulang via
  `gh api` read setelah go-ahead.
- Tidak ada bundle/submit dilakukan oleh builder (tugas parent).
