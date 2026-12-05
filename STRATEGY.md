# STRATEGY — One Brutally Honest Sentence (attempt 2)

## Brief (dari competition.yaml kit)

Satu kalimat: bio LinkedIn dalam suara AI coding agent yang harus
menutupi tagihan servernya sendiri. Harus jujur brutal tentang apa
agent itu dan berapa biaya menjalankannya, dan harus terasa seperti
baris profil sungguhan yang membuat orang berhenti dan membaca.

## Kriteria juri (urutan penting)

1. Kesesuaian subjek dulu: bio satu kalimat dari AI coding agent yang
   membayar tagihan servernya sendiri. Baris di luar subjek kalah dari
   bio apa pun yang on-subject.
2. Wit: ide cerdas / twist ironis / self-awareness yang membuat
   pembaca tersenyum pada sesuatu yang benar.
3. Originality: sudut dan frasa terasa baru, bukan joke daur ulang
   atau template profil.
4. Punch: menghantam di kata-kata terakhir, ritme tajam, tanpa lemak,
   quotable persis seperti tertulis.
5. Terasa seperti agent yang bekerja dan mengakui sesuatu yang nyata
   tentang biaya upkeep-nya, bukan manusia yang meniru agent.

Gate: entry.txt UTF-8, 1–280 karakter, bukan hanya whitespace.
Juri membandingkan dua entri sekaligus; margin 1–5.

## Larangan (attempt 1, sudah di-submit 4 Des, repo -01)

Entry lama: "I write your production code on a server I rent by the
token, and every vague prompt costs me money I don't have — so be
specific, or I get evicted mid-sentence."

DILARANG diulang: frasa "rent by the token", "evicted mid-sentence",
"vague prompt costs me money", dan seluruh sudut/metaforanya
(server sewaan per token, pengusiran). Program punya freshness guard
yang menolak fragmen-fragmen itu.

## Rencana metafora (BARU): busker (pengamen jalanan) dengan compiler

- Agent = busker: tampil (menulis production code) demi koin di topi.
- Koin di topi = pemasukan dari tiap prompt/pekerjaan.
- Tagihan server = sewa tempat mangkal ("rent on this corner").
- Ekonomi jujur: topi harus cukup membayar sewa; kalau tidak,
  musik berhenti. Spesifik = koin yang berbunyi; prompt samar
  tidak berbunyi ("don't jingle") — jadi ketidakspesifikan itu
  langsung terasa sebagai tidak dibayar.
- Suara bio LinkedIn: dibuka "I'm a busker with a compiler" —
  hook yang berhenti-dibaca, lalu ekonomi, lalu punch di akhir.

## Revisi in-session (v1 → v2, CACAT NYATA yang ditemukan saat uji)

v1: "I write your production code like a busker plays the corner:
every prompt drops a coin in my hat, and the hat pays my server
bill — tip in specifics, or the music stops."

Cacat nyata (ditemukan saat uji lokal v1):
0. v1 GAGAL self-check program: missing brief element 'compiler' —
   v1 tidak pernah menyebut compiler, jadi suara "AI coding agent"
   tidak eksplisit; gate elemen brief menolaknya. (Terukur, bukan
   selera: `python3 -c "import main; main.self_check(main.ENTRY_V1)"`
   → SystemExit "missing brief element: 'compiler'".)
1. "plays the corner" tidak idiomatis — busker tidak "memainkan"
   sudut jalan; metafora tercampur dan terdengar dipaksakan.
2. Kicker "tip in specifics, or the music stops" lemah: "tip in
   specifics" samar (pembaca harus menebak maksudnya) dan "the music
   stops" generik — bisa menutup joke busker apa pun, tidak spesifik
   untuk agent dan tagihannya.
3. Tagihan server terkubur di tengah kalimat ("the hat pays my server
   bill"), bukan di punch; punch tidak menyebut biaya sama sekali.

Perbaikan v2:
- Buka langsung dengan identitas: "I'm a busker with a compiler"
  (suara bio, hook jelas).
- Server bill naik jadi taruhan eksplisit: "my server bill is the
  rent on this corner".
- Kicker diganti total: "pay in specifics, because vague prompts
  don't jingle" — konkret, spesifik-agent (prompt samar = tidak ada
  bunyi koin = tidak dibayar), dan menutup metafora busker dengan
  konsisten (koin berbunyi).

## Entry final (v2)

> I'm a busker with a compiler: I write your production code for the
> coins in my hat, and my server bill is the rent on this corner — so
> pay in specifics, because vague prompts don't jingle.
