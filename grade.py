import random
def Names():
		name = ["mike", "leo", "nick", "micheal", "john", "fred", "david", "isaac", "adamu", "mary","angel"			, "jessica"]
		choice = random.choice(name)
		return choice
def grade():
	low = 1
	high = 100
	numb = round(random.uniform(low, high),2)
	return numb



randoms = { }
'''
for i in range(1, 10):
	randoms["id"] = i
	randoms["name"] = Names()
	randoms["score"] = grade()
here it stored only the last details in the dict
'''
#here now am able to store each details as a dict in random dict so it is a netted dict with keys i=1
for i in range(1, 101):
    randoms[i] = {
        "id": i,
        "name": Names(),
        "score": grade()
    }

'''
for i in range(int(randoms["score"])):
	if randoms["score"] >= 73:
		print(randoms["score"])
'''
#key is used as the key for the netted dict so key by defaults is 1 using key to loop randoms 
for key in randoms:
    if randoms[key]["score"] >= 73.:
    	#highscore = list(randoms[key]["score"])

		

					print("Highest score students:", randoms[key]["name"],randoms[key]["score"])

for key in randoms:
	if  50 <= randoms[key]["score"] < 70:
		print("Average score students:" ,randoms[key]["name"], randoms[key]["score"])

for key in randoms:
	if randoms[key]["score"]  < 50:
		print("lowest score students:" ,randoms[key]["name"], randoms[key]["score"])

