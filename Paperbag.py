import pgzrun
import random
FONT_OPTION=(255,255,255)
WIDTH=1000
HEIGHT=800
CENTRE_X=WIDTH/2
CENTRE_Y=HEIGHT/2
CENTRE=(CENTRE_X,CENTRE_Y)
FINAL_LEVEL=6
START_SPEED=10
ITEMS=("bag","battery","bottle","chips")
game_over=False
game_complete=False 
current_level=1
items=[]
animations=[]
def update():
    global items
    if len(items)==0:
        make_items(current_level)
def make_items(number_of_extra_items):
    items_to_create=get_option_to_create(number_of_extra_items)
    new_items=create_items(items_to_create)
    layout_times(new_items)
    animate_items(new_items)
    return new_items
def get_option_to_create():
    items_to_create=["paper"]
    for i in range():
        random_option=random.choice(ITEMS)
        items_to_create.append(random_option)
    return items_to_create






    


pgzrun.go()