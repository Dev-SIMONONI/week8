import pprint;
'''
me = ([{"data":[()]}],)
print(type(me))

response = {
        #key value --->>> 
		"success": True,
		"message": "your resgister",
		"data": [
			 "example@gmail.com",
			 "braces"
			]
	   }	

#pprint.pprint(response)
print(response["message"])
'''

oxford = {
		"apple":"a common fruit",
		"ball":"a round object",
		"cat":"a domestic animal",
		"dog":"domestic animal",
		"egg":"a spherical object",
		"fish":"a cold blooded",
		"goat":"Messi",
		"house":"a building",
		"idiot":"wild animal",
		"jackal":"wild animal"


	    }
pprint.pprint(oxford)
print(f"meaning of ball ", oxford["ball"])
oxford["kettle"] = "a vessel of boiling"
print(oxford["kettle"])
oxford["jackal"] = "a wild animal in the forest"
print(oxford["jackal"])

#print(oxford.keys(), type(oxford.keys()))
#print(oxford.values(), type(oxford.values()))

