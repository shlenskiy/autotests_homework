# Перейти на  https://sbis.ru/
# В Footer'e найти "Скачать СБИС"
# Перейти по ней
# Скачать СБИС Плагин для вашей ОС в папку с данным тестом
# Убедиться, что плагин скачался
# Вывести на печать размер скачанного файла в мегабайтах
# Для сдачи задания пришлите код и запись с экрана прохождения теста


from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import time
from selenium.webdriver.chrome.options import Options


download_dir = os.path.abspath("C:\\Users\\Дом\\PycharmProjects\\pythonProject3\\autotests_homework\\lection 11")
options = Options()
options.add_experimental_option("prefs", {
    "download.default_directory": download_dir,  # Устанавливаем директорию по умолчанию
    "safebrowsing.enabled": True  # Включаем Безопасную загрузку
})

browser = webdriver.Chrome(options=options)
browser.get('https://saby.ru/')

time.sleep(2)
try:
    download_page = browser.find_element(By.CSS_SELECTOR, '[href="/download"]')
    download_page.click()
    time.sleep(2)

    browser.find_element(By.CSS_SELECTOR, '[href="https://update.saby.ru/SabyDesktop/master/win32/saby-setup.exe"]').click()
    time.sleep(1.5)

    file_path = 'C:\\Users\\Дом\\PycharmProjects\\pythonProject3\\autotests_homework\\lection 11\\saby-setup.exe'
    timeout = 30
    start_time = time.time()
    while not os.path.isfile(file_path):
        if time.time() - start_time > timeout:
            raise TimeoutError(f'Не удалось загрузить файл за {timeout} секунд(-ы)')
        time.sleep(1)

    assert 'saby-setup.exe' in os.listdir()

    file_size = os.path.getsize(file_path)  # Получаем размер в байтах
    size_mb = round((file_size / 1024) / 1024, 2)  # Перевод в МБайт
    print(f'Размер установленного файла: {size_mb}')
    os.remove(file_path)  # Удаляем файл, чтобы не забивать место
    assert file_path not in download_dir, 'Файл не удален'  # Проверка, что файла нет в директории
finally:
    browser.quit()
