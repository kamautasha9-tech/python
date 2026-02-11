# Dictionary
# It is a collection of key value pairs

Person={

    "firstname" :"Natasha",
    "lastname"  :"Kamau",
    "age" :20,
    "salary" :5000,
    "favourite_colors" :["Blue","Green","Yellow"]
}

print(Person)

# accessing an item on the dictionary
print(Person["age"])

print(Person["salary"])

print(Person["favourite_colors"])

# updating items on the dictionary

Person["age"]=34

print(Person)

Person["salary"]=20000

print(Person)


# adding items on the passport

Person["passport"]="aq123r8"

print(Person)

Person["hobby"]=["swimming","dancing","reading","cooking","Skating"]

print(Person)

# deleting items

del Person["firstname"]
print(Person)

del Person["lastname"]
print(Person)

Person["name"]="Natasha kamau"
print(Person)
