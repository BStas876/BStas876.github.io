import pandas 
df = pandas.read_csv("pokemon_data.csv")
print(df.columns)

print(df["Name"][22:34])