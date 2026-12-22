import csv
import xml.etree.ElementTree


class Books:
    def __init__(self, filename):
        self.filename = filename

    def lines_longer_30_characters(self):
        with open(self.filename, "r") as csv_file:
            reader = csv.DictReader(csv_file, delimiter=";")
            count = 0

            for line in reader:
                title = line["Book-Title"]
                if len(title) > 30:
                    count += 1

            print(count)

    def find_book_atleast_150_rubles(self):
        with open(self.filename, "r") as csv_file:
            reader = csv.DictReader(csv_file, delimiter=";")
            searching_author = "Mitch Albom"
            book_is_found = False

            for line in reader:
                title = line["Book-Title"]
                author = line["Book-Author"]
                price = float(line["Price"].replace(",", "."))

                if (author.lower() == searching_author.lower()) and (price >= 150):
                    print(title)
                    book_is_found = True

            if not(book_is_found):
                print(f"Книги автора {searching_author} стоимостью от 150 рублей не найдены")

    def generator_of_bibligraphy(self):
        with open(self.filename, "r") as csv_file:
            reader = csv.DictReader(csv_file, delimiter=";")
            text_of_new_file = ""

            for i, line in enumerate(reader, start=1):
                author = line["Book-Author"]
                title = line["Book-Title"]
                year = line["Year-Of-Publication"]

                text_of_new_file += f"{i}. {author}. {title} - {year}\n"
                if i == 20:
                    break

            with open('result.txt', 'w') as output:
                output.write(text_of_new_file)

    def list_of_publishers(self):
        with open(self.filename, "r") as csv_file:
            reader = csv.DictReader(csv_file, delimiter=";")
            publishers = []

            for line in reader:
                publisher = line["Publisher"]
                if publisher not in publishers:
                    publishers.append(publisher)

            print("Издательства: ", publishers)

    def top_20_books(self):
        with open(self.filename, "r") as csv_file:
            reader = csv.DictReader(csv_file, delimiter=";")
            downloads_and_titles = []

            for line in reader:
                title = line["Book-Title"]
                download = int(line["Downloads"])
                downloads_and_titles.append((download, title))

            downloads_and_titles.sort()

            top = "Топ 20 популярных книг:\n"
            for i in range(1, 21):
                adding_title = downloads_and_titles[-i][1]
                top += f"{i}. {adding_title}\n"

            print(top)


class Currency:
    def __init__(self, xml_file):
        self.xml_file = xml_file

    def average_value(self):
        tree = xml.etree.ElementTree.parse(self.xml_file)
        root = tree.getroot()

        values = []
        for valute in root.findall('Valute'):
            value_str = valute.find('Value').text
            value_float = float(value_str.replace(",", "."))
            values.append(value_float)

        average_value = sum(values) / len(values)
        print("Среднее значение: ", average_value)


if __name__ == "__main__":
    books = Books("books-en.csv")
    books.lines_longer_30_characters()
    books.find_book_atleast_150_rubles()
    # books.generator_of_bibligraphy()
    books.list_of_publishers()
    books.top_20_books()

    currency = Currency("currency.xml")
    currency.average_value()
