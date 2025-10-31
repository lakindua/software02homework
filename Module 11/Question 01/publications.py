class Publications:
    def __init__(self,name):
        self.name = name

class Book(Publications):
    def __init__(self,book,author,page_count):
        self.author = author
        self.page_count = page_count
        self.book = book

    def print_info(self):
        print(f"Book : {self.book}")
        print(f"Author: {self.author}")
        print(f"Page count: {self.page_count}")


class Magazine(Publications):
    def __init__(self,magazine,chief_editor):
        self.chief_editor = chief_editor
        self.magazine = magazine

    def print_info(self):
        print(f"\nMagazine: {self.magazine}")
        print(f"Chief_editor: {self.chief_editor}")