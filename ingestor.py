import os
import pandas as pd
import requests as r
import lxml
from bs4 import BeautifulSoup

class Ingestor:
    __root = "./data"
    __data_frames = []
    __scraping_platform = "https://books.toscrape.com/"

    def ingest_web_scraping(self):
        response = r.get(self.__scraping_platform)
        soup = BeautifulSoup(response.content, 'html.parser')
        prettied_page = soup.prettify();

        tree = lxml.html.fromstring(prettied_page)
        print(type(tree))
        print(tree.tag)
        print(tree.text)
        print(tree.attrib)
        print(tree.tail)
    
    def ingest_local_datasets(self):
        for file in os.scandir(self.__root):
            file_name = f"{self.__root}/{file.name}/{file.name}"

            df = pd.read_csv(file_name, sep=";", encoding='latin-1', on_bad_lines="skip")
            self.__data_frames.append(df)

        for df in self.__data_frames:
            print(df)
            

    def ingest_real_time_file(self):
        pass