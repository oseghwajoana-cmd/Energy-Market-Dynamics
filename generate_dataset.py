import pandas as pd
# column for year 1-3 and their quaterly
quarters = [
    "Q1_Year1","Q2_Year1","Q3_Year1","Q4_Year1",
    "Q1_Year2","Q2_Year2","Q3_Year2","Q4_Year2",
    "Q1_Year3","Q2_Year3","Q3_Year3","Q4_Year3"
]

regions = [
    "North America","Europe","Asia-Pacific",
    "Middle East","Africa","Latin America"
]

energy_types = ["Oil","Natural Gas","LNG","Coal","Solar","Wind","Hydro"]

import random

rows = []

for q in quarters:
    for r in regions:
        for e in energy_types:

            base_price = {
                "Oil": 70, "Natural Gas": 3.2, "LNG": 9,
                "Coal": 54, "Solar": 42, "Wind": 37, "Hydro": 30
            }[e]

            price = round(base_price + random.uniform(-5, 10), 2)

            production = random.randint(200, 1200)
            consumption = production + random.randint(-60, 60)
            imports = random.randint(5, 300)
            exports = random.randint(5, 250)
            storage = random.randint(45, 85)
            renewable_share = round(random.uniform(0.10, 0.30), 2)

            supply_gap = production - consumption
            volatility = round(random.uniform(0.10, 0.35), 2)
            market_balance = round((exports - imports) / 100, 2)

            shocks = {
                "geopolitical_event": random.choice([0,0,0,1]),
                "extreme_weather": random.choice([0,0,0,1]),
                "regulatory_change": random.choice([0,0,0,1]),
                "supply_chain_disruption": random.choice([0,0,0,1])
            }

            row = {
                "quarter": q,
                "region": r,
                "energy_type": e,
                "price_usd_per_unit": price,
                "production_volume": production,
                "consumption_volume": consumption,
                "import_volume": imports,
                "export_volume": exports,
                "storage_level": storage,
                "renewable_share": renewable_share,
                "supply_demand_gap": supply_gap,
                "price_volatility_index": volatility,
                "market_balance_index": market_balance,
            }

            row.update(shocks)
            rows.append(row)

df = pd.DataFrame(rows)
df.to_csv("energy_market_dataset.csv", index=False)
df.to_json("energy_market_dataset.json", orient="records", indent=2)



print("CSV file generated successfully: energy_market_dataset.csv")


