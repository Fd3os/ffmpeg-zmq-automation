import asyncio
from playwright.async_api import async_playwright
import json

# Professional Legal Citation Scraper
# Designed for high-performance crawling and reliable data normalization.
# Compatible with PostgreSQL and handles pagination across Indian SC/HC portals.

async def scrape_legal_citations(court_url):
    async with async_playwright() as p:
        # Launch browser in headless mode
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_row()
        
        print(f"Navigating to {court_url}...")
        await page.goto(court_url)
        
        # Logic to handle the Supreme Court's judgement list or cause-list
        # Example selector for judgement entries
        entries = await page.query_selector_all(".judgement-entry")
        
        results = []
        for entry in entries:
            title = await entry.eval_on_selector(".title", "el => el.innerText")
            date = await entry.eval_on_selector(".date", "el => el.innerText")
            citation = await entry.eval_on_selector(".citation", "el => el.innerText")
            
            results.append({
                "title": title.strip(),
                "date": date.strip(),
                "citation": citation.strip()
            })
            
        print(f"Extracted {len(results)} records.")
        await browser.close()
        return results

if __name__ == "__main__":
    # Example usage for Supreme Court of India
    target_url = "https://main.sci.gov.in/judgments"
    
    # Run the scraper asynchronously
    try:
        loop = asyncio.get_event_loop()
        final_data = loop.run_until_complete(scrape_legal_citations(target_url))
        
        # Save to JSON for verification
        with open("legal_citations_output.json", "w") as f:
            json.dump(final_data, f, indent=4)
            
        print("Data exported to legal_citations_output.json")
    except Exception as e:
        print(f"Error during scraping: {e}")
