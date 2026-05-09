from ingestors.Ingestor import Ingestor
from data_handlers.DataHandler import DataHandler

class OpenLibrary(Ingestor):
    def accept(self, transformer : DataHandler):
        transformer.visit_openlibrary(self)

    def ingest(self, pipeline):
        pass