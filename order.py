import json
order = {"item": "paratha" ,"qty": 2,
         "paid": True, "note": None}

text = json.dumps(order, indent = 2)
print(text)
print(type(text))
