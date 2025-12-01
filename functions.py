import requests
from dotenv import load_dotenv
import os


load_dotenv()
ya_key = os.getenv("TOKEN")


def get_all_breeds():
    try:
        url_breeds = "https://dog.ceo/api/breeds/list/all"
        response = requests.get(url_breeds, timeout=10)
        response.raise_for_status()

        data = response.json()
        if data.get('status') != 'success':
            raise Exception(
                f"API вернуло ошибку: {data.get('message',
                                                'Неизвестная ошибка')}"
            )
        return data['message']

    except requests.exceptions.RequestException as e:
        print(f"Ошибка при получении списка пород: {e}")
        return None


def get_image_link(breed):
    url_image = f"https://dog.ceo/api/breed/{breed}/images/random"

    response = requests.get(url_image, timeout=10)
    response.raise_for_status()

    data = response.json()
    if data.get('status') != 'success':
        print(f"API вернуло ошибку для породы {breed}: {data.get('message')}")
        return None

    return data['message']


def create_folder(folder_name):
    if folder_exists(folder_name):
        print(f"\nПапка '{folder_name}' уже существует на Яндекс.Диске.")
        choice = input("Хотите продолжить загрузку в существующую папку?\n"
                       "(y/n): ").strip().lower()

        if choice not in ['y', 'yes', 'д', 'да']:
            print("Операция отменена пользователем.")
            return False
        else:
            print(f"Продолжаем загрузку в существующую папку '{folder_name}'...")
            return True

    url = "https://cloud-api.yandex.net/v1/disk/resources"
    params = {'path': f'{folder_name}'}
    headers = {'Authorization': f'OAuth {ya_key}'}

    try:
        response = requests.put(url,
                                headers=headers,
                                params=params,
                                timeout=10)

        if response.status_code == 201:
            print(f"Папка '{folder_name}' успешно создана.")
            return True
        elif response.status_code == 409:
            print(f"Папка '{folder_name}' уже существует.")
            return True
        else:
            print("Ошибка при создании папки:\n "
                  f"{response.status_code} - {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Ошибка соединения при создании папки: {e}")
        return False


def folder_exists(folder_name):
    url = "https://cloud-api.yandex.net/v1/disk/resources"
    params = {'path': f'{folder_name}'}
    headers = {'Authorization': f'OAuth {ya_key}'}
    try:
        response = requests.get(url,
                                headers=headers,
                                params=params,
                                timeout=10)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False


def save_images(link, folder_name, file_name):
    url = "https://cloud-api.yandex.net/v1/disk/resources/upload"
    params = {
        'url': f'{link}',
        'path': f'{folder_name}/{file_name}'
        }
    headers = {'Authorization': f'OAuth {ya_key}'}

    try:
        response = requests.post(url,
                                 headers=headers,
                                 params=params,
                                 timeout=60)
        if response.status_code == 202:
            return True
        elif response.status_code == 403:
            print(f"Ошибка доступа (403) для файла {file_name}.")
            return False
        elif response.status_code == 409:
            print(f"Файл {file_name} уже существует в папке.")
            return True
        elif response.status_code == 429:
            print(f"Превышен лимит запросов для файла {file_name}")
            return False
        else:
            print(f"Ошибка при сохранении {file_name}:\n "
                  f"{response.status_code} - {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Не удалось сохранить файл {file_name}: {e}")
        return False


def get_info_from_disk(folder_name, limit):
    url = "https://cloud-api.yandex.net/v1/disk/resources"
    params = {'path': f'{folder_name}',
              'limit': f'{limit}'}
    headers = {'Authorization': f'OAuth {ya_key}'}

    try:
        response = requests.get(url,
                                headers=headers,
                                params=params,
                                timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при получении информации о папке: {e}")
        return None
