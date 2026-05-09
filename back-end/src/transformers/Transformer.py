from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import ingestors

class Transformer(ABC):
    
    @abstractmethod
    def visit_amazonbook(self, amazonBook: 'ingestors.AmazonBook'):
        pass

    @abstractmethod
    def visit_datasetbook(self, datasetBook: 'ingestors.BookDataset'):
        pass

    @abstractmethod
    def visit_webscrapper_book(self, webscrapperBook: 'ingestors.WebScrapperBook'):
        pass

    @abstractmethod
    def visit_openlibrary(self, openLibraryBook: 'ingestors.OpenLibrary'):
        pass

    @abstractmethod
    def visit_book(self, book: 'ingestors.Book'):
        pass