"""
ESG Analysis - No Installation Required
Uses only built-in Python libraries
"""

import csv
import os
import math
import random
from datetime import datetime

# Create output directory
output_dir = "esg_simple_output"
os.makedirs(output_dir, exist_ok=True)

print("🚀 ESG Analysis - No Installation Required")

# Create sample data
companies = [
    "TechCorp Global", "GreenEnergy Solutions", "EcoManufacturing Inc",
    "Sustainable Finance Co", "CleanWater Ltd"
]

sectors = ["Technology", "Energy", "Manufacturing", "Finance", "Utilities"]

# Generate random but consistent data
random.seed(42)  # For reproducible results

data = []
for i, (company, sector) in enumerate(zip(companies, sectors)):
    base_score = 40 + (i * 10) + random.uniform(0, 15)
    env_score = base_score * random.uniform(0.8, 1.2)
    social_score = base_score * random.uniform(0.9, 1.1)
    gov_score = base_score * random.uniform(0.85, 1.15)

    data.append({
        "Company": company,
        "Sector": sector,
        "ESG_Score": round(base_score, 1),
        "Environmental": round(env_score, 1),
        "Social": round(social_score, 1),
        "Governance": round(gov_score, 1),
        "Market_Cap_Billions": round(random.uniform(10, 150), 1)
    })

# Save data to CSV
with open(f"{output_dir}/esg_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

print("✅ Data created and saved!")

# Generate simple text report
report_content = f"""
ESG ANALYSIS REPORT
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'=' * 50}

COMPANIES ANALYZED: {len(data)}

OVERALL PERFORMANCE:
"""

# Calculate statistics
total_esg = sum(item["ESG_Score"] for item in data)
avg_esg = total_esg / len(data)
max_esg = max(item["ESG_Score"] for item in data)
min_esg = min(item["ESG_Score"] for item in data)

report_content += f"""
• Average ESG Score: {avg_esg:.1f}
• Highest Score: {max_esg:.1f}
• Lowest Score: {min_esg:.1f}

COMPANY RANKINGS:
"""

# Sort by ESG score
sorted_data = sorted(data, key=lambda x: x["ESG_Score"], reverse=True)
for i, company in enumerate(sorted_data, 1):
    report_content += f"{i}. {company['Company']} - {company['ESG_Score']} ({company['Sector']})\n"

report_content += f"""
SECTOR ANALYSIS:
"""

# Sector analysis
sector_totals = {}
sector_counts = {}
for item in data:
    sector = item["Sector"]
    if sector not in sector_totals:
        sector_totals[sector] = 0
        sector_counts[sector] = 0
    sector_totals[sector] += item["ESG_Score"]
    sector_counts[sector] += 1

for sector in sector_totals:
    avg_score = sector_totals[sector] / sector_counts[sector]
    report_content += f"• {sector}: {avg_score:.1f} (based on {sector_counts[sector]} companies)\n"

report_content += f"""
PILLAR PERFORMANCE:
• Environmental: {sum(item['Environmental'] for item in data) / len(data):.1f}
• Social: {sum(item['Social'] for item in data) / len(data):.1f}
• Governance: {sum(item['Governance'] for item in data) / len(data):.1f}

RECOMMENDATIONS:
"""

# Generate recommendations
top_company = sorted_data[0]
bottom_company = sorted_data[-1]

report_content += f"""
🏆 TOP PERFORMER: {top_company['Company']}
   Continue current sustainability initiatives

📈 FOCUS AREA: {bottom_company['Company']}
   Develop comprehensive ESG improvement plan

📊 NEXT STEPS:
1. Expand analysis to include more companies
2. Implement continuous monitoring
3. Set sector-specific targets
"""

# Save report
with open(f"{output_dir}/esg_report.txt", "w", encoding="utf-8") as f:
    f.write(report_content)

# Create HTML visualization
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>ESG Analysis Dashboard</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        .header {{ background: #2E8B57; color: white; padding: 20px; text-align: center; }}
        .company-card {{ border: 1px solid #ddd; padding: 15px; margin: 10px 0; }}
        .score-bar {{ background: #f0f0f0; height: 20px; margin: 5px 0; }}
        .score-fill {{ background: #2E8B57; height: 100%; }}
        .good {{ color: #2E8B57; }}
        .average {{ color: #FFA500; }}
        .poor {{ color: #FF4500; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌿 ESG Analysis Dashboard</h1>
            <p>Generated on {datetime.now().strftime('%Y-%m-%d')}</p>
        </div>

        <h2>Company Performance</h2>
        {"".join(f'''
        <div class="company-card">
            <h3>{company["Company"]} <small>({company["Sector"]})</small></h3>
            <p>Overall ESG Score: <strong>{company["ESG_Score"]}</strong></p>
            <div class="score-bar">
                <div class="score-fill" style="width: {company['ESG_Score']}%"></div>
            </div>
            <p>Environmental: {company["Environmental"]} | Social: {company["Social"]} | Governance: {company["Governance"]}</p>
        </div>
        ''' for company in sorted_data)}

        <h2>Summary Statistics</h2>
        <ul>
            <li>Average ESG Score: {avg_esg:.1f}</li>
            <li>Highest Score: {max_esg:.1f} ({sorted_data[0]['Company']})</li>
            <li>Lowest Score: {min_esg:.1f} ({sorted_data[-1]['Company']})</li>
            <li>Companies Analyzed: {len(data)}</li>
            <li>Sectors Covered: {len(sector_totals)}</li>
        </ul>
    </div>
</body>
</html>
"""

with open(f"{output_dir}/esg_dashboard.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("\n🎉 ANALYSIS COMPLETED SUCCESSFULLY!")
print("📁 Files Generated:")
print(f"   📄 {output_dir}/esg_data.csv - Raw data")
print(f"   📊 {output_dir}/esg_report.txt - Analysis report")
print(f"   🌐 {output_dir}/esg_dashboard.html - Interactive dashboard")
print(f"\n📍 Open '{output_dir}/esg_dashboard.html' in your browser!")