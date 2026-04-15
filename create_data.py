import pandas as pd
data = {
    'produits': [
        'MacBook Pro', 'iPhone 15', 'iPad Air', 'AirPods', 'Apple Watch',
        'Samsung S24', 'Galaxy Tab', 'Galaxy Watch', 'Buds Pro', 'Monitor 4K',
        'Clavier RGB', 'Souris Gamer', 'Casque Audio', 'Tapis Souris', 'Disque Externe'
    ],
    'ventes': [45000, 35000, 12000, 5000, 8000, 32000, 9500, 6000, 3000, 15000, 2500, 1800, 4200, 500, 3500],
    'stock': [8, 25, 12, 40, 15, 20, 10, 18, 50, 7, 30, 45, 22, 100, 35],
    'categorie': [
        'Laptop', 'Mobile', 'Tablet', 'Audio', 'Wearable',
        'Mobile', 'Tablet', 'Wearable', 'Audio', 'Peripherique',
        'Accessoire', 'Accessoire', 'Audio', 'Accessoire', 'Stockage'
    ]
}
df=pd.DataFrame(data)
df.to_excel("data.xlsx",index=False)
print("Excel file 'data.xlsx' created successfully with sample sales data.")