import moveToPo
import wantSpawn
import till1

clear()
for n in range(32):
	wantSpawn.spawn_drone_done(till1.till_1)
	move(North)
moveToPo.moveToPosition(0,0)

hatlist = [Hats.Straw_Hat, Hats.Gray_Hat, Hats.Brown_Hat, Hats.Green_Hat, Hats.Purple_Hat, 
			Hats.Tree_Hat, Hats.Carrot_Hat, Hats.Pumpkin_Hat, Hats.Sunflower_Hat, Hats.Cactus_Hat, Hats.Gold_Hat, 
			Hats.Golden_Tree_Hat, Hats.Golden_Carrot_Hat, Hats.Golden_Pumpkin_Hat, Hats.Golden_Sunflower_Hat, 
			Hats.Golden_Cactus_Hat, Hats.Golden_Gold_Hat, Hats.Dinosaur_Hat, 
			Hats.Traffic_Cone, Hats.Wizard_Hat, Hats.The_Farmers_Remains, Hats.Top_Hat]

for x in range(22):
	def task():
		moveToPo.moveToPosition(21-x,0)
		change_hat(hatlist[21-x])
		while True:
			do_a_flip()
	wantSpawn.spawn_drone_done(task)