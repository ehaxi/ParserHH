from parsers.hh_parser import HHParser
from utils.helpers import build_dataframe

def main():
    per_page = 1
    period = 90
    pages_to_parse = 1
    field = 'name'
    skills_search = True
    
    vacancies_to_search = ["DevOps", "Системный администратор", "Сетевой инженер"]
    vacancy_names = ["devops", "sysadmin", "neteng"]
    areas = {1: "msk", 2: "spb"}

    for vacancy_id in range(len(vacancies_to_search)):
        search_queries = [vacancies_to_search[vacancy_id]]
        vacancy_name = vacancy_names[vacancy_id]

        for area in areas.keys():
            print(f"🔍 Поиск по {areas[area]}", end="")
            parser = HHParser(per_page=per_page, area=area, period=period,
                            pages=pages_to_parse, field=field, skills_search=skills_search)

            vacancies = parser.get_vacancies(search_queries)
            df = build_dataframe(vacancies, vacancy_name, areas[area])

if __name__ == '__main__':
    main()