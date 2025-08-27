from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def get_weather(headless=True):
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        driver.get("https://www.climatempo.com.br/previsao-do-tempo/cidade/558/saopaulo-sp")

        # Espera a lista carregar
        lista = WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, "//ul[@class='variables-list']"))
        )

        items = lista.find_elements(By.TAG_NAME, "li")

        # Item 1 = Temperatura
        temp_lines = items[0].text.split("\n")
        temp = temp_lines[1] if len(temp_lines) > 1 else items[0].text

        # Item 4 = Umidade
        humidity_lines = items[3].text.split("\n")
        humidity = humidity_lines[1] if len(humidity_lines) > 1 else items[3].text

        return temp, humidity

    except Exception as e:
        print("Erro ao capturar dados:", e)
        return None, None

    finally:
        driver.quit()


if __name__ == "__main__":
    temperatura, umidade = get_weather(headless=False)
    print("Temperatura atual:", temperatura)
    print("Umidade atual:", umidade)
