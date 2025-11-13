# Path of Exile Currency Profit Calculator

A Python web scraper that automatically fetches and analyzes Path of Exile currency trade prices to calculate profit margins for currency flipping.

## Features

- Automated price scraping from pathofexile.com trade site
- Profit percentage calculations for multiple currencies
- Headless browser operation
- Modern Selenium 4 implementation
- Comprehensive error handling

## Supported Currencies

- Orb of Alteration
- Orb of Fusing
- Orb of Scouring
- Vaal Orb
- Orb of Regret
- Cartographer's Chisel
- Orb of Alchemy
- Jeweller's Orb

## Prerequisites

- Python 3.7 or higher
- Chrome/Chromium browser installed on your system
- pip (Python package manager)

## Installation

1. Clone or download this repository

2. Install required Python packages:
```bash
pip install -r requirements.txt
```

This will install:
- selenium (>=4.0.0) - Web automation framework
- webdriver-manager (>=4.0.0) - Automatic ChromeDriver management

## Usage

Simply run the script:

```bash
python poe_pricer.py
```

The script will:
1. Initialize a headless Chrome browser
2. Visit each currency trade link
3. Scrape the current prices
4. Calculate and display profit margins

## Updating Trade Links

**Important:** The current trade links are configured for the **Harvest** league, which may be outdated.

To update for the current league:

1. Visit https://www.pathofexile.com/trade/exchange
2. Select your desired league
3. Set up your currency exchange search (e.g., buying Chaos Orbs with Orb of Alteration)
4. Copy the URL from your browser
5. Update the corresponding variable in `poe_pricer.py`

Example:
```python
buyAlteration = 'https://www.pathofexile.com/trade/exchange/YOUR_LEAGUE/YOUR_SEARCH_ID'
```

## Output Format

The script displays results for each currency:

```
============================================================
Evaluating: Alteration
============================================================
📊 Buy for: 0.5
📈 Sell for: 0.6 (1.67c)
💰 Profit: 16.67% per orb
```

## Troubleshooting

### Chrome/Chromium not found
If you get errors about Chrome not being installed:
- **Ubuntu/Debian:** `sudo apt-get install chromium-browser`
- **Fedora:** `sudo dnf install chromium`
- **macOS:** `brew install --cask google-chrome`
- **Windows:** Download and install Chrome from google.com/chrome

### Outdated trade links
If you see errors about missing prices:
- The trade links may be using an outdated league
- Update the URLs as described in the "Updating Trade Links" section

### Rate limiting
If you encounter rate limiting issues:
- The script includes 3-second delays between requests
- You can increase the `time.sleep()` values in the functions if needed

## Technical Details

- Uses Selenium WebDriver for browser automation
- Implements CSS selectors to extract price data
- Runs in headless mode for better performance
- Automatically manages ChromeDriver installation
- Compatible with Selenium 4.x

## License

This project is provided as-is for educational and personal use.

## Disclaimer

This tool is for informational purposes only. Always verify prices manually before making trades. The developers are not responsible for any trading losses.

## Contributing

Feel free to submit issues or pull requests for improvements!

## Notes

- Prices are scraped from live trade listings
- Results may vary based on current market conditions
- The 7th listing from the end is used for price calculations (to avoid outliers)
- Profit calculations assume you can buy at the displayed buy price and sell at the displayed sell price
