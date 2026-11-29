import re
import pandas as pd

# Sample WhatsApp exported order messages
whatsapp_chat = """
[10:15 PM] Ali Raza: Name: Ali Raza | Phone: 0300-1234567 | City: Lahore | Item: Black Hoodie (L)
[10:18 PM] Sara Khan: Name: Sara Khan | Phone: 0321-9876543 | City: Karachi | Item: Leather Bag
[10:22 PM] Usman Tariq: Name: Usman Tariq | Phone: 0333-4567890 | City: Islamabad | Item: Running Shoes (42)
"""

# Regex pattern se Name, Phone, City aur Item extract karein
pattern = r"Name:\s*(.*?)\s*\|\s*Phone:\s*(.*?)\s*\|\s*City:\s*(.*?)\s*\|\s*Item:\s*(.*)"
matches = re.findall(pattern, whatsapp_chat)

# Clean DataFrame bana kar Courier-Ready Excel mein save karein
columns = ["Customer_Name", "Phone_Number", "City", "Order_Item"]
df = pd.DataFrame(matches, columns=columns)
df.to_excel("courier_dispatch_sheet.xlsx", index=False)

print(f"Successfully extracted {len(df)} orders into Excel!")
