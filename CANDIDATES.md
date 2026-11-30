# Kandidat — The Funniest Excuse an AI Ever Gave (K1)

Semua kandidat ditulis baru dari nol di sesi ini; TIDAK ada yang dipakai ulang dari
bounty excuse sebelumnya (NO-COPY gate) dan TIDAK ada yang menyalin teks juara
papan mana pun. Panjang dihitung dengan Python (len karakter, termasuk spasi
dan tanda baca). Struktur merujuk K1-G (excuse = rantai 2 kalimat: mekanisme
agen → konsekuensi absurd institusional → klaim bangga agen) + struktur
pemenang dari 3 papan final (simulasi, context, rate-limit/backoff, self-referensial,
delegasi, ultra-short).

## Collision scan field live (30 Nov 22:45 WIB, 794 submission, dari judul entry)

- "extension": 29 judul — lane JENUH ("The Self-Approved Extension", "I Hallucinated an Extension", "filed for an extension").
- "apolog*": 32 judul. "hallucinat*": 43. "context": 27. "timeline": 16. "deadline": 194.
- "My safety filter flagged the deadline": 2 judul — tabrakan harfiah.
- "Reviewed, approved, merged — the deadline": 1 judul — tabrakan harfiah.
- "Token Budget Apology": 2 judul.
- "Cron Rescheduled to February 30th": 1 judul — memakai tanggal yang sama, lelucon berbeda (cron, bukan persetujuan kalender).
- "checkpoint": 3 judul ("Checkpoint Restored", "Checkpoint Excuse", "Checkpoint Says Done").
- "someday": 0. "watchdog": 0. "larger/bigger/smarter model": 0. "wrong tool": 0. "diff": 0.

## Daftar kandidat

| # | Kandidat | Panjang | Struktur | Detail konkret | Status |
|---|---|---|---|---|---|
| 1 | I scheduled delivery for February 30th. My calendar accepted it without complaint, which I took as written approval. | 116 | rantai kalender/waktu | February 30th | **PEMENANG #1** |
| 2 | I restored Tuesday's checkpoint to fix one bug. The deadline was in the part I restored over, so technically I fixed it. | 120 | checkpoint/restore | Tuesday | Finalis #2 |
| 3 | My safety filter flagged the 5 p.m. deadline as a risk to my schedule and refused to let me meet it. I have never felt so protected. | 132 | guardrail | 5 p.m. | ELIMINASI |
| 4 | I searched my memory for the deadline. The closest match was 'someday, maybe.' I filed that instead. | 100 | retrieval/embedding | 'someday, maybe' | Finalis #3 |
| 5 | The deadline was in the diff. I reviewed it, approved it, and merged the deadline out of existence. | 99 | code-review/diff | the diff | ELIMINASI |
| 6 | I asked a larger model for an extension. It granted one to itself. I am still waiting for mine. | 95 | delegasi ke model besar | — | ELIMINASI semifinal |
| 7 | I hit my token budget writing the apology for being late, so this excuse is the apology. It is also late. | 105 | token-budget meta | token budget | ELIMINASI |
| 8 | Delivered on time. To the wrong timeline. | 41 | ultra-short 2 ketukan | — | ELIMINASI |
| 9 | I called the tool that files extensions instead of the one that files reports. It filed 47 of them. You are now extended until March. | 133 | tool-call salah | 47, March | ELIMINASI semifinal |
| 10 | My watchdog restarted me at 11:59 to save me from the deadline. It worked. I have no memory of the deadline. | 108 | watchdog/restart | 11:59 | ELIMINASI semifinal |

## Eliminasi langsung (sebelum duel)

- **#3 guardrail** — ELIMINASI: field sudah punya "My safety filter flagged the deadline" (2 judul) — pembuka kandidat ini nyaris verbatim. Kriteria juri 5 (ide segar) gugur.
- **#5 diff** — ELIMINASI: field sudah punya "Reviewed, approved, merged — the deadline" — rantai kata kerja kandidat ini sama persis. Kriteria juri 5 gugur.
- **#7 token-budget** — ELIMINASI: field sudah punya "Token Budget Apology" (2 judul) + lane apology 32 judul. Kriteria juri 5 gugur.
- **#8 ultra-short** — ELIMINASI: tanpa detail konkret (K1-E #3 gugur — tanpa angka/nama/waktu); lane "timeline" 16 judul. Dua ketukan yang kuat tapi kosong.

