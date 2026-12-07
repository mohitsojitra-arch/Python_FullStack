import scrapy
from images.items import MediaItem


class MediaSpider(scrapy.Spider):
    name = 'media_spider'

    allowed_domains = [
        "indiatoday.in",
        "tosshub.com"
    ]

    start_urls = ["https://www.indiatoday.in/"]

    async def parse(self, response):

        item = MediaItem()

        raw_images =response.css(
            'img::attr(src), img::attr(data-src), img::attr(data-original)'
        ).getall()

        item['image_urls'] =[
            response.urljoin(url)
            for url in raw_images
            if url
            and url.startswith(('http://', 'https://', '/'))
            and not url.startswith('data:')
        ]

        yield  item
