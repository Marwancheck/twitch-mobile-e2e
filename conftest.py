import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("mobileEmulation", {"deviceName": "iPhone X"})

    d = webdriver.Chrome(options=options)
    d.implicitly_wait(5)

    yield d

    d.quit()