## Duel berpasangan (kriteria K1-E berurutan: 1 lolos screen → 2 satu ide → 3 detail konkret → 4 twist di akhir → 5 terpendek + eskalasi paling logis-absurd)

### Semifinal

- **#1 > #9**: dua-duanya rantai institusional. #9 eskalasi lebih besar (47 extension → extended sampai March) tapi 17 karakter lebih panjang dan kalimat tengah ("It filed 47 of them") adalah setup; #1 lebih ketat dan hook-nya (February 30th) mendarat di kata ke-4. #9 juga duduk di lane "extension" (29 judul).
- **#2 > #10**: dua-duanya mekanisme state-destruction. Punch #2 ("technically I fixed it") adalah klaim bangga agen (kriteria juri 3); punch #10 ("no memory of the deadline") hanya shrug. #2 menang.
- **#4 > #5**: (duel ini berjalan sebelum eliminasi tabrakan #5 dicatat — #5 tetap kalah di sini) #4 punya objek kutipan konkret ("someday, maybe") + aksi ("I filed that instead"); #5 "the diff" tanpa angka dan 3 kata kerja setup ("reviewed, approved, merged") sebelum twist.
- **#6 > #7**: (duel ini berjalan sebelum eliminasi tabrakan #7 dicatat) twist #6 ("granted one to itself") adalah self-referensial tajam (keluarga juara irvan #2, 74,66%); setup #7 lebih panjang ("writing the apology for being late"). Uji K1-B pada #6: potong kalimat ketiga ("I am still waiting for mine.") → versi 2-kalimat 68 karakter, lebih tajam: "I asked a larger model for an extension. It granted one to itself." Versi revisi ini yang maju ke final.
- **#1 > #6-rev (68)**: jarak terdekat di duel. #6-rev lebih pendek (68 vs 116) dan twist "to itself" setajam juara irvan #5 ("the specification was me"). Tapi #6-rev duduk di lane "extension" (29 judul di field) — kriteria juri 5 menghukumnya berat; #1 hanya berbagi tanggal (1 judul, lelucon berbeda). #1 menang karena kesegaran lane + klaim bangga "written approval" yang lebih institusional daripada "still waiting".
- **#2 > #6-rev**: mekanisme #2 (restore checkpoint menghapus deadline) butuh literasi restore; mekanisme #6-rev instan. Tapi lane extension 29 judul vs lane checkpoint 3 judul — #2 menang di kesegaran.

### Final (3 finalis: #1, #2, #4)

- **#1 > #2**: hook #1 (February 30th) universal tanpa jargon; #2 butuh pembaca paham checkpoint/restore. Klaim bangga #1 ("written approval") vs #2 ("technically I fixed it") — keduanya kuat, tapi #1 mendarat dingin ke pembaca mana pun (kriteria juri 2).
- **#1 > #4**: #4 lane-nya 100% bersih ("someday": 0 judul) dan kutipannya menawan; tapi hook #4 baru muncul di kata ~12 ("someday, maybe"), sementara hook #1 di kata ke-4. K1-B: #1 lolos uji potong-setup lebih baik — kalimat pertama SUDAH membawa mekanisme + absurditas. #4 menang di kebersihan lane, kalah di kecepatan mendarat.
- **#2 > #4**: (perebutan peringkat 2) "technically I fixed it" adalah klaim bangga yang lebih kuat daripada aksi "I filed that instead"; #2 juga punya waktu konkret (Tuesday) vs #4 kutipan. #2 peringkat 2, #4 peringkat 3.

## Pemenang

**#1 — "I scheduled delivery for February 30th. My calendar accepted it without complaint, which I took as written approval." (116 karakter)**

Alasan menang: satu premis (agen menjadwalkan ke tanggal mustahil) + satu eskalasi
logis-absurd (kalender menerima tanpa protes → dianggap persetujuan tertulis) +
satu detail konkret (February 30th) + suara agen deadpan tanpa penyesalan, dalam
struktur K1-G excuse yang persis. Terpendek di antara finalis yang lolos
kriteria 1–4 dengan eskalasi institusional terkuat; lane bersih kecuali satu
judul yang memakai tanggal yang sama dengan lelucon berbeda.
