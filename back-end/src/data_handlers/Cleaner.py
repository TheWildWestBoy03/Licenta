from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
from data_handlers.DataHandler import DataHandler
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import chi2_contingency

if TYPE_CHECKING:
    import ingestors

class Cleaner(DataHandler):
    def visit_amazonbook(self, amazonBook: 'ingestors.AmazonBook'):
        df_clean = amazonBook.current_check.loc[:, amazonBook.current_check.columns != "bought_together"]
        df_clean = df_clean.dropna()
        df_final = df_clean
        
        columns = df_clean.select_dtypes(exclude='int64', include=["str", "object"])
        columns = [c for c in columns if df_clean[c].nunique() < 100]
        # print(df_final.head())

        for i, column1 in enumerate(columns):
            for column2 in columns[i+1:]:
                crosstab_table = pd.crosstab(df_clean[column1], df_clean[column2])
                ChiSqResult = chi2_contingency(crosstab_table)

                alpha = 0.05
                if ChiSqResult[1] < alpha: 
                    print(f"Columns {column1} and {column2} are related")                
                    # df_final = df_final.loc[:, df_final.columns != column2]

        # print(df_final.shape)

        amazonBook.current_check = df_final
        pass

    def visit_datasetbook(self, datasetBook: 'ingestors.BookDataset'):
        df_clean = datasetBook.current_check.dropna()

        df_final = df_clean
        # print(df_final.shape)

        columns = df_clean.select_dtypes(exclude='int64', include=["str", "object"])
        columns = [c for c in columns if df_clean[c].nunique() < 100]

        for i, column1 in enumerate(columns):
            for column2 in columns[i+1:]:
                crosstab_table = pd.crosstab(df_clean[column1], df_clean[column2])
                ChiSqResult = chi2_contingency(crosstab_table)

                alpha = 0.05
                if ChiSqResult[1] < alpha: 
                    # print(f"Columns {column1} and {column2} are related")                
                    df_final = df_final.loc[:, df_final.columns != column2]

        correlations = df_clean.corr(numeric_only=True)

        # print(df_final.shape)
        datasetBook.current_check = df_final
        pass

    def visit_webscrapper_book(self, webscrapperBook: 'ingestors.WebScrapperBook'):
        print("Cleaning scrapped books")

        pass

    def visit_openlibrary(self, openLibraryBook: 'ingestors.OpenLibrary'):
        print("Cleaning open library books")

        pass

    def visit_book(self, book: 'ingestors.Book'):
        df_clean = book.current_check.dropna()

        df_final = df_clean
        print(df_final.shape)

        columns = df_clean.select_dtypes(exclude='int64', include=["str", "object"])
        columns = [c for c in columns if df_clean[c].nunique() < 100]

        for i, column1 in enumerate(columns):
            for column2 in columns[i+1:]:
                crosstab_table = pd.crosstab(df_clean[column1], df_clean[column2])
                ChiSqResult = chi2_contingency(crosstab_table)

                alpha = 0.05
                if ChiSqResult[1] < alpha: 
                    print(f"Columns {column1} and {column2} are related")                
                    df_final = df_final.loc[:, df_final.columns != column2]

        correlations = df_clean.corr(numeric_only=True)

        book.current_check = df_final
        pass