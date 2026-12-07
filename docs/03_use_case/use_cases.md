# Use Cases: ExpenseCLI

![Use case diagram](use_case_diagram.png)

## UC1: Add Expense

- **Actor:** User
- **Requirement:** R1
- **Main steps:**
  1. User mengetik `add <nominal> <kategori> <judul>`
  2. App memeriksa nominal, kategori, dan judul
  3. App menyimpan pengeluaran baru
  4. App menampilkan "Pengeluaran <n> ditambahkan: <judul>"
- **Wrong input:**
  - Nominal bukan angka: app menampilkan "Nominal harus berupa angka"
  - Nominal nol atau negatif: app menampilkan "Nominal harus lebih dari 0"
  - Argumen kurang (tanpa kategori atau judul): app menampilkan "Format salah. Gunakan: add <nominal> <kategori> <judul>"

## UC2: List Expenses

- **Actor:** User
- **Requirement:** R2
- **Main steps:**
  1. User mengetik `list`
  2. App mengambil semua pengeluaran
  3. App menampilkan satu baris per pengeluaran: nomor, judul, nominal, kategori
- **Wrong input:**
  - Belum ada pengeluaran: app menampilkan "Belum ada pengeluaran"

## UC3: Delete Expense

- **Actor:** User
- **Requirement:** R3
- **Main steps:**
  1. User mengetik `delete <nomor>`
  2. App mencari pengeluaran dengan nomor tersebut
  3. App menghapus pengeluaran
  4. App menampilkan "Pengeluaran <n> dihapus"
- **Wrong input:**
  - Nomor tidak ada (misalnya `delete 99`): app menampilkan "Pengeluaran tidak ditemukan"
  - Bukan angka (misalnya `delete abc`): app menampilkan "Masukkan nomor"
  - Nomor tidak diisi: app menampilkan "Format salah. Gunakan: delete <nomor>"

## UC4: Show Total

- **Actor:** User
- **Requirement:** R4
- **Main steps:**
  1. User mengetik `total`
  2. App menjumlahkan semua nominal
  3. App menjumlahkan nominal per kategori
  4. App menampilkan total keseluruhan dan total tiap kategori
- **Wrong input:**
  - Belum ada pengeluaran: app menampilkan "Belum ada pengeluaran"

## UC5: Save and Load Data

- **Actor:** User
- **Requirement:** R5
- **Main steps:**
  1. User membuka app, lalu app membaca `expenses.json` dan memuat semua pengeluaran
  2. User mengetik `exit`
  3. App menulis semua pengeluaran ke `expenses.json`
  4. App menampilkan "Data tersimpan. Bye!"
- **Wrong input:**
  - `expenses.json` belum ada (pertama kali dijalankan): app mulai dengan daftar kosong
  - `expenses.json` rusak atau isinya tidak valid: app menampilkan "File data rusak, mulai dari daftar kosong" dan tetap berjalan

## Ringkasan Use Case dan Requirement

| Use Case | Requirement |
|----------|-------------|
| UC1: Add Expense | R1 |
| UC2: List Expenses | R2 |
| UC3: Delete Expense | R3 |
| UC4: Show Total | R4 |
| UC5: Save and Load Data | R5 |