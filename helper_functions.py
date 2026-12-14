import json
from pathlib import Path
import os
import pandas as pd



def shred_customer_json(json_path: Path) -> Dataframe | None:
    """Extract Customer and Sale details from json"""
    if not os.path.isfile(json_path) or json_path.suffix.lower() != ".json":
        raise ValueError("File path must point to a valid JSON file.")
    
    try:
        customer_data = []
        with json_path.open(encoding="utf-8") as file:
            json_items = json.load(file)
        
        
            if isinstance(json_items, dict):
            	json_items = [json_items]
        
            for item in json_items:
                data = {"file_path": str(json_path)}
            
                for key, value in item.items():
            
            	    if isinstance(value, dict):
                	    for sub_key, sub_value in value.items():
                	    	data[sub_key] = str(sub_value)
            
            	    if not isinstance(value, dict):
            	    	data[key] = str(value)
                customer_data.append(data)
        
        customer_df = pd.DataFrame(customer_data)
        for f in customer_data:
        	print(f)
    except Exception as e:
    	return None

    return customer_df



file_path = Path(r"C:\Users\Chisom\Documents\github\kevincookiecompany.com\test_data\test_customer_sales_data.json")
print(shred_customer_json(file_path))

