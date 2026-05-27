import pandas as pd
import folium

# Load dataset
df = pd.read_csv("data/sales_data.csv")

print("🔹 Dataset Preview:\n")
print(df)

# -----------------------------
# 1. Calculate Opportunity Score
# -----------------------------
# High demand + low stores = good expansion area
df['OpportunityScore'] = df['Demand'] / (df['Stores'] + 1)

# Sort by opportunity
top_locations = df.sort_values(by='OpportunityScore', ascending=False)

print("\n🔹 Top Expansion Locations:")
print(top_locations[['City', 'OpportunityScore']])

# -----------------------------
# 2. Create Map Visualization
# -----------------------------
map_center = [20.5937, 78.9629]  # India center
m = folium.Map(location=map_center, zoom_start=5)

# Add markers
for _, row in df.iterrows():
    color = "green" if row['OpportunityScore'] > 60000 else "blue"

    folium.CircleMarker(
        location=[row['Latitude'], row['Longitude']],
        radius=8,
        popup=f"{row['City']} - Score: {round(row['OpportunityScore'],2)}",
        color=color,
        fill=True,
        fill_color=color
    ).add_to(m)

# Save map
m.save("outputs/map.html")

# -----------------------------
# 3. Generate Insights
# -----------------------------
insights = []

top_city = top_locations.iloc[0]['City']
insights.append(f"{top_city} has the highest expansion potential.")

insights.append("Cities with high demand but fewer stores are ideal for expansion.")
insights.append("Green markers indicate high opportunity regions.")

# Save insights
with open("outputs/insights.txt", "w") as f:
    for i in insights:
        f.write(i + "\n")

print("\n✅ Map & Insights Generated!")