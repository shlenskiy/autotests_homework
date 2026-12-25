# Перейти на https://sbis.ru/
# Перейти в раздел "Контакты"
# Найти баннер Тензор, кликнуть по нему
# Перейти на https://tensor.ru/
# Проверить, что есть блок новости "Сила в людях"
# Перейдите в этом блоке в "Подробнее" и убедитесь, что открывается https://tensor.ru/about
# Для сдачи задания пришлите код и запись с экрана прохождения теста


from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait


browser = webdriver.Chrome()
browser.get('https://saby.ru/')
wait = WebDriverWait(browser, 10)
try:
    contacts_btn = browser.find_element(By.LINK_TEXT, 'Контакты')
    contacts_btn.click()
    browser.find_element(By.CSS_SELECTOR, 'a.sbisru-Contacts__logo-tensor').click()
    time.sleep(2)
    browser.switch_to.window(browser.window_handles[1])
    time.sleep(0.5)
    banner = browser.find_element(By.CSS_SELECTOR, '[class="tensor_ru-Index__block4-bg"]')

    link = banner.find_element(By.LINK_TEXT, 'Подробнее')  # Находим ссылку в баннере
    assert banner.is_displayed(), 'Не нашли баннер'
    assert link.is_displayed(), 'Не нашли ссылку в баннере Сила в людях'  # Проверяем, что элемент виден

    link.click()
    time.sleep(2)
    assert browser.current_url == 'https://tensor.ru/about', 'Не получилось сравнить URL страницы'
finally:
    browser.quit()
