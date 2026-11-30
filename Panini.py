# part1
plan = ["shopping", "cleaning", "laundry", "cooking", "cycling"]
print(plan)
print(plan[0], plan[-1])
print(plan[1:3])
print(plan[::-1])
plan[1] = "excercise"
print(plan)
plan.append("baking")
print(plan)
plan.insert(0, "tennis")
print(plan)
plan.remove("shopping")
plan_wknd = ["cinema", "hiking"]
print(plan + plan_wknd)
print(plan)


# part3
mine = {"chocolate", "pasta", "salad", "tofu", "spinach"}
friend = {"pizza", "pasta", "salad", "soup", "sushi"}
print(mine | friend)
print(mine & friend)
print(mine - friend)
print(friend - mine)

# part4
en_pl = {"dog": "pies", "cat": "kot", "fish": "ryba", "horse": "koń"}
print(en_pl["dog"])
print(len(en_pl))



en_pl.update({"snake": "wąż", "cow": "krowa"})
print(en_pl)
print(list(en_pl.items()))
print(list(en_pl.keys()))
print(list(en_pl.values()))



