from ingestors.Ingestor import Ingestor
from transformers.Transformer import Transformer
import pandas as pd
import requests as r
import lxml.html
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed
from data_handlers.DataHandler import DataHandler

class WebScrapperBook(Ingestor):
    __scraping_platform = "https://books.toscrape.com/catalogue/"

    def fetch_book(self, session, book_link):
        try:
            raw_page = session.get(self.__scraping_platform + book_link)
            book_page_soup = BeautifulSoup(raw_page.content, 'html.parser');
            prettied_book_page = book_page_soup.prettify();
    
            book_page_tree = lxml.html.fromstring(prettied_book_page)
            product_detail_container = book_page_tree.find_class("product_main");
            title = product_detail_container[0].getchildren()[0];
            price = product_detail_container[0].getchildren()[1];

            product_description = book_page_tree.get_element_by_id("product_description").getnext();
            rating_container = product_detail_container[0].getchildren()[3];
            stars = rating_container.attrib['class'].split(" ")[1]

            book = { 
                "title": title.text.strip()[:10], 
                "price": price.text.strip(), 
                "description": product_description.text.strip()[:10],
                "rating": stars}
            
            return book
        except:
            print("Something went wrong....anyways")
            return None

    def accept(self, data_handler : DataHandler):
        data_handler.visit_webscrapper_book(self)
    
    def ingest(self, pipeline):
        session = r.Session();
        books = []
        book_links = []

        print("Started web scrapping books...")
        for i in range(0, 50):
            current_page_link = self.__scraping_platform +  f"page-{i + 1}.html"
            response = session.get(current_page_link)
            soup = BeautifulSoup(response.content, 'html.parser')
            prettied_page = soup.prettify();

            tree = lxml.html.fromstring(prettied_page)
            products = tree.find_class("product_pod")

            for product in products:
                book_details_link = product.getchildren()[0].getchildren()[0]
                book_links.append(book_details_link.attrib['href']);

        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(self.fetch_book, session, link) for link in book_links]

            for i, future in enumerate(as_completed(futures)):
                result = future.result()
                if result:
                    books.append(result)
            
        webscraping_dataframe = pd.DataFrame(books);

        pipeline.execute_steps(self)