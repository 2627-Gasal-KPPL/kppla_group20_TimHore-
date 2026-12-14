# ExpenseTrackerCLI

Pencatat pengeluaran sederhana untuk terminal, dibuat untuk mahasiswa yang ingin tahu pengeluaran uangnya habis untuk apa saja.

## Members

- Claresta Amelinda Hutauruk (5025251184)
- Mushallina Dzikri Rozana (5025251218)

## Fitur

- Menambah pengeluaran (nominal, kategori, judul)
- Melihat daftar semua pengeluaran
- Menghapus pengeluaran berdasarkan nomor
- Melihat total pengeluaran, keseluruhan dan per kategori
- Data tersimpan di `expenses.json` dan dimuat lagi saat app dibuka

## How to Run

Butuh Python 3.10 atau lebih baru. Tidak perlu install library tambahan.

1. Clone repository ini.
2. Buka terminal di folder utama repository.
3. Jalankan:

```
py src/expense.py
```

## Commands

| Command | Fungsi | Contoh |
|---------|--------|--------|
| `add <nominal> <kategori> <judul>` | Tambah pengeluaran | `add 15000 makan Nasi goreng` |
| `list` | Tampilkan semua pengeluaran | `list` |
| `delete <nomor>` | Hapus pengeluaran | `delete 2` |
| `total` | Total keseluruhan dan per kategori | `total` |
| `exit` | Simpan data dan tutup app | `exit` |

Catatan:
- Kategori satu kata (misalnya `makan`, `transport`) dan otomatis disimpan dalam huruf kecil.
- Judul boleh lebih dari satu kata.
- Nama command tidak membedakan huruf besar dan kecil.

## Example

```
> add 15000 makan Nasi goreng
Pengeluaran 1 ditambahkan: Nasi goreng
> add 10000 transport Ojek
Pengeluaran 2 ditambahkan: Ojek
> list
1. Nasi goreng - 15000 (makan)
2. Ojek - 10000 (transport)
> total
Total: 25000
makan: 15000
transport: 10000
> delete 9
Pengeluaran tidak ditemukan
> exit
Data tersimpan. Bye!
```

## Struktur Repository

```
.
|-- README.md
|-- docs/
|   |-- 01_plan.md
|   |-- 02_requirements.md
|   |-- 03_use_case/
|   |   |-- use_case_diagram.png
|   |   `-- use_cases.md
|   |-- 04_design.md
|   |-- 05_testing.md
|   `-- slides.pdf
`-- src/
    `-- expense.py
```

## Dokumen

| Tahap | Dokumen |
|-------|---------|
| Plan | [docs/01_plan.md](docs/01_plan.md) |
| Requirements | [docs/02_requirements.md](docs/02_requirements.md) |
| Use Case | [docs/03_use_case/use_cases.md](docs/03_use_case/use_cases.md) |
| Design | [docs/04_design.md](docs/04_design.md) |
| Code | [src/expense.py](src/expense.py) |
| Test | [docs/05_testing.md](docs/05_testing.md) |