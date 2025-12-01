from tqdm import tqdm
import json
import time


from functions import (create_folder,
                       save_images,
                       get_all_breeds,
                       get_image_link,
                       get_info_from_disk)


def main():
    breeds = get_all_breeds()
    if breeds is None:
        print("Не удалось получить список пород. Программа завершена.")
        exit()

    name = input("Введите название папки, которую хотите создать на Я.Диске \n"
                 "для хранения фото: ").strip()

    if not create_folder(name):
        print("Не удалось создать/подтвердить папку. Программа завершена.")
        exit()

    data = None

    try:
        for breed in tqdm(breeds, desc="Breed"):
            if breeds[breed]:
                for sub in tqdm(breeds[breed],
                                desc=f"Sub-breeds of {breed}",
                                leave=False
                                ):
                    sub_breed = f'{breed}/{sub}'
                    link = get_image_link(sub_breed)
                    if link:
                        save_images(link, name, f"{breed}_{sub}.jpg")
                    time.sleep(0.1)
            else:
                link = get_image_link(breed)
                if link:
                    save_images(link, name, f"{breed}.jpg")
                time.sleep(0.1)
    except KeyboardInterrupt:
        print("Аварийное завершение!")
    except Exception as e:
        print(f"Критическая ошибка: {e}")

    data = get_info_from_disk(name, limit=111)
    if data:
        with open("result.json", "w", encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print("Информация о папке сохранена в result.json")
    else:
        print("Не удалось получить информацию о папке для сохранения в JSON")


if __name__ == "__main__":
    main()
