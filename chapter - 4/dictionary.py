# info={
#        "key":"value",
#        "name":"laasya",
#        "age": 21 ,
#        "height": 5.1 ,
#        "marks": [23,25,30] ,
#        "is_adult" : True ,
#        2 : 2.4 ,
#        56.6 : 7.8 ,
# }
# print(info)
# print(type(info))

# # Accessing elements

# print(info["name"])
# print(info["age"])
# print(f"name : {info["name"]}")
# print("name :",info["name"])
# print(f"age : {info["age"]}")
# print(f"height : {info["height"]}")
# print(f"marks : {info["marks"]}")
# print(f"is_adult : {info["is_adult"]}")

# changing elements

# info["name"]="dhar"
# info["country"]="singapore"
# print("updated",info)

# empty dict

# dict={}
# print(len(dict))
# dict["name"]="laasya"  # adding values to dict .
# print(dict)
# print(len(dict))

# Nested dictionary

# student = {
#     "name": "laasya"
# }

# Methods 
stu= {
    
       "name":"laasya",
       "age": 21 ,
       "sub": {
           "chem" : 30 ,
           "phy" : 40 , 
            "sci" : 35 ,
              }

}
# dict.keys()
# print(stu.keys())   # default it is printed in dict_keys datatype.
# print(list(stu.keys()))
# print(tuple(stu.keys()))
# print(len(stu))   # print length of dict , total no of keys , nested keys are not counted.
# print(len(list(stu.keys())))

# dict.values()
# print(stu.values()) 
# print(list(stu.values()))
# print(tuple(stu.values()))

# dict.items()
# print(stu.items()) 
# print(list(stu.items()))
# individual items 
# pairs = list(stu.items())
# print(list(pairs[0]))
# print(pairs[1])

#dict.get("keys") 
# print(stu["name"])
# print(stu.get("name"))
# print(stu["name2"])        # Error
# print(stu.get("name2"))      # None is printed. -> no error 

# dict.update()
# new={"city":"delhi"}
# stu.update(new)
# print(stu)
# (or)
# print(stu.update({"city":"hyderbad"}))  # none is printed -> wrong syntax.
stu.update({"city":"hyderbad"})
print(stu)

