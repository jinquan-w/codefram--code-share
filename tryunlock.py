import moveToPo
import grass
import wood
import wood2
import corrot
import Pumpkin2
import cactus
import BonePro
import Treasure
import Sunflower
import Sunflower2
import companion


def tryget(item,num):
	drones = 2**num_unlocked(Unlocks.Megafarm)
	
	if(num_unlocked(Unlocks.Polyculture) and (item == Items.Hay or item == Items.Wood or item == Items.Carrot)):
		if(item == Items.Wood):
			wood2.woodplant_more(drones, (1.1)*num)
		else:
			if(item == Items.Carrot):
				cost = get_cost(Entities.Carrot)
				for ite in cost:
					tryget(ite,(1.1)*num)
			companion.companionplant_more(get_world_size(),get_world_size(),drones,item,True,(1.05)*num)
	
	elif(item == Items.Hay):
		if(drones == 1):
			grass.garss_harvest(get_world_size(),(1.05)*num)
		else:
			grass.garss_harvestpro(drones,(1.05)*num)
	
	elif(item == Items.Wood):
		while(num_items(Items.Wood)<(1.05)*num):
			wood.wood_harvest(get_world_size())
	
	elif(item == Items.Carrot):
		cost = get_cost(Entities.Carrot)
		for ite in cost:
			tryget(ite,(1.1)*num)
		moveToPo.moveToPosition(-1,-1)
		while(num_items(Items.Carrot)<(1.05)*num):
			corrot.corrotplant(get_world_size(),get_world_size())
	
	elif(item == Items.Pumpkin):
		cost = get_cost(Entities.Pumpkin)
		if((0.3)*num>100):
			for ite in cost:
				tryget(ite,(0.3)*num)
		moveToPo.moveToPosition(0,0)
		Pumpkin2.pumpkinplantpro2(get_world_size(),get_world_size(),drones,(1.05)*num)
	
	elif(item == Items.Cactus):
		cost = get_cost(Entities.Cactus)
		if((2.2)*num/(get_world_size()**2)>100):
			for ite in cost:
				tryget(ite,(2.2)*num/(get_world_size()**2))
		cactus.cactusminifarm(get_world_size(),get_world_size(),drones,(1.05)*num)
	
	elif(item == Items.Weird_Substance):
		if(num_unlocked(Unlocks.Polyculture)):
			companion.companionplant_more(get_world_size(),get_world_size(),drones,Items.Wood,True,(1.05)*num,True)
		else:
			while(num_items(Items.Weird_Substance)<(1.05)*num):
				wood.wood_harvest(get_world_size(),True)
	
	elif(item == Items.Bone):
		cost = get_cost(Entities.Apple)
		if((2.2)*num/(get_world_size()**2)>100):
			for ite in cost:
				tryget(ite,(2.2)*num/(get_world_size()**2))
		BonePro.BonefarmPro((1.05)*num)
	
	elif(item == Items.Gold):
		tryget(Items.Weird_Substance, num)
		Treasure.Treasuredig_more(drones,num)
		
	elif(item == Items.Power):
		cost = get_cost(Entities.Sunflower)
		for ite in cost:
			tryget(ite,(1.1)*num)
		if(num_unlocked(Unlocks.Mazes)):
			Sunflower2.sunflowerplan2_more(drones,(1.05)*num)
		else:
			Sunflower.sunflower_harvest_more(get_world_size(),get_world_size(),drones,(1.05)*num)
		
			
	clear()
	
def tryunlock(x):
	clear()
	time0 = get_time()
	Flag = False
	while(Flag == False):
		cost = get_cost(x)
		
		for item in cost:
			tryget(item,cost[item])
			if(x != Unlocks.Leaderboard):
				if(num_items(Items.Power)<2000 and num_unlocked(Unlocks.Sunflowers) and get_world_size()>3):
					tryget(Items.Power,min(5000,cost[item]*0.1))
		Flag = unlock(x)
	time1 = get_time()
	quick_print(x,"  花费  ",time1 - time0)