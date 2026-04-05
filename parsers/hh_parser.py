from .base_parser import BaseParser

class HHParser(BaseParser):
    """Парсер вакансий HeadHunter для списка профессий."""

    BASE_URL = "https://api.hh.ru/vacancies"

    def __init__(self, per_page, area, period, pages, field, skills_search):
        self.per_page = per_page
        self.area = area
        self.period = period
        self.pages = pages
        self.field = field
        self.skills_search = skills_search

    def get_vacancies(self, search_queries):
        """
        Основной метод для получения вакансий по списку ключевых слов.
        """
        all_vacancies = []

        for query in search_queries:
            print(f"\n🔍 Обрабатываю запрос: '{query}'")
            for page in range(self.pages):
                print(f"  Страница {page + 1} из {self.pages}")
                params = {
                    'page': page,
                    'per_page': self.per_page,
                    'text': f'{query}',
                    'area': self.area,
                    'period': self.period,
                    'field': self.field
                }

                response = self.retry_request(self.BASE_URL, params=params)
                if not response:
                    continue

                data_json = response.json()
                if not data_json.get('items'):
                    print("    Вакансии не найдены на странице.")
                    continue

                for item in data_json['items']:
                    if self.skills_search:
                        vacancy_id = item['id']
                        vacancy_url = f"{self.BASE_URL}/{vacancy_id}"
                        vacancy_resp = self.retry_request(vacancy_url)
                        if vacancy_resp:
                            skills = [s['name'] for s in vacancy_resp.json().get('key_skills', [])]
                            item['key_skills'] = ", ".join(skills)
                        else:
                            item['key_skills'] = None
                    item['search_query'] = query
                    all_vacancies.append(item)

        return all_vacancies