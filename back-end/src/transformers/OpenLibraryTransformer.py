from transformers.Transformer import Transformer
import ingestors

class OpenLibraryTransformer(Transformer):
    def visit_amazonbook(self, amazonBook: 'ingestors.AmazonBook'):
        print("visit amazon")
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

