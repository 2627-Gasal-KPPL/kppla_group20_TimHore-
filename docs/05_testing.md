# Testing: ExpenseCLI

## Cara Menjalankan Test

- Jalankan app dengan `python src/expense.py` dari folder utama repository.
- Hapus `expenses.json` sebelum mulai, supaya data awal kosong.
- Jalankan test berurutan dari T1, karena beberapa test memakai data dari test sebelumnya.

## Test Cases (Run 1)

| ID | Req | Input | Expected | Actual | Result |
|----|-----|-------|----------|--------|--------|
| T1 | R2 | `list` (data kosong) | `Belum ada pengeluaran` | `Belum ada pengeluaran`| Pass |
| T2 | R4 | `total` (data kosong) | `Belum ada pengeluaran` | `Belum ada pengeluaran` | Pass|
| T3 | R3 | `delete 1` (data kosong) | `Pengeluaran tidak ditemukan` | `Pengeluaran tidak ditemukan` | Pass|
| T4 | R1 | `add 15000 makan Nasi goreng` | `Pengeluaran 1 ditambahkan: Nasi goreng` | `Pengeluaran 1 ditambahkan: Nasi goreng` | Pass|
| T5 | R1 | `add 10000 transport Ojek` | `Pengeluaran 2 ditambahkan: Ojek` | `Pengeluaran 2 ditambahkan: Ojek` | Pass |
| T6 | R1 | `add 5000 minum Es teh manis` | `Pengeluaran 3 ditambahkan: Es teh manis`, kategori jadi `minum` | `Pengeluaran 3 ditambahkan: Es teh manis`, kategori jadi `minum`| Pass |
| T7 | R1 | `add abc makan Bakso` | `Nominal harus berupa angka` | `Nominal harus berupa angka` | Pass|
| T8 | R1 | `add 0 makan Bakso` | `Nominal harus lebih dari 0` | `Nominal harus lebih dari 0` | Pass |
| T9 | R1 | `add -5000 makan Bakso` | `Nominal harus lebih dari 0` | `Nominal harus lebih dari 0`| Pass|
| T10 | R1 | `add 15000` | `Format salah. Gunakan: add <nominal> <kategori> <judul>` | `Format salah. Gunakan: add <nominal> <kategori> <judul>`  | Pass|
| T11 | R1 | `add` | `Format salah. Gunakan: add <nominal> <kategori> <judul>` | `Format salah. Gunakan: add <nominal> <kategori> <judul>` | Pass |
| T12 | R2 | `list` | 3 baris: Nasi goreng, Ojek, Es teh manis | 3 baris: Nasi goreng, Ojek, Es teh manis| Pass|
| T13 | R4 | `total` |`makan: 15000`, `transport: 10000`, `minum: 5000`, `Total: 30000`| `makan: 15000`, `transport: 10000`, `minum: 5000`, `Total: 30000` | Pass|
| T14 | R3 | `delete 99` | `Pengeluaran tidak ditemukan` | `Pengeluaran tidak ditemukan` | Pass|
| T15 | R3 | `delete 0` | `Pengeluaran tidak ditemukan` | `Pengeluaran tidak ditemukan` | Pass |
| T16 | R3 | `delete abc` | `Masukkan nomor` | `Masukkan nomor` | Pass |
| T17 | R3 | `delete` | `Format salah. Gunakan: delete <nomor>` | `Format salah. Gunakan: delete <nomor>`  | Pass |
| T18 | R3 | `delete 1` | `Pengeluaran 1 dihapus` | `Pengeluaran 1 dihapus` | Pass |
| T19 | R2 | `list` (setelah T18) | `1. Ojek - 10000 (transport)`, `2. Es teh manis - 5000 (minum)` | `1. Ojek - 10000 (transport)`, `2. Es teh manis - 5000 (minum)`| Pass |
| T20 | R5 | `exit` | `Data tersimpan. Sukses`, file `expenses.json` muncul | `Data tersimpan. Sukses`, file `expenses.json` muncul | Pass |
| T21 | R5 | Jalankan app lagi, lalu `list` | Data yang sama seperti T19 masih ada | Data yang sama seperti T19 masih ada | Pass |
| T22 | R5 | Hapus `expenses.json`, jalankan app, lalu `list` | `Belum ada pengeluaran`, app tidak crash | `Belum ada pengeluaran`, app tidak crash | Pass |
| T23 | Design | `halo` | `Perintah tidak dikenal` | `Perintah tidak dikenal` | Pass |
| T24 | Design | `LIST` | Sama seperti `list` | Sama seperti `list` | Pass |
| T25 | Design | Tekan Enter saja | Tidak ada output, prompt muncul lagi | Tidak ada output, prompt muncul lagi  | Pass |

## Summary

26 test cases. Run 1: 26 pass, 0 fail.
Semua requirement (R1-R5) sudah diuji, termasuk input salah dan edge case.
