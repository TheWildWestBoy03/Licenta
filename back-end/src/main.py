import ingestors
import data_handlers
from data_handlers.PipelineManager import PipelineManager
import pandas as pd

def main():
    pipeline = PipelineManager()
    ingestors_list = [ingestors.AmazonBook(), ingestors.BookDataset(), ingestors.Book(), ingestors.OpenLibrary()]
    data_processors = [data_handlers.Cleaner(), data_handlers.Transformer()]

    # Add them individually to the pipeline
    pipeline.add_step(data_processors[0])
    pipeline.add_step(data_processors[1])

    print("Starting etl pipeline...")

    for ingestor in ingestors_list:
        ingestor.ingest(pipeline)

if __name__ == "__main__":
    main()
