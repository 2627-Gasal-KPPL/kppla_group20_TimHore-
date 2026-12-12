import json

DATA_FILE = "expenses.json"

print("Tambah pengeluaran. Format args: <nominal> <kategori> <judul> (R1)")

def is_valid_record(item):
    """Cek apakah satu record dari file punya bentuk yang benar."""
    return (
        isinstance(item, dict)
        and isinstance(item.get("title"), str)
        and item["title"].strip() != ""
        and isinstance(item.get("amount"), int)
        and not isinstance(item.get("amount"), bool)
        and item["amount"] > 0
        and isinstance(item.get("category"), str)
        and item["category"].strip() != ""
    )


def load_expenses():
    """Baca expenses.json. Jika belum ada atau rusak, kembalikan list kosong (R5)."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, OSError, UnicodeDecodeError):
        print("File data rusak, mulai dari daftar kosong")
        return []

    if not isinstance(data, list) or not all(is_valid_record(item) for item in data):
        print("File data rusak, mulai dari daftar kosong")
        return []
    return data


def save_expenses(expenses):
    """Tulis semua pengeluaran ke expenses.json (R5)."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2, ensure_ascii=False)


def add_expense(expenses, args):
    parts = args.split(maxsplit=2)
    if len(parts) < 3:
        print("Format salah. Gunakan: add <nominal> <kategori> <judul>")
        return

    amount_text, category, title = parts
    try:
        amount = int(amount_text)
    except ValueError:
        print("Nominal harus berupa angka")
        return
    if amount <= 0:
        print("Nominal harus lebih dari 0")
        return

    expenses.append({"title": title.strip(), "amount": amount, "category": category.lower()})
    print(f"Pengeluaran {len(expenses)} ditambahkan: {title.strip()}")



def delete_expense(expenses, args):
    """Hapus pengeluaran berdasarkan nomor (R3)."""
    if args.strip() == "":
        print("Format salah. Gunakan: delete <nomor>")
        return

    try:
        number = int(args.strip())
    except ValueError:
        print("Masukkan nomor")
        return
    if not 1 <= number <= len(expenses):
        print("Pengeluaran tidak ditemukan")
        return

    expenses.pop(number - 1)
    print(f"Pengeluaran {number} dihapus")


def show_total(expenses):
    """Tampilkan total keseluruhan dan total per kategori (R4)."""
    if not expenses:
        print("Belum ada pengeluaran")
        return

    per_category = {}
    for item in expenses:
        per_category[item["category"]] = per_category.get(item["category"], 0) + item["amount"]

    for category, amount in per_category.items():
        print(f"{category}: {amount}")
    print(f"Total: {sum(item['amount'] for item in expenses)}")

def list_expenses(expenses):
    """Tampilkan semua pengeluaran (R2)."""
    if not expenses:
        print("Belum ada pengeluaran")
        return
    for number, item in enumerate(expenses, start=1):
        print(f"{number}. {item['title']} - {item['amount']} ({item['category']})")


def main():
    expenses = load_expenses()

    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            save_expenses(expenses)
            print("Data tersimpan. Bye!")
            break

        if line == "":
            continue

        parts = line.split(maxsplit=1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        if command == "add":
            add_expense(expenses, args)
        elif command == "list":
            list_expenses(expenses)
        elif command == "delete":
            delete_expense(expenses, args)
        elif command == "total":
            show_total(expenses)
        elif command == "exit":
            save_expenses(expenses)
            print("Data tersimpan. Sukses")
            break
        else:
            print("Perintah tidak dikenal")


if __name__ == "__main__":
    main()
