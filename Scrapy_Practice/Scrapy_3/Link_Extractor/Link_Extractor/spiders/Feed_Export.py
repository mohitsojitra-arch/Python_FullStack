# # Overwrite output.json with the scraped data
# scrapy crawl quotes -O output.json

# # Export to CSV instead
# scrapy crawl quotes -O output.csv



import scrapy

class QuotesSpider(scrapy.Spider):
    name = "Feed_Export"
    start_urls = ["https://quotes.toscrape.com"]

    def parse(self, response):
        for quote in response.css("div.quote"):
            yield {
                "text": quote.css("span.text::text").get(),
                "author": quote.css("small.author::text").get(),
            }
