import pandas as pd
import datetime

def build_dataframe(frames, vacancy, area):
    """
    Создает нормализованный DataFrame из списка вакансий и сохраняет в CSV.
    """
    if not frames:
        print("❌ Не удалось собрать данные.")
        return None

    df = pd.DataFrame(frames)
    df_normalized = df.copy()

    # Нормализация вложенных полей
    for col in df.columns:
        normalized = pd.json_normalize(df[col])
        if len(normalized.columns) > 1:
            normalized.columns = [f"{col}_{c}" for c in normalized.columns]
            df_normalized = pd.concat([df_normalized.drop(columns=[col]), normalized], axis=1)

    # Пример обработки поля professional_roles
    if 'professional_roles' in df_normalized.columns:
        df_normalized['professional_roles_id'] = df_normalized['professional_roles'].apply(
            lambda x: x[0]['id'] if x else None)
        df_normalized['professional_roles_name'] = df_normalized['professional_roles'].apply(
            lambda x: x[0]['name'] if x else None)

    # Удаляем колонки с dict/list
    for _ in range(2):  # повтор до тех пор, пока есть вложенные структуры
        cols_to_drop = [c for c in df_normalized.columns
                        if df_normalized[c].apply(lambda x: isinstance(x, (dict, list))).any()]
        if not cols_to_drop:
            break
        df_normalized.drop(columns=cols_to_drop, inplace=True)

    # Сохраняем
    filename = f"saved_data/{vacancy}_{area}.csv"
    df_normalized.to_csv(filename, index=False)
    print(f"✅ Данные сохранены в '{filename}'")
    return df_normalized