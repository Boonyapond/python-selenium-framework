import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture()
def driver():
    # Setup Chrome options to disable password manager
    chrome_options = Options()

    # More comprehensive password manager disabling
    chrome_options.add_argument("--disable-password-manager")
    chrome_options.add_argument("--disable-save-password-bubble")
    chrome_options.add_argument("--disable-password-manager-reauthentication")
    chrome_options.add_argument("--disable-password-generation")
    chrome_options.add_argument("--disable-web-security")
    chrome_options.add_argument("--disable-features=VizDisplayCompositor")
    chrome_options.add_argument("--disable-features=TranslateUI")
    chrome_options.add_argument("--disable-features=PasswordManager")
    chrome_options.add_argument("--disable-client-side-phishing-detection")
    chrome_options.add_argument("--disable-component-extensions-with-background-pages")

    # Comprehensive Chrome preferences
    prefs = {
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting.popup": 0,
        "profile.managed_default_content_setting_.notifications": 2,
        "credential_enable_service": False,
        "password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.media_stream_mic": 2,
        "profile.default_content_setting_values.media_stream_camera": 2,
        "profile.default__content_setting_.geolocation": 2,
        "profile.managed_default_content_setting_.geolocation": 2,
        "auto_fill.profiles_enabled": False,
        "auto_fill.credit_card_enabled": False,
        "translate.enabled": False,
        "safebrowsing.enabled": False,
    }
    chrome_options.add_experimental_option("prefs", prefs)

    # Additional arguments to prevent popups
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-notifications")    
    chrome_options.add_argument("--disable-popup-blocking")
    chrome_options.add_argument("--disable-translate")
    chrome_options.add_argument("--no-first-run")
    chrome_options.add_argument("--disable-default-apps")
    chrome_options.add_argument("--disable-background-mode")

    #Initialize Chrome browser with Options
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    yield driver
    driver.quit()

    # Initialize the Webdriver (e.g., Chrome)
    #driver = webdriver.Chrome()
    #driver.maximize_window()
    
    #yield driver
    # Teardown: Quit the Webdriver
    #driver.quit()

