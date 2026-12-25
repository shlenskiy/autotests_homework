# Авторизоваться на сайте https://fix-online.sbis.ru/
# Перейти в реестр Контакты
# Отправить сообщение самому себе
# Убедиться, что сообщение появилось в реестре
# Удалить это сообщение и убедиться, что удалили
# Для сдачи задания пришлите код и запись с экрана прохождения теста
import time
import random

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains


browser = webdriver.Chrome()

browser.get('https://fix-online.saby.ru/')

time.sleep(2)
browser.maximize_window()
time.sleep(1)
try:
    login_input = browser.find_element(By.CSS_SELECTOR, '[inputmode="text"]')
    login_input.send_keys('филихаус')
    next_turn = browser.find_element(By.CSS_SELECTOR, '[data-qa="auth-AdaptiveLoginForm__checkSignInTypeButton"]')
    next_turn.click()
    password_input = browser.find_element(By.CSS_SELECTOR, '[type="password"]')
    password_input.send_keys('Пароль123')
    sign_in = browser.find_element(By.CSS_SELECTOR, '[data-qa="auth-AdaptiveLoginForm__signInButton"]')
    sign_in.click()
    time.sleep(3)
    contacts_btn = browser.find_element(By.CSS_SELECTOR, '[data-name="contacts"]')
    '''
    Понимаю, что некоторые переменные и не нужны, можно сразу вызвать клик, как на 40 строке,
    расписывал больше для себя, чтобы понимать, что в переменную попадает, если надо будет - перепишу
    '''
    contacts_btn.click()
    time.sleep(2)

    contacts_list = browser.find_element(By.CSS_SELECTOR, '[data-qa="Контакты"]')
    contacts_list.click()
    time.sleep(2)

    browser.find_element(By.CSS_SELECTOR, '[data-qa="sabyPage-addButton"]').click()
    time.sleep(2)

    input_send = browser.find_element(By.CSS_SELECTOR, '[inputmode="search"]')
    input_send.send_keys('Лояльнов')
    time.sleep(1)

    browser.find_element(By.CSS_SELECTOR, '[data-qa="person-Information__fio"]').click()
    time.sleep(1.5)

    message_text = f'Проверочное сообщение для теста {random.randint(1, 100)}'
    input_text = browser.find_element(By.CSS_SELECTOR, '[data-qa="textEditor_slate_Field"]')
    input_text.send_keys(message_text)
    time.sleep(2)

    browser.find_element(By.CSS_SELECTOR, '[title="Отправить"]').click()
    time.sleep(2)

    fio = browser.find_element(By.CSS_SELECTOR, '[data-qa="msg-dialogs-item__addressee"]')
    messages = browser.find_elements(By.CSS_SELECTOR, '[class*="msg-dialogs-item__message-text"]')
    assert fio.text == 'Лояльнов С.А.' and messages[0].text == message_text
    action = ActionChains(browser)
    action.move_to_element(fio)
    action.perform()
    delete_msg = browser.find_element(By.CSS_SELECTOR, '[data-qa="controls-itemActions__action deleteToArchive"]')
    delete_msg.click()
    time.sleep(2)
    assert message_text not in \
           [m.text for m in browser.find_elements(By.CSS_SELECTOR, '[class*="msg-dialogs-item__message-text"]')], \
        'Сообщение всё ещё отображается в реестре'

    notification = browser.find_element(By.CSS_SELECTOR, '[class*="controls-Notification__content"]')
    assert notification.text == 'Диалог перемещен в архив', 'Не нашли нотифай об удалении сообщения'
    time.sleep(2)
finally:
    browser.quit()