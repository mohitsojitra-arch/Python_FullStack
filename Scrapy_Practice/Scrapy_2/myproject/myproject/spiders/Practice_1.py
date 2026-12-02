

# 1 genspider Command
# python -m scrapy genspider Practice_1 quotes.toscrape.com


# 2 Crawl Command
# python -m scrapy crawl Practice_1


# 3 Check Command 
# python -m scrapy check Practice_1



# 4 List Command
# python -m scrapy list


# 5  Edit Command 
# The scrapy edit command opens a specific spider's Python file directly in your default text editor so you can modify its code without manually navigating through your project folders
# Python -m scrapy edit Practice_1


#  6 Fetch Command 
# The scrapy fetch command downloads a web page using Scrapy's downloader and outputs the raw response (usually HTML) directly to your terminal.
# python -m scrapy fetch https://quotes.toscrape.com/tag/books/

# 7  View Command 
# The view command in Scrapy downloads a webpage using Scrapy’s engine and opens the exact HTML response in your local web browser
# python -m scrapy view https://quotes.toscrape.com/tag/books/

# 8 Shell Command 
#    The scrapy shell command launches an interactive Python console for testing and debugging your web scraping code quickly without having to run an entire spider.
# python -m scrapy shell https://quotes.toscrape.com/tag/books/



#  9 Parse Command 
# The scrapy parse command is used to fetch a single URL and process it using your spider's parsing methods. It is primarily a debugging tool that lets you quickly verify what items and follow-up requests a specific spider callback generates without running a full crawl.
# scrapy parse [options] <url>
# scrapy parse --spider=shop_spider -c parse_product -d 2 -v "https://example.com"



# 10  Setting Command
# python -m scrapy settings --get BOT_NAME 
#  python -m scrapy settings --get DOWNLOAD_DELAY
# python -m  scrapy settings --get DOWNLOAD_DELAY --spider myproject


#  11 Runspider Command
# The runspider command in Scrapy is used to execute a spider contained inside a standalone Python file without needing to create a full Scrapy project.
# python -m scrapy runspider myspider.py
# python -m scrapy runspider myspider.py -o output.json


#  12 Version Command 
# python -m scrapy version [-v]
# python -m scrapy version



# 13 Genrequest Command
# The genrequest command in Scrapy (introduced in Scrapy 2.20.0) converts a cURL command into the equivalent Python code for a Scrapy Request object.
# It is primarily used to save time when replicating browser network requests (such as those copied as cURL from Chrome or Firefox DevTools) directly into a Scrapy spider.

# scrapy genrequest 'curl -X POST https://example.com -H "Authorization: Bearer token123"'


# Request(
#     url="https://example.com",
#     method="POST",
#     headers={"Authorization": "Bearer token123"},
# )



# 14 Bench Command

# scrapy bench command runs a quick performance test to measure how fast Scrapy can crawl on your current hardware and system environment.

#  python -m scrapy bench


# 15  Complete

# In Scrapy (introduced in version 2.20.0), the complete command generates a shell completion script for Bash, Zsh, or fish.

#  python -m scrapy complete <bash|fish|zsh>

