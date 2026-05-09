# import os
# import pandas as pd
# import requests as r
# import lxml.html
# from bs4 import BeautifulSoup
# import concurrent.futures
# from great_tables import GT
# import webbrowser 
# from transformer import Transform

# class Ingestor:
#     __root = "../data"
#     __data_frames = []
#     __scraping_platform = "https://books.toscrape.com/catalogue/"
#     __transformer = Transform()

#     def ingest_web_scraping(self):
#         session = r.Session();
#         books = []
#         book_links = []


#         for i in range(0, 50):
#             current_page_link = self.__scraping_platform +  f"page-{i + 1}.html"
#             response = session.get(current_page_link)
#             soup = BeautifulSoup(response.content, 'html.parser')
#             prettied_page = soup.prettify();

#             tree = lxml.html.fromstring(prettied_page)
#             products = tree.find_class("product_pod")

#             for product in products:
#                 book_details_link = product.getchildren()[0].getchildren()[0]
#                 book_links.append(book_details_link.attrib['href']);

#         for book_link in book_links:
#             try:
#                 raw_page = session.get(self.__scraping_platform + book_link)
#                 book_page_soup = BeautifulSoup(raw_page.content, 'html.parser');
#                 prettied_book_page = book_page_soup.prettify();
        
#                 book_page_tree = lxml.html.fromstring(prettied_book_page)
#                 product_detail_container = book_page_tree.find_class("product_main");
#                 title = product_detail_container[0].getchildren()[0];
#                 price = product_detail_container[0].getchildren()[1];

#                 product_description = book_page_tree.get_element_by_id("product_description").getnext();
#                 rating_container = product_detail_container[0].getchildren()[3];
#                 stars = rating_container.attrib['class'].split(" ")[1]

#                 book = { 
#                     "title": title.text.strip()[:10], 
#                     "price": price.text.strip(), 
#                     "description": product_description.text.strip()[:10],
#                     "rating": stars}
                
#                 books.append(book)        
#             except:
#                 print("Something went wrong....anyways")
            
#         webscraping_dataframe = pd.DataFrame(books);
#         print(webscraping_dataframe.to_string())
    
#     def fetch_local_data(self, file_name):
#         try:
#             for chunk in pd.read_csv(file_name, sep=";", encoding="latin-1", on_bad_lines="skip", chunksize=10000):
#                 rows_fetched += 10000
#                 self.__transformer.transform_chunk_from_amazon_dataset()
#         except:
#             print(f"The file { file_name } doesn't exist.")

#     def ingest_local_datasets(self):
#         for file in os.scandir(self.__root):
#             self.fetch_local_data(file.path if file.is_dir() == False else f"{self.__root}/{file.name}/{file.name}")
        

#     def ingest_from_open_library(self):
#         base_url = "https://openlibrary.org/";

#         pass

#     def ingest_real_time_file(self):
#         pass