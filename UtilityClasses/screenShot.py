from datetime import datetime

class  ScreenShot:
    @staticmethod
    def captureSS(driver, test_name):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
        screenshot_path = f"ScreenShot/{test_name}_{current_time}.png"
        driver.save_screenshot(screenshot_path)


