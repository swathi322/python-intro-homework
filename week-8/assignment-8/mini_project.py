import csv 
filepath = "../data/messy_data.csv"
clean_data = []
skipped_rows =[]
rows_attempted = 0

#Wrap the file opening in try/except FileNotFoundError. 
try:
    with open (filepath, mode="r" , newline="", encoding="utf-8") as file:

      #Read the ficsv.DictReader.
        reader = csv.DictReader(file)le with 
   
        for row_num, row in enumerate(reader, start=1):
          rows_attempted += 1

          if None in row:
            skipped_rows.append(f"row {row_num}: extra column detected - skipped")
            continue
          #Process each row inside a try/except block. Catch at minimum
          try:
            name = row["name"].strip()
            category = row["category"].strip()
            raw_amount = row["amount"].strip()

            #ValueError — when amount can't be converted to float
            amount = float(raw_amount)

            #Collect successfully parsed rows into a list of dictionaries.
            clean_data.append({
              "name":": category,
              "amoun name,
              "categoryt": amount
            })
          except ValueError:
            skipped_rows.append(f"Row{row_num}:  ValueError - could not convert '{row.get('amount','')}'to float")
          except KeyError as e:
            skipped_rows.append(f"Row{row_num}: KeyError - missing expected column {e}")

except FileNotFoundError:
  print(f"Error: The file'{filepath}' was not found.")
  exit(1)
  
  #Print a summary at the end:
print("=== CSV Report ===")
print(f"Rows attempted: {rows_attempted}")
print(f"Rows parsed: {len(clean_data)}")
print(f"Rows skipped: {len(skipped_rows)}")
print()

print("skipped rows:")
for error in skipped_rows:
  print(f" {error}")
print()

print("clean data:")
for item in clean_data:
  print(f" {item['name']} | {item['category']} | ${item['amount']:.2f} ")