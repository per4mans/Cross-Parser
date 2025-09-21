import asyncio
import aiohttp
import random
from tenacity import retry, wait_fixed
from aiohttp_socks import ProxyConnector

class SearchService:
    def __init__(self, proxy_urls=None):
        self.timeout = aiohttp.ClientTimeout(
            total=10,
            connect=3,
            sock_connect=3,
            sock_read=3
        )
        self.proxy_urls = proxy_urls or []
        self.headers = {
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "ru-RU,ru;q=0.9",
            "Referer": "https://emex.ru/",
            "Origin": "https://emex.ru",
            "Connection": "keep-alive"
            "Accept-Encoding" "gzip, deflate, br",
            "Cache-Control": "no-cache",
            "Pragma": "no-cache",
            "DNT": "1",
            "Upgrade-Insecure-Requests": "1",
            "Sec-GPC": "1"
        }

    @retry(wait=wait_fixed(2))
    async def _parse_data(self, query) -> dict:
        await asyncio.sleep(random.uniform(0.1, 0.7))
        
        proxy_url = random.choice(self.proxy_urls) if self.proxy_urls else None
        
        try:
            connector = ProxyConnector.from_url(proxy_url) if proxy_url else None
            
            async with aiohttp.ClientSession(
                timeout=self.timeout,
                headers=self.headers,
                connector=connector
            ) as session:
                async with session.get(
                    url="https://emex.ru/api/search/search2",
                    params={"searchString": query},
                    ssl=False 
                ) as response:
                    if response.status != 200:
                        print(f"Ошибка HTTP ({response.status}) через прокси: {proxy_url}")
                        response.raise_for_status()
                    
                    return await response.json()
        
        except Exception as e:
            error_msg = str(e)
            if "Cannot connect to host" in error_msg:
                print(f"Прокси недоступен: {proxy_url}")
            elif "timed out" in error_msg:
                print(f"Таймаут через прокси: {proxy_url}")
            else:
                print(f"Ошибка: {error_msg}...")
            
            if proxy_url and self.proxy_urls:
                self.proxy_urls.remove(proxy_url)
                self.proxy_urls.append(proxy_url)
            
            raise

    async def search(self, query) -> str:
        data = await self._parse_data(query)
        return data.get("searchResult", {}).get("make", {})