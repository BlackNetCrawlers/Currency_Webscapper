from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import sys

# Default league - change this to the current league
DEFAULT_LEAGUE = 'Standard'

# LINKS TO INITIATE EVALUATION
# Note: These links are for the Harvest league and may be outdated
# You can update the league in the URLs or generate new trade search links
buyAlteration = 'https://www.pathofexile.com/trade/exchange/Harvest/Ny7gfR'
sellAlteration = 'https://www.pathofexile.com/trade/exchange/Harvest/AjnbtX'

buyFusing = 'https://www.pathofexile.com/trade/exchange/Harvest/AjoXSX'
sellFusing = 'https://www.pathofexile.com/trade/exchange/Harvest/AoJrFl'

buyScouring = 'https://www.pathofexile.com/trade/exchange/Harvest/rbdMHQ'
sellScouring = 'https://www.pathofexile.com/trade/exchange/Harvest/EBEzt5'

buyVaal = 'https://www.pathofexile.com/trade/exchange/Harvest/18GVuV'
sellVaal = 'https://www.pathofexile.com/trade/exchange/Harvest/EB9LC5'

buyRegret = 'https://www.pathofexile.com/trade/exchange/Harvest/zbJai4'
sellRegret = 'https://www.pathofexile.com/trade/exchange/Harvest/9z6ztK'

buyChiesel = 'https://www.pathofexile.com/trade/exchange/Harvest/zbVRF4'
sellChiesel = 'https://www.pathofexile.com/trade/exchange/Harvest/4my8I9'

buyAlchemy = 'https://www.pathofexile.com/trade/exchange/Harvest/yYYOiR'
sellAlchemy = 'https://www.pathofexile.com/trade/exchange/Harvest/rPe7CQ'

buyJeweller = 'https://www.pathofexile.com/trade/exchange/Harvest/2n56EO0ck'
sellJeweller = 'https://www.pathofexile.com/trade/exchange/Harvest/akeX753he'


def find_price_buy(driver, link):
    """Find buy price from the trade link"""
    try:
        # Importing the desired link
        driver.get(link)
        time.sleep(3)  # Wait for page to load

        # Selecting the div containing all the price listing information
        prices = driver.find_elements(By.CSS_SELECTOR, '.results .row .details .price .per-have')

        if not prices:
            print(f"Warning: No prices found for link: {link}")
            return None

        precos = [preco.text for preco in prices if preco.text]

        if len(precos) < 7:
            print(f"Warning: Not enough price listings found (found {len(precos)}, need at least 7)")
            return None

        s = precos[len(precos) - 7]
        s = s.replace(' ×  is worth', '')
        s = s.replace('×', '')
        parts = s.split(' ', 1)

        if len(parts) < 2:
            print(f"Warning: Unable to parse price from: {s}")
            return None

        a, b = parts
        return float(b)
    except Exception as e:
        print(f"Error in find_price_buy: {str(e)}")
        return None


def find_price_sell(driver, link):
    """Find sell price from the trade link"""
    try:
        # Importing the desired link
        driver.get(link)
        time.sleep(3)  # Wait for page to load

        # Selecting the div containing all the price listing information
        prices = driver.find_elements(By.CSS_SELECTOR, '.results .row .details .price .per-want')

        if not prices:
            print(f"Warning: No prices found for link: {link}")
            return None

        precos = [preco.text for preco in prices if preco.text]

        if len(precos) < 7:
            print(f"Warning: Not enough price listings found (found {len(precos)}, need at least 7)")
            return None

        s = precos[len(precos) - 7]
        s = s.replace(' ×  is worth', '')
        s = s.replace('×', '')
        parts = s.split(' ', 1)

        if len(parts) < 2:
            print(f"Warning: Unable to parse price from: {s}")
            return None

        a, b = parts
        return float(b)
    except Exception as e:
        print(f"Error in find_price_sell: {str(e)}")
        return None


def evaluate_trade(driver, name, buy, sell):
    """Evaluate trade profitability for a given currency"""
    print(f"\n{'='*60}")
    print(f"Evaluating: {name}")
    print(f"{'='*60}")

    buy_price = find_price_buy(driver, buy)
    if buy_price is None:
        print(f"❌ Failed to fetch buy price for {name}\n")
        return

    sell_price = find_price_sell(driver, sell)
    if sell_price is None:
        print(f"❌ Failed to fetch sell price for {name}\n")
        return

    try:
        profit_percentage = (((sell_price - buy_price)/sell_price) * 100)
        profit = "{:.2f}".format(profit_percentage)
        sell_for = "{:.2f}".format(1/sell_price)

        print(f"📊 Buy for: {buy_price}")
        print(f"📈 Sell for: {sell_price} ({sell_for}c)")
        print(f"💰 Profit: {profit}% per orb")
        print()
    except Exception as e:
        print(f"❌ Error calculating profit for {name}: {str(e)}\n")


def setup_webdriver():
    """Setup Chrome WebDriver with headless mode"""
    try:
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

        # Use Service object for ChromeDriver (Selenium 4 requirement)
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.implicitly_wait(10)

        print("✅ WebDriver initialized successfully\n")
        return driver
    except Exception as e:
        print(f"❌ Error setting up WebDriver: {str(e)}")
        print("Please ensure Chrome/Chromium is installed on your system.")
        sys.exit(1)


def main():
    """Main function to evaluate all currency trades"""
    print("\n" + "="*60)
    print("  Path of Exile Currency Profit Calculator")
    print("="*60)
    print("\nNote: These trade links use the 'Harvest' league.")
    print("Update the URLs in the script if you want to use a different league.\n")

    driver = None
    try:
        driver = setup_webdriver()

        # Evaluate each currency trade
        evaluate_trade(driver, 'Alteration', buyAlteration, sellAlteration)
        evaluate_trade(driver, 'Fusing', buyFusing, sellFusing)
        evaluate_trade(driver, 'Scouring', buyScouring, sellScouring)
        evaluate_trade(driver, 'Vaal', buyVaal, sellVaal)
        evaluate_trade(driver, 'Regret', buyRegret, sellRegret)
        evaluate_trade(driver, 'Chisel', buyChiesel, sellChiesel)  # Fixed typo: Chiesel -> Chisel
        evaluate_trade(driver, 'Alchemy', buyAlchemy, sellAlchemy)
        evaluate_trade(driver, 'Jeweller', buyJeweller, sellJeweller)

        print("="*60)
        print("✅ Evaluation complete!")
        print("="*60)

    except KeyboardInterrupt:
        print("\n\n⚠️  Script interrupted by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error in main: {str(e)}")
    finally:
        if driver:
            try:
                driver.quit()
                print("\n🔒 WebDriver closed successfully.")
            except Exception as e:
                print(f"\n⚠️  Error closing WebDriver: {str(e)}")


if __name__ == '__main__':
    main()
