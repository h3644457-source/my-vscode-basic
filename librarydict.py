## dictionary
Amount_spend = {
    "sunday": 100,
    "monday": 200,
    "tuesday": 300,
    "wednesday": 400,
    "thursday": 500,
    "friday": 600,
    "saturday": 700
}
total_amount = sum(Amount_spend.values())
Average = sum(Amount_spend.values()) / 7

print(f"Total amount spend in a week is {total_amount} \n average is {Average}")