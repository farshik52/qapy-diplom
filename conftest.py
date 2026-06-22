import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from utils.db_helper import clear_db as clear_database

@pytest.fixture(scope="function")
def driver():
    # Настраиваем Edge
    options = webdriver.EdgeOptions()
    options.add_argument("--window-size=1920,1080")
    # options.add_argument("--headless") # Раскомментируй, если не хочешь видеть, как мелькают окна
    
    # Скачиваем драйвер для Edge и запускаем
    driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()), options=options)
    
    yield driver
    
    driver.quit()

def clear_db():
    # Эта фикстура будет запускать очистку базы
    clear_database()

