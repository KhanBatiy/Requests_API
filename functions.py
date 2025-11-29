import requests
from dotenv import load_dotenv
import os


load_dotenv()
ya_key = os.getenv("TOKEN")


def get_all_breeds():
    url_breeds = "https://dog.ceo/api/breeds/list/all"
    response = requests.get(url_breeds)
    breeds = response.json()['message']
    return breeds


def get_image_link(breed):
    url_image = f"https://dog.ceo/api/breed/{breed}/images/random"
    response = requests.get(url_image)
    image_link = response.json()['message']
    return image_link


def create_folder(folder_name):
    if folder_exists(folder_name):
        print(f"Запись в существующую папку '{folder_name}'!")
        return {"message": "Folder already exists"}
    url = "https://cloud-api.yandex.net/v1/disk/resources"
    params = {'path': f'{folder_name}'}
    headers = {'Authorization': f'OAuth {ya_key}'}
    response = requests.put(url, headers=headers, params=params)
    if response.status_code == 201:
        return response


def folder_exists(folder_name):
    url = "https://cloud-api.yandex.net/v1/disk/resources"
    params = {'path': f'{folder_name}'}
    headers = {'Authorization': f'OAuth {ya_key}'}
    response = requests.get(url, headers=headers, params=params)
    return response.status_code == 200


def save_images(link, folder_name, file_name):
    url = "https://cloud-api.yandex.net/v1/disk/resources/upload"
    params = {
        'url': f'{link}',
        'path': f'{folder_name}/{file_name}'
        }
    headers = {'Authorization': f'OAuth {ya_key}'}
    response = requests.post(url, headers=headers, params=params)
    if response.status_code == 202:
        return response


def get_info_from_disk(folder_name, limit):
    url = "https://cloud-api.yandex.net/v1/disk/resources"
    params = {'path': f'{folder_name}',
              'limit': f'{limit}'}
    headers = {'Authorization': f'OAuth {ya_key}'}
    response = requests.get(url, headers=headers, params=params)
    return response.json()
