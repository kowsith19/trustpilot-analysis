from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time
import pandas as pd

# ✅ Path to chromedriver (same folder as this script)
chrome_driver_path = "chromedriver.exe"
service = Service(chrome_driver_path)
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # Optional: run without opening a browser window

# ✅ Create Chrome WebDriver
driver = webdriver.Chrome(service=service, options=options)

# ✅ Trustpilot URLs of companies
companies = {
    "American Express": "https://www.trustpilot.com/review/americanexpress.com",
    "Chase": "https://www.trustpilot.com/review/chase.com",
    "Visa": "https://www.trustpilot.com/review/visa.com"
}

# ✅ Storage for reviews
data = []

# ✅ Loop through companies
for company, url in companies.items():
    print(f"Scraping {company}...")
    driver.get(url)
    time.sleep(3)

    # Scroll down to load more reviews (repeat as needed)
    for _ in range(3):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

    # Extract reviews
    reviews = driver.find_elements(By.CSS_SELECTOR, "p[data-service-review-text-typography='true']")


    for review in reviews:
        data.append({
            "Company": company,
            "Review": review.text
        })

# ✅ Close browser
driver.quit()

# ✅ Save to CSV
df = pd.DataFrame(data)
df.to_csv("trustpilot_reviews.csv", index=False)
print("✅ Reviews saved to trustpilot_reviews.csv")
