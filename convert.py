
import json

try:
    with open('dgim.json', 'r', encoding='utf-8') as f:
        data = f.read()
    
    with open('dgim_data.js', 'w', encoding='utf-8') as f:
        f.write('const dgimData = ' + data + ';')
        
    print("SUCCESS")
except Exception as e:
    print(f"ERROR: {e}")
