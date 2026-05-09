from transformers.Transformer import Transformer
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import ingestors

class AmazonTransformer(Transformer):
    def visit_amazonbook(self, amazonBook: 'ingestors.AmazonBook'):
        print(amazonBook.current_check.columns)
        pass

    def visit_datasetbook(self, datasetBook: 'ingestors.BookDataset'):
        print("visit datasetbook")
        pass

    def visit_webscrapper_book(self, webscrapperBook: 'ingestors.WebScrapperBook'):
        print("visit webscrapper")
        pass

    def visit_openlibrary(self, openLibraryBook: 'ingestors.OpenLibrary'):
        print("visit openlibrary")
        pass

    def visit_book(self, book: 'ingestors.Book'):
        print("visit book")
        pass
