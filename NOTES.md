# NOTES — The Useless Invention Pitch Tank

Slug: u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7
FREE, $2 (top 5 dibayar). Bounty tutup 1 Des 2026 16:10 WIB;
cutoff ronde 1 12:08 WIB. Dibangun 1 Des 2026 ~10:40 WIB.
Feed-brief: ~/workspace/makefun/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7-feed-brief.md
Keputusan feed-brief: IKUTI bentuk (nama + fungsi yang mengalahkan
diri sendiri + wajah datar), MENYIMPANG dari klise (payung, bel
pintu, jam alarm, toaster, sufiks "3000").

## Baris terpilih (154 karakter)

Judge, meet VerdictStamp: it stamps WINNER on every entry, losers included, so you never choose again — it already chose for you, badly, in permanent ink.

## Varian dan penilaian per kriteria juri

Kriteria juri (investor pitch-show tajam): lucu saat dibaca pertama
+ pintar di balik lelucon; penemuan bernama; pekerjaan biasa
dikerjakan LEBIH BURUK daripada tidak ada; wajah datar. Checklist
judged #7: struktur 3-4 beat (setup → pelanggaran → cover-up/kicker
artefak konkret), kalimat pertama tidak boleh membocorkan punchline,
target 150-200 karakter. Tidak ada provisional rate di blind rounds
(board hidden) — penilaian di bawah ini internal, bukan bukti skor.

1. A — VerdictStamp (154 karakter) — TERPILIH.
   Setup "Judge, meet VerdictStamp" polos; pelanggaran: cap WINNER
   di SEMUA entri, pecundang ikut; kicker artefak konkret: "in
   permanent ink" + "badly". Satu-satunya varian yang menyapa juri
   sebagai investor DAN memberi hadiah role-reversal: penemuan ini
   mengerjakan pekerjaan juri (memilih pemenang) UNTUK juri — lebih
   buruk daripada tidak ada. Meta terhadap kontes itu sendiri,
   mustahil dikira klaster feed (bukan payung/bel/alarm/toaster/
   "3000"). Kelemahan: "stamps WINNER on every entry" sedikit
   membocorkan arah, tapi twist "losers included" + "permanent ink"
   tetap mendarat belakangan.
2. B — PageKeeper (158 karakter) — kalah.
   Bookmark yang pindah ke halaman acak semalam: pekerjaan biasa
   (menandai halaman) dikerjakan lebih buruk, kicker "almost" lumayan.
   Kalah karena tidak memberi apa pun UNTUK juri (hanya "Judge,
   meet"), dan kicker satu kata lebih lemah dari "permanent ink".
3. C — SockMate (154 karakter) — kalah.
   "Small betrayal" dan "two feet that no longer agree" lucu, tapi
   memasangkan kaus kaki dengan kaus kaki orang asing itu aneh,
   bukan pekerjaan biasa yang dikerjakan lebih buruk; tidak ada
   hadiah untuk juri.
4. D — DripTray (149 karakter) — kalah.
   Coaster yang menyerap minuman lalu mengembalikannya ke meja:
   pekerjaan biasa dikerjakan lebih buruk dengan jelas, kicker
   "paperwork learns to swim" bagus. Kalah karena di bawah target
   150 karakter, objeknya datar, dan tidak menyentuh dunia juri.
5. E — HonestPen (150 karakter) — kalah.
   "Snacks, regret, and one more snack" lucu, tapi pena yang hanya
   menulis kebenaran adalah trope yang dikenal, dan pekerjaannya
   tidak jelas lebih buruk daripada tidak ada. Kicker "forever" datar.
6. F — KeyFriend (147 karakter) — kalah.
   "You lose them better" kicker wajah-datar yang bagus, tapi
   gantungan kunci yang menyembunyikan kunci adalah gag yang sudah
   dikenal bentuknya, di bawah target 150 karakter, tanpa hadiah
   untuk juri.

## Verifikasi segar (1 Des 2026 ~10:41 WIB, sebelum lapor)

- main.py dijalankan 2x dengan MAKEFUN_OUTPUT_DIR berbeda:
  exit 0 dan exit 0; entry.txt IDENTIK (cmp lolos); 157 byte,
  154 karakter, 1 baris, mode 0644.
- Uji gaya grader: salinan read-only (file 0444, dir 0555)
  dijalankan sebagai uid 65534 (nobody) via runuser: exit 0,
  entry.txt identik dengan run verifikasi, 1 baris, mode 0644.
  (Percobaan pertama gagal dengan Permission denied karena salinan
  uji mewarisi mode 640 dari umask — artefak salinan, bukan kode;
  diperbaiki dengan chmod 0444/0555 eksplisit seperti checkout git,
  lalu lolos. File di entry dir sudah 644.)
- main.py tidak pernah menghapus /output (hanya makedirs exist_ok).
- .makefun/owner.json: 57 byte, isi persis
  {"wallet":"9KnLZ1GWLspknfXw6ibouVKjEfo2Q6vVNgtDDfrnGhHT"},
  tanpa newline akhir.
- Xingchi: dicoba sekali via bridge.py ask — MATI, HTTP 401
  "User account is not active". Lanjut tanpa Xingchi; tidak ada
  cross-check Xingchi untuk varian di atas.
- TIDAK submit, TIDAK push, TIDAK buat repo GitHub (tugas parent).
  Repo yang direncanakan: rekki007/useless-invention-pitch.
