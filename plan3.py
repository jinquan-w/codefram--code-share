import moveToPo

moveToPo.moveToPosition(8,8)

type = Entities.Carrot
while True:
	if(can_harvest()):
		harvest()
	ground = get_ground_type()
	if(type == Entities.Carrot):
		if(ground != Grounds.Soil):
			till()
		plant(type)
	elif(ground == Grounds.Soil):
		till()
		plant(type)
	if(get_water() <= 0.5):
		use_item(Items.Water)
	type, (x,y) = get_companion()
	moveToPo.moveToPosition(x,y)