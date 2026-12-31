from app.visualization import determine_visualization


data = [
    {
        "region_name": "West",
        "total_sales": 710219.77
    },
    {
        "region_name": "East",
        "total_sales": 669518.85
    },
    {
        "region_name": "Central",
        "total_sales": 492646.90
    },
    {
        "region_name": "South",
        "total_sales": 389151.45
    }
]


result = determine_visualization(
    "Show total sales for each region.",
    data
)

print(result)