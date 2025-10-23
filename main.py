import deploy
clear()
pumpkin_size = 0
# pumpkin_size = get_world_size() * get_world_size()
healthy_pumpkins = 0
num_sunflowers = 0
biggest_sunflower = 0
sunflowers_measured = 0
always_harvest = [Entities.Bush, Entities.Grass, Entities.Carrot , Entities.Tree]
while True:
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if can_harvest() and get_entity_type() in always_harvest:
				harvest()
			else:
				if get_entity_type() == Entities.Pumpkin:
					healthy_pumpkins += 1
					#print(healthy_pumpkins)
				if get_entity_type() == Entities.Dead_Pumpkin:
					healthy_pumpkins = 0
				if healthy_pumpkins == pumpkin_size:
					harvest()
				if get_entity_type() == Entities.Sunflower:
					size = measure()
					sunflowers_measured += 1
					if biggest_sunflower == 0:
						biggest_sunflower = size
					if size == 15 or size >= biggest_sunflower and sunflowers_measured == 10:
						harvest()
						sunflowers_measured = 0
			while True:
				if num_sunflowers < 10 and deploy.sunflower():
					num_sunflowers += 1
					break
				if deploy.pumpkin():
					break
				if deploy.carrot():
					break
				if deploy.hay():
					break
				if deploy.tree():
					break
			if get_water() < 0.75 and num_items(Items.Water) > 0 and get_entity_type() != Entities.Pumpkin and not can_harvest():
				use_item(Items.Water)
			move(North)
		move(East)