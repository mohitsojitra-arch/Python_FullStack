from itemloaders import ItemLoader
from itemloaders.processors import TakeFirst, MapCompose
from parsel import Selector

# 1. Define a custom loader with cleaning rules
class ProductLoader(ItemLoader):
    default_output_processor = TakeFirst()
    # Strip whitespace and remove '$' from the price
    price_in = MapCompose(str.strip, lambda x: x.replace('$', ''))

# 2. Sample HTML
html = '<div class="title">Wireless Mouse</div><span class="price"> $29.99 </span>'
selector = Selector(text=html)

# 3. Extract and load data
loader = ProductLoader(selector=selector)
loader.add_css('title', '.title::text')
loader.add_css('price', '.price::text')

item = loader.load_item()
print(item)
# Output: {'title': 'Wireless Mouse', 'price': '29.99'}
