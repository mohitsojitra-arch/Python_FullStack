import scrapy
from images.items import MediaItem


class MediaSpider(scrapy.Spider):
    name = 'media_spider'

    allowed_domains = ["indiatoday.in"]
    start_urls = ["https://www.indiatoday.in/"]

    def parse(self, response):
        item = MediaItem()

        raw_images = response.css('img::attr(src)').getall()
        item['image_urls'] =[response.urljoin(url) for url in raw_images]

        yield item
