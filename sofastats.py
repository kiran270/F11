from playwright.sync_api import sync_playwright
import json
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # Go to the player profile page
    page.goto("https://www.sofascore.com/player/erling-haaland/902029")

    # Wait for a reliable selector (like the player's name or image)
    page.wait_for_selector("h1")  # Sofascore often shows the player name as <h1>

    # Start listening for API responses
    def handle_response(response):
        if "/statistics/match-type/away" in response.url and response.status == 200:
            print(f"✅ Found API: {response.url}")
            try:
                data = response.json()
                print(json.dumps(data, indent=2))
            except:
                print("❌ Failed to decode JSON.")

    page.on("response", handle_response)

    # Scroll to trigger lazy-load or AJAX calls
    page.mouse.wheel(0, 1000)
    time.sleep(10)  # Give time for the network call to fire

    browser.close()
def handle_all_responses(response):
    print(f"[{response.status}] {response.url}")
page.on("response", handle_all_responses)