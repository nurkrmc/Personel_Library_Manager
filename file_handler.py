import csv


def export_to_csv(books, filepath):
    try:
        with open(filepath, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["title"])

            for book in books:
                writer.writerow([book])

        print("CSV dosyasi olusturuldu.")

    except OSError as hata:
        print("CSV hatasi:", hata)


def import_from_csv(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            reader = csv.reader(file)

            header = next(reader, None)

            books = []

            for row in reader:
                if row and row[0].strip():
                    books.append(row[0])

            return books

    except FileNotFoundError:
        print("CSV dosyasi bulunamadi.")
        return []

    except OSError as hata:
        print("Dosya hatasi:", hata)
        return []