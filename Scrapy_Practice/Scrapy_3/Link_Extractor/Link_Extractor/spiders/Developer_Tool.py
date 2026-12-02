import scrapy

class ApiQuotesSpider(scrapy.Spider):
    name = "Developer_Tool"
    page = 1
    start_urls = ["https://quotes.toscrape.com"]

    def parse(self, response):
        # Parse the JSON response directly
        data = response.json()
        for quote in data["quotes"]:
            yield {
                "text": quote["text"],
                "author": quote["author"]["name"],
            }

        if data["has_next"]:
            self.page += 1
            next_url = f"https://toscrape.com{self.page}"
            yield scrapy.Request(url=next_url, callback=self.parse)
