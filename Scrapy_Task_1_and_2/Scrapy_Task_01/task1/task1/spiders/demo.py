# Article title  ---
# Article URL   ---
# Author name   ----
# Published date  ---
# Article description   ---
# Article content (where publicly accessible)  ---
# News category   ---
# Featured image URL (where available)   ---

import scrapy

class DemoSpider(scrapy.Spider):
    name = "demo"

    allowed_domains = ["indiatoday.in"]
    start_urls = ["https://www.indiatoday.in/"]

    def parse(self, response):
        articles = response.css("article")
        for article in articles:
            article_url = article.css("a::attr(href)").get()
            article_data = {
                "Article_Title": article.css("div.story__cat h4::text").get(),
                "Article_URL": article_url,
                "Article_Description": article.css("div.B1S3_story__shortcont__inicf p::text").get(),
                "Article_Img_URL": article.css("div.thumb img::attr(src)").get(),
            }

            if article_url:          
                yield response.follow( article_url,callback=self.parse_article,meta={"article_data": article_data})
            else:
                yield article_data


    def parse_article(self, response):
        article_data = response.meta["article_data"]
        article_data.update({"Article_Title": response.css("h1::text").get(),
            "Author_Name": response.css('a.jsx-c6edd7357d784f76::text').get(),
            "Published_Date": response.css('meta[property="article:published_time"]::attr(content)').get(),
            "Article_Description": response.css('meta[name="description"]::attr(content)').get(),
            "Article_Content": response.css("div.description p::text").getall(),
            "News_Category": response.css('meta[property="article:section"]::attr(content)').get(),
            "Featured_Image_URL": response.css('meta[property="og:image"]::attr(content)').get(),
        })
        yield article_data
