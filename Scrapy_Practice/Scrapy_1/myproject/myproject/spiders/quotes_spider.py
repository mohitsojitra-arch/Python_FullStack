
# python -m scrapy runspider ........FileName


# ------------------------------------------------------------

# Scrap Data Store in json file


#  python -m scrapy runspider .\myproject\spiders\quotes_spider.py -O output1.json


# import scrapy

# class QuotesSpider(scrapy.Spider):
#     name = "quotes"
    
#     start_urls = [
#         "https://quotes.toscrape.com/page/1/",
#     ]

#     def parse(self, response):
#         for quote in response.css("div.quote"):
#             yield {
#                 "text": quote.css("span.text::text").get(),
#                 "author": quote.css("small.author::text").get(),
#                 "tags": quote.css("div.tags a.tag::text").getall(),
#             }

# ------------------------------------------------------------









# ------------------------------------------------------------

# 2  Following Links 

# import scrapy


# class QuotesSpider(scrapy.Spider):
#     name = "quotes"
#     start_urls = [
#         "https://quotes.toscrape.com/page/1/",
#         "https://quotes.toscrape.com/page/2/",
#          "https://quotes.toscrape.com/page/3/",
#     ]

#     def parse(self, response):
#         for quote in response.css("div.quote"):
#             yield {
#                 "text": quote.css("span.text::text").get(),
#                 "author": quote.css("span small::text").get(),
#                 "tags": quote.css("div.tags a.tag::text").getall(),
#             }

#         next_page = response.css("li.next a::attr(href)").get()
#         if next_page is not None:
#             yield response.follow(next_page, callback=self.parse)


#------------------------------------------------------------


#------------------------------------------------------------


# scrapy crawl quotes -O quotes-humor.json -a tag=humor   
# scrapy crawl quotes -O quotes-humor.json -a tag=.......  
# scrapy crawl quotes -O quotes-humor.json -a tag=Books  


# 3  Using Spider Argument


# import scrapy


# class QuotesSpider(scrapy.Spider):
#     name = "quotes"

#     async def start(self):
#         url = "https://quotes.toscrape.com/"
#         tag = getattr(self, "tag", None)
#         if tag is not None:
#             url = url + "tag/" + tag
#         yield scrapy.Request(url, self.parse)

#     def parse(self, response):
#         for quote in response.css("div.quote"):
#             yield {
#                 "text": quote.css("span.text::text").get(),
#                 "author": quote.css("small.author::text").get(),
#             }

#         next_page = response.css("li.next a::attr(href)").get()
#         if next_page is not None:
#             yield response.follow(next_page, self.parse)


#------------------------------------------------------------



# import scrapy


# class MySpider(scrapy.Spider):
#     name = "example.com"
#     allowed_domains = ["quotes.toscrape.com/page"]
#     start_urls = [
#         "https://quotes.toscrape.com/page/1/",
#         "https://quotes.toscrape.com/page/2/",
#         "https://quotes.toscrape.com/page/3/",
#     ]

#     def parse(self, response):
#         self.logger.info("A response from %s just arrived!", response.url)




# ---------------------------------------

# import scrapy


# class MySpider(scrapy.Spider):
#     name = "example.com"
#     allowed_domains = ["example.com"]
#     start_urls = [
#         "http://www.example.com/1.html",
#         "http://www.example.com/2.html",
#         "http://www.example.com/3.html",
#     ]

#     def parse(self, response):
#         for h3 in response.xpath("//h3").getall():
#             yield {"title": h3}

#         for href in response.xpath("//a/@href").getall():
#             yield scrapy.Request(response.urljoin(href), self.parse)


# ---------------------



# import scrapy
# from pydantic import BaseModel
# from scrapy_spider_metadata import Args


# class MyParams(BaseModel):
#     pages: int


# class BookSpider(Args[MyParams], scrapy.Spider):
#     name = "bookspider"
#     start_urls = ["http://books.toscrape.com/catalogue"]

#     async def start(self):
#         for start_url in self.start_urls:
#             for index in range(1, self.args.pages + 1):
#                 yield scrapy.Request(f"{start_url}/page-{index}.html")

#     def parse(self, response):
#         book_links = response.css("article.product_pod h3 a::attr(href)").getall()
#         for book_link in book_links:
#             yield response.follow(book_link, self.parse_book)

#     def parse_book(self, response):
#         yield {
#             "title": response.css("h1::text").get(),
#             "price": response.css("p.price_color::text").get(),
#         }



# ---------------------


