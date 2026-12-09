import random
from datetime import date
from database import list_items, place_order

def generate_orders(db,count):
  names=[]
  for name,category,quantity,price in list_items(db):
    names.append(name)
  if len(names)==0:
    return 0,0

  placed=0
  failed=0
  ordered={}

  for i in range(count):
    name=random.choice(names)
    quantity=random.randint(1,5)
    if place_order(db,name,quantity,date.today().isoformat()):
      placed+=1
      if name in ordered:
        ordered[name]+=quantity
      else:
        ordered[name]=quantity
    else:
      failed+=1

  return placed,failed, ordered