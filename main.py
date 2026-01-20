from driverMaker import makeDriver
from UI import makeWindow


def main():
    driver = None
    try:
        driver = makeDriver()
        driver.get("https://abcas3.auditedmedia.com/MICenter/Account/MainMemberLogin")
        makeWindow(driver)
    finally: 
        if driver is not None:
            driver.quit()
            
if __name__ == "__main__":
    main()