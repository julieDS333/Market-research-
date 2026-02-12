import json
from firecrawl import Firecrawl

# 1. Initialize Firecrawl
app = Firecrawl(api_key="fc-8c3a6722f12d43319a1e6d5afcd23c2b")

# 2. Define your targets
competitors = [
    "https://ramp.com/pricing",
    "https://docyt.com/pricing-plans/",
    "https://www.xero.com/us/pricing-plans/"
]

def run_extraction():
    for url in competitors:
        print(f"🕵️ Analyzing: {url}")
        
        # Using V2 Scrape with JSON extraction
        # This bypasses the fluff and gives us the 'Ground Truth'
        response = app.scrape(url, params={
            "formats": ["json"],
            "jsonOptions": {
                "prompt": "Extract the entry price, per-user costs, and transaction fees (ACH, Check, Wire).",
                "schema": {
                    "type": "object",
                    "properties": {
                        "company": {"type": "string"},
                        "base_fee": {"type": "string"},
                        "unit_cost": {"type": "string", "description": "e.g. $15/user"},
                        "hidden_fees": {"type": "array", "items": {"type": "string"}}
                    }
                }
            }
        })
        
        # Save results to a file for our 'Report Brain' to use later
        filename = f"data_{url.split('//')[1].split('.')[0]}.json"
        with open(filename, "w") as f:
            json.dump(response, f, indent=4)
        print(f"✅ Saved to {filename}")

if __name__ == "__main__":
    run_extraction()
