import json
import requests

# 1. API Endpoint and Headers
url = "http://localhost:8000/biology/mit/boltz2/predict"  # Or your NIM IP/port
headers = {"Content-Type": "application/json"}

payload = {
    "polymers": [
        {
            "id": "A",
            "molecule_type": "protein",
            "sequence": "MALWMRLLPLLALLALWGPDPAAAFVNQHLCGSHLVEALYLVCGERGFFYTPKTRREAEDLQVGQVELGGGPGAGSLQPLALEGSLQKRGIVEQCCTSICSLYQLENYCN",  # Your sequence
        }
    ]
}

# 2. Make the POST request
response = requests.post(url, json=payload, headers=headers)
response.raise_for_status()

# 3. Parse JSON response
data = response.json()

# 4. Extract the raw mmCIF string content
mmcif_string = data["structures"][0]["structure"]

# 5. Write to a .cif file
output_filename = "predicted_structure.cif"
with open(output_filename, "w") as f:
    f.write(mmcif_string)

print(f"Structure saved successfully to {output_filename}")
