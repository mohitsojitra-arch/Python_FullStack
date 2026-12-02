# python -m scrapy crawl Link1 -o link.json


import scrapy
from scrapy.linkextractors import LinkExtractor

class Link1(scrapy.Spider):
    name = "Link1_Extractor"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]


    link_extractor = LinkExtractor(
        allow=r"/page/\d+/",       # Only match pagination links
        deny=r"/tag/",            # Ignore tag links
        restrict_css="ul.pager"   # Only look inside the pagination element
    )

    def parse(self, response):
        links = self.link_extractor.extract_links(response)

        for link in links:
            yield {
                "url": link.url,
                "text": link.text.strip(),
            }
            yield response.follow(link.url, callback=self.parse)
