from ingestors.Ingestor import Ingestor
from data_handlers.DataHandler import DataHandler
import pandas as pd
import os

class BookDataset(Ingestor):
    file_name = os.path.join("..", "data", "BooksDataset.csv", "BooksDataset.csv")
    current_check = pd.DataFrame([])
    
    def accept(self, data_handler : DataHandler):
        data_handler.visit_datasetbook(self)

    def ingest(self, pipeline):
        try:
            for chunk in pd.read_csv(self.file_name, sep=",", encoding="latin-1", on_bad_lines="skip", chunksize=100000):
                self.current_check = chunk
                pipeline.execute_steps(self)
        except Exception as e:
            print(e)