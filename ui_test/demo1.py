import json



d = [{"id": ("1", "2", "3"), "name": ("bhanu", "sivanagulu"),
      "department": ("HR", "IT")},
     {"id": ("4", "5", "6"), "name": ("sai", "poori"),
      "department": ("HR", "IT")},
     {"id": ("7", "8", "9"), "name": ("teja", "gowtam"),
      "department": ("finance", "IT")}]


json_data=json.dumps(d)

with open("temp.json",'w') as file:
         file.write(json_data)
