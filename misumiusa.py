import asyncio
import uuid
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode
from bs4 import BeautifulSoup

async def pagination_misumi_usa():
    """
    Paginates over the Misumi USA(us)) website with a url.
    Args:
    url : The url to navigate to the Misumi USA(us) website to perform pagination, e.g. "https://us.misumi-ec.com/"


    Returns:
    None
    
    """
    session_id = str(uuid.uuid4())

    browser_config = BrowserConfig(
        headless=False,
        browser_type="Chromium",
        verbose=True,
        viewport_width=1400,
        viewport_height=1000
    )

    base_url = (
        "https://us.misumi-ec.com/vona2/detail/110300001860/?list=PageCategory&seriesCode=110300001860&tab=codeList"
    )

    run_config = CrawlerRunConfig(
        wait_until="domcontentloaded",
        delay_before_return_html=5,
        simulate_user=True,
        cache_mode=CacheMode.BYPASS,
        page_timeout=60000
    )

    async with AsyncWebCrawler(config=browser_config) as crawler:
        page = 1

        while True:
            url = f"{base_url}&Page={page}"
            print(f"\n Fetching page {page}")

            try:
                result = await crawler.arun(url=url, config=run_config)
            except Exception as e:
                print(f" Crawl error on page {page}: {e}")
                break

            soup = BeautifulSoup(result.html or "", "html.parser")
            title = soup.title.text.strip() if soup.title else ""
            print(f"Title: {title}")

            if "PAGE NOT FOUND" in title.upper():
                print(" Reached last page. Stopping pagination.")
                break

            print(f" Valid page {page} scraped")
            page += 1

if __name__ == "__main__":
    asyncio.run(pagination_misumi_usa())



