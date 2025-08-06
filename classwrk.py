
bioDetails = {
		"firstname":"Stephen",
		"lastname":"Simon",
		"Age": 22,
		"Complexion":"Black",
		"martial_status": False,
		"Address":{
				"Country":"Nigeria",
				"State":"Jos",
				"City":"Rayfeild"
			  }
	     }

print(bioDetails["Address"]["City"])


Block_fuse = {
              "Web2":
		{ 
			"Aaron":5,
			"John": 1,
			"Simon": 3
		},
              "Web3":
		{
			"fred":6,
			"leo":-3,
			"joe":4,
		}
	     }	

print(Block_fuse["Web2"]["Aaron"])
Block_fuse["Web2"]["Aaron"] += 100
print(Block_fuse)
