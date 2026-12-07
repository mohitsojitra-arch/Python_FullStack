# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

from dataclasses import dataclass


@dataclass
class ImagesItem:
    # define the fields for your item here like:
    # name: str | None = None
    pass





import scrapy

class MediaItem(scrapy.Item):
    image_urls = scrapy.Field()
    images = scrapy.Field()
