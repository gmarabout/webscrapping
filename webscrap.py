import asyncio
import sys
from typing import Iterable, Optional

import aiohttp
from bs4 import BeautifulSoup


class Crawler:
    def __init__(
        self,
        urls: Iterable[str],
        num_workers: Optional[int] = 10,
        limit: Optional[int] = 100,
    ):
        self.start_urls = set(urls)
        self.to_visit: asyncio.Queue = asyncio.Queue()
        self.seen: set = set()
        self.done: set = set()

        self.num_workers = num_workers
        self.total = 0
        self.limit = limit

    async def run(self):
        """Run the crawler"""
        self.on_found_links(self.start_urls)

        workers = [asyncio.create_task(self.worker) for _ in range(self.num_workers)]

        self.to_visit.join()
        for worker in workers:
            worker.done()

    async def on_found_links(self, urls: set[str]):
        new = urls - self.seen
        self.seen.update(new)
        for url in new:
            await self.add_to_visit(url)

    async def add_to_visit(self, url):
        if self.total > self.limit:
            return
        self.total += 1
        await self.to_visit.put(url)

    async def worker(self):
        """Run a worker"""

    async def parse_html(self, html):
        """Parse the HTML and extract links"""


async def crawl(url: str):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            html = await response.text()
            return await parse_html(html)


async def parse_html(html):
    soup = BeautifulSoup(html, "html.parser")
    results = []
    for anchor in soup.find_all("a"):
        link_url = anchor.get("href")
        results.append(link_url)
        print(f"{link_url=}")
    return results


async def main(urls: Iterable[str]):
    tasks = [asyncio.create_task(crawl(url)) for url in urls]
    done, pending = await asyncio.wait(tasks, timeout=5)


if __name__ == "__main__":
    urls = sys.argv[1:]
    print(f">>>> {urls=}")
    asyncio.run(main(urls))
