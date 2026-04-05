import requests
import random
import time
from bs4 import BeautifulSoup

class BaseParser:

    @staticmethod
    def find_proxies():
        """
        Получает список бесплатных HTTP-прокси
        """
        url = "https://free-proxy-list.net/"
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table', {'class': 'table table-striped table-bordered'})

        proxies = []
        for row in table.find_all('tr')[1:]:
            columns = row.find_all('td')
            if len(columns) > 0:
                ip = columns[0].text.strip()
                port = columns[1].text.strip()
                proxies.append(f"http://{ip}:{port}")
        return proxies

    @staticmethod
    def retry_request(url, params=None, retries=2, delay=1):
        """
        Выполняет GET-запрос с повторными попытками и случайными прокси.
        """
        for attempt in range(retries):
            proxy = {'http': random.choice(BaseParser.find_proxies())}
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                            'AppleWebKit/537.36 (KHTML, like Gecko) '
                            'Chrome/114.0.0.0 Safari/537.36'
            }
            
            try:
                response = requests.get(url, params=params, proxies=proxy, headers=headers)
                response.raise_for_status()
                return response
            except requests.exceptions.RequestException as e:
                print(f"Ошибка при запросе с прокси {proxy}: {e}")
                if attempt < retries - 1:
                    print(f"Попытка {attempt + 1} из {retries}. Повтор через {delay} секунд...")
                    time.sleep(delay)
                else:
                    print("Максимальное количество попыток достигнуто.")
        return None