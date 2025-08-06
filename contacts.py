Contants_list = {
		 "Mum":80305,
		 "Musa":7085,
		 "Dad":81122
		}
'''
print(Contants_list)
print(Contants_list.get("Mum"))
Contants_list.update({"Musa":38383})
Contants_list.update({"bello":4566})
Contants_list.popitem()
print(Contants_list)
print(Contants_list.items())
'''
new = Contants_list.copy()
new.popitem()
print(new, Contants_list)
