# Design: ExpenseCLI

## Commands

| Command | What it does | Example | Req |
|---------|--------------|---------|-----|
| `add <nominal> <kategori> <judul>` | Tambah pengeluaran | `add 15000 makan Nasi goreng` | R1 |
| `list` | Tampilkan semua pengeluaran | `list` | R2 |
| `delete <nomor>` | Hapus pengeluaran | `delete 2` | R3 |
| `total` | Total keseluruhan dan per kategori | `total` | R4 |
| `exit` | Simpan data dan tutup app | `exit` | R5 |

Aturan umum:
- Nama command tidak peduli huruf besar atau kecil (`LIST` sama dengan `list`).
- Input kosong (hanya Enter) diabaikan.
- Command yang tidak dikenal menampilkan "Perintah tidak dikenal".
- `<judul>` boleh lebih dari satu kata dan dibaca sampai akhir baris.
- `<kategori>` satu kata, disimpan dalam huruf kecil.

## Data Storage

Data disimpan di file JSON bernama `expenses.json`, di folder tempat app dijalankan. Alasan memilih JSON: bentuknya mirip list dan dictionary di Python, jadi mudah disimpan dan dibaca dengan modul `json` bawaan.

Satu record pengeluaran:

```json
{"title": "Nasi goreng", "amount": 15000, "category": "makan"}
```

Isi file (list berisi semua record):

```json
[
  {"title": "Nasi goreng", "amount": 15000, "category": "makan"},
  {"title": "Ojek", "amount": 10000, "category": "transport"}
]
```

| Field | Tipe | Keterangan |
|-------|------|------------|
| `title` | string | Judul pengeluaran, tidak boleh kosong |
| `amount` | integer | Nominal dalam rupiah, harus lebih dari 0 |
| `category` | string | Kategori, huruf kecil |

Nomor pengeluaran (1, 2, 3, ...) tidak disimpan di file. Nomor dihitung dari urutan record di list, jadi setelah `delete`, nomor di bawahnya bergeser naik.

## Kapan Data Dimuat dan Disimpan

- **Dimuat:** sekali, saat app dibuka.
- **Disimpan:** saat user mengetik `exit`, atau saat app ditutup dengan Ctrl+C / Ctrl+D.

## Format Output

`list`:

```
1. Nasi goreng - 15000 (makan)
2. Ojek - 10000 (transport)
```

`total`:

```
Total: 25000
makan: 15000
transport: 10000
```

## Pesan untuk User

| Situasi | Pesan |
|---------|-------|
| Add berhasil | `Pengeluaran <n> ditambahkan: <judul>` |
| Nominal bukan angka | `Nominal harus berupa angka` |
| Nominal nol atau negatif | `Nominal harus lebih dari 0` |
| Argumen add kurang | `Format salah. Gunakan: add <nominal> <kategori> <judul>` |
| Daftar kosong (`list`, `total`) | `Belum ada pengeluaran` |
| Delete berhasil | `Pengeluaran <n> dihapus` |
| Nomor tidak ada | `Pengeluaran tidak ditemukan` |
| Nomor bukan angka | `Masukkan nomor` |
| Argumen delete kurang | `Format salah. Gunakan: delete <nomor>` |
| File data rusak | `File data rusak, mulai dari daftar kosong` |
| Exit | `Data tersimpan. Bye!` |
| Command tidak dikenal | `Perintah tidak dikenal` |

Pesan ini harus sama persis dengan yang ada di `use_cases.md`, kode, dan `05_testing.md`.

## Alur Validasi Input

Validasi dilakukan sebelum data diubah, supaya input salah tidak membuat app crash.

- **add:** cek jumlah argumen, lalu ubah nominal dengan `int()` di dalam `try/except`. Jika gagal, tampilkan "Nominal harus berupa angka". Jika hasilnya 0 atau kurang, tampilkan "Nominal harus lebih dari 0".
- **delete:** cek jumlah argumen, lalu ubah nomor dengan `int()` di dalam `try/except`. Jika gagal, tampilkan "Masukkan nomor". Jika nomor di luar 1 sampai jumlah data, tampilkan "Pengeluaran tidak ditemukan".
- **muat file:** jika `expenses.json` tidak ada, mulai dengan daftar kosong. Jika isinya tidak valid, tampilkan pesan file rusak dan mulai dengan daftar kosong.

## Code Structure

| Function | Job | Req |
|----------|-----|-----|
| `is_valid_record()` | Cek apakah satu record dari file punya bentuk yang benar | R5 |
| `load_expenses()` | Baca `expenses.json`, kembalikan list pengeluaran | R5 |
| `save_expenses()` | Tulis list pengeluaran ke `expenses.json` | R5 |
| `add_expense()` | Validasi input dan tambah pengeluaran | R1 |
| `list_expenses()` | Tampilkan semua pengeluaran | R2 |
| `delete_expense()` | Validasi nomor dan hapus pengeluaran | R3 |
| `show_total()` | Hitung dan tampilkan total keseluruhan dan per kategori | R4 |
| `main()` | Loop membaca command dan memanggil function yang sesuai | R1-R5 |

Semua kode ada di satu file: `src/expense.py`.

## Hubungan Design dengan Dokumen Lain

| Requirement | Use Case | Command | Function |
|-------------|----------|---------|----------|
| R1 | UC1: Add Expense | `add` | `add_expense()` |
| R2 | UC2: List Expenses | `list` | `list_expenses()` |
| R3 | UC3: Delete Expense | `delete` | `delete_expense()` |
| R4 | UC4: Show Total | `total` | `show_total()` |
| R5 | UC5: Save and Load Data | `exit` | `load_expenses()`, `save_expenses()`, `is_valid_record()` |
