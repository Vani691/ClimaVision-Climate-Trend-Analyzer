from src.data_generator import generate_climate_data

df = generate_climate_data()
df.to_csv("data/raw/climate_data.csv", index=False)

print("Dataset generated successfully ✅")