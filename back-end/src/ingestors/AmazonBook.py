from ingestors.Ingestor import Ingestor
from data_handlers.DataHandler import DataHandler
import pandas as pd
import os
from data_handlers.PipelineManager import PipelineManager

class AmazonBook(Ingestor):
    file_name = os.path.join("..", "data", "amazon_books_metadata_sample_20k.csv")
    current_check = pd.DataFrame([])

    def accept(self, data_handler : DataHandler):
        data_handler.visit_amazonbook(self)

    def ingest(self, pipeline):
        try:
            for chunk in pd.read_csv(self.file_name, sep=",", encoding="latin-1", on_bad_lines="skip", chunksize=100000):
                self.current_check = chunk
                pipeline.execute_steps(self)
        except Exception as e:
            print(e)