from selenium import webdriver
# Importa UrbanRoutesPage aquí

SERVER_URL = "https://cnt-d0f7a505-3ade-44c5-9e70-de092a889c70.containerhub.tripleten-services.com?lng=es"

def test_destination_address():
    expected_address = "1300 1st St"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        # Crea el objeto de página y guárdalo en page

        # Ingresa expected_address en Hasta

        # Guarda el valor actual en actual_address

        assert actual_address == expected_address
    finally:
        driver.quit()
