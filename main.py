from tqdm import tqdm
import json

from functions import (create_folder,
                       save_images,
                       get_all_breeds,
                       get_image_link,
                       get_info_from_disk)


name = input("Введите название папки, которую хотите создать на Я.Диске \n"
             "для хранения фото: ")
breeds = get_all_breeds()
create_folder(name)
data = get_info_from_disk(name, limit=111)

try:
    for breed in tqdm(breeds, desc="Breed"):
        if breeds[breed]:
            for sub in tqdm(breeds[breed],
                            desc=f"Sub-breeds of {breed}",
                            leave=False
                            ):
                sub_breed = f'{breed}/{sub}'
                link = get_image_link(sub_breed)
                save_images(link, name, sub)
        else:
            link = get_image_link(breed)
            save_images(link, name, breed)
        print()
except KeyboardInterrupt:
    print("Аварийное завершение!")
except Exception as e:
    print(f"Критическая ошибка: {e}")


with open("result.json", "w", encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
