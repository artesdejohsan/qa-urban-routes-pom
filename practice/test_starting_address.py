from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-d0f7a505-3ade-44c5-9e70-de092a889c70.containerhub.tripleten-services.com?lng=es"


def test_starting_address():
    expected_address = "East 2nd Street, 601"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        page = UrbanRoutesPage(driver)
        page.enter_from_location(expected_address)

        actual_address = page.get_from_location()
        assert actual_address == expected_address
    finally:
        driver.quit()
