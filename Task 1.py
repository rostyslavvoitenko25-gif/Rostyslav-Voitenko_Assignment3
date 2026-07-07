book_profile = {
    "title": "Основи програмування",
    "author": "Іван Петренко",
    "year": 2023,
    "publisher_info": {
        "name": "Наукова думка",
        "city": "Київ"
    }
}

title = book_profile["title"]
author = book_profile["author"]
publisher_name = book_profile["publisher_info"]["name"]
city = book_profile["publisher_info"]["city"]
print(f'Книга "{title}" автора {author} була видана у місті {city}.')
if "year" in book_profile:
    print(book_profile["year"])
else:
    print("Рік видання невідомий")

book_profile["genre"] = "Наукова література"
book_profile["number of pages"] = 250
print(f'Жанр книги: {book_profile["genre"]}, обсяг: {book_profile["number of pages"]}.')