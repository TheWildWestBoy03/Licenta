import pandas as pd
from typing import TYPE_CHECKING, Dict
from data_handlers.DataHandler import DataHandler

if TYPE_CHECKING:
    import ingestors

class Transformer(DataHandler):
    TARGET_COLUMNS = [
        'title', 'author', 'publisher', 'price', 
        'main_category', 'publisher_year', 'isbn', 'source'
    ]

    def _format_dataframe(self, df: pd.DataFrame, mapping: Dict[str, str], source_name: str) -> pd.DataFrame:
        return (df.rename(columns=mapping)
                  .assign(source=source_name)
                  .reindex(columns=self.TARGET_COLUMNS))

    def visit_amazonbook(self, amazonBook: 'ingestors.AmazonBook') -> pd.DataFrame:
        mapping = {
            "title": "title",
            'author_name': 'author',
            "publisher_year": "publisher_date",
            'publisher': 'publisher',
            'average_rating': 'rating',
            'price': 'price'
        }

        amazonBook.current_check = self._format_dataframe(amazonBook.current_check, mapping, "Amazon")
        amazonBook.current_check.to_csv("cleaned_data.csv", mode='a')

        return amazonBook.current_check

    def visit_datasetbook(self, datasetBook: 'ingestors.BookDataset') -> pd.DataFrame:
        mapping = {
            "Title": "title",
            'Authors': 'author',
            'Publish Date': 'publisher_year',
            'Publisher': 'publisher',
            'Price': 'price'
        }

        datasetBook.current_check = self._format_dataframe(datasetBook.current_check, mapping, "Kaggle_Dataset")
        datasetBook.current_check.to_csv("cleaned_data.csv", mode='a')

        return datasetBook.current_check

    def visit_webscrapper_book(self, webscrapperBook: 'ingestors.WebScrapperBook') -> pd.DataFrame:
        pass

    def visit_openlibrary(self, openLibraryBook: 'ingestors.OpenLibrary') -> pd.DataFrame:
        pass

    def visit_book(self, book: 'ingestors.Book') -> pd.DataFrame:
        mapping = {
            'Book-Title': 'title',
            'Book-Author': 'author',
            'Year-Of-Publication': 'publisher_year',
            'Publisher': 'publisher',
            'ISBN': 'isbn'
        }

        book.current_check = self._format_dataframe(book.current_check, mapping, "Kaggle_Dataset")
        book.current_check.to_csv("cleaned_data.csv", mode='a')

        return book.current_check
