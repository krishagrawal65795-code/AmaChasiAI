import sqlite3
import os

os.makedirs("data", exist_ok=True)

ODISHA_BLOCKS = [
    ("Kendrapara", "Rajnagar", 20.56, 86.72, "Coastal Saline-Alluvial", 7.9, "Zinc, Organic Carbon", "Very High", "Kendrapara RMC", 2320, 8550),
    ("Puri", "Pipili", 20.11, 85.83, "Deltaic Alluvial (Waterlogged)", 6.4, "Boron, Nitrogen", "High", "Nimapara RMC", 2300, 8400),
    ("Sambalpur", "Attabira", 21.37, 83.78, "Red & Yellow Loamy", 5.8, "Calcium (Acidic), Sulphur", "Low", "Attabira RMC", 2340, 8600),
    ("Koraput", "Semiliguda", 18.71, 82.85, "Red Lateritic (Acidic)", 5.3, "Lime/Calcium, Phosphorus", "Moderate", "Jeypore RMC", 2300, 8720),
]

def main():
    conn = sqlite3.connect("data/odisha_agri.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS blocks (
            district TEXT PRIMARY KEY, block TEXT, lat REAL, lon REAL,
            soil_type TEXT, ph REAL, deficiencies TEXT, cyclone_risk TEXT,
            nearest_mandi TEXT, paddy_rate INTEGER, moong_rate INTEGER
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS fpo_lots (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            farmer_name TEXT, district TEXT, crop TEXT,
            quantity_qtl REAL, expected_price INTEGER, status TEXT
        )
    """)
    c.executemany("INSERT OR REPLACE INTO blocks VALUES (?,?,?,?,?,?,?,?,?,?,?)", ODISHA_BLOCKS)

    if c.execute("SELECT COUNT(*) FROM fpo_lots").fetchone()[0] == 0:
        c.executemany(
            "INSERT INTO fpo_lots (farmer_name, district, crop, quantity_qtl, expected_price, status) VALUES (?,?,?,?,?,?)",
            [
                ("Ramesh Nayak", "Kendrapara", "Paddy (Swarna Sub-1)", 14.5, 2320, "Aggregated for FPO Truck"),
                ("Smita Swain", "Koraput", "Organic Moong", 6.0, 8720, "Ready for Buyer Bid"),
            ],
        )
    conn.commit()
    conn.close()
    print("SUCCESS: Created data/odisha_agri.db with Odisha blocks and FPO ledger.")

if __name__ == "__main__":
    main()