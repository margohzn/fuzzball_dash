import os 
os.environ["SDL_VIDEO_WINDOW_POS"] = f"{100},{100}"

import pgzrun 
import random 

#setting screen width and height 
WIDTH = 900
HEIGHT = 600

score = 0 
lives = 3

platform_speed = 3
platform_timer = 0 
startx = WIDTH + 300

obstical_reward_gap = 100
gap_count = 0
reward_speed = 5
obstical_speed = 2

GRAVITY = 0.3
JUMP_POWER = -10

is_game_over = False


#creating game characters 
fuzzball = Actor("character")
fuzzball.pos = (400,100)
fuzzball.vy = 0
on_platform = False 

obstical = Actor("obstical")

image_plt = ["plt1", "plt2", "plt3", "plt5"]
platforms = []
timer = []

image_rewards = ["reward1", "reward2", "reward3"]
rewards = []

image_bombs = ["obstical"]
obsticals = []

def create_platform():
    plt1 = Actor(random.choice(image_plt))
    plt1.pos = (startx, random.randint(200,500))
    platforms.append(plt1)

def create_reward():
    if platforms: 
        reward = Actor(random.choice(image_rewards))
        last_platform = platforms[-1]  
        reward.pos = (random.randint(950,1000), random.randint(50,int(last_platform.y)))
        rewards.append(reward)

def create_obstical():
    if platforms:
        obstical = Actor(random.choice(image_bombs))
        last_platform = platforms[-1]
        obstical.pos = (random.randint(950,1000), random.randint(50,int(last_platform.y)))
        obsticals.append(obstical)


#fonction draw  
def draw():
    screen.clear()
    #setting background image 
    screen.blit("background", (0,0))

    screen.blit("score_img", (10,60))
    screen.blit("lives_img", (10,20))

    screen.draw.text(f" : {score}", center = (60,80), fontsize = 40)
    screen.draw.text(f" : {lives}", center = (60, 30), fontsize = 40)
    
    if is_game_over == False: 
        #displaying character
        fuzzball.draw()

        for platform in platforms:
            platform.draw()
        for reward in rewards:
            reward.draw()
        for obstical in obsticals:
            obstical.draw()

    elif is_game_over == True:
        if score >= 50:
            screen.draw.text("You win!", center = (450,300), fontszie = 100)
        else:
            screen.draw.text("You lose", center = (450,300), fontsize = 100)

def update():
    global platform_speed, platform_timer, obstical_reward_gap, gap_count, on_platform, score, lives, is_game_over

    if is_game_over == False:

        platform_timer += 1 

        if platform_timer > 110:
            create_platform()
            platform_timer = 0
        if gap_count > obstical_reward_gap:
            if random.random() < 0.2:
                create_obstical()
                gap_count = 0
            else:
                create_reward()
                gap_count = 0
        gap_count+= 1
        #moving actors from right to left
        for platform in platforms:
            platform.x -= platform_speed
            if fuzzball.colliderect(platform) and fuzzball.vy > 0: 
                fuzzball.bottom = platform.top 
                fuzzball.vy = 0 
                on_platform = True
        for reward in rewards: 
            reward.x -= reward_speed
        for obstical in obsticals:
            obstical.x -= obstical_speed
        #removing off out of screen 
        platforms[:] = [platform for platform in platforms if platform.x > -platform.width]
        rewards[:] = [reward for reward in rewards if reward.x > -reward.width]
        obsticals[:] = [obstical for obstical in obsticals if obstical.x > -obstical.width]

        #applying gravity 
        fuzzball.vy += GRAVITY
        fuzzball.y += fuzzball.vy
        on_platform = False

        for reward in rewards:
            if fuzzball.colliderect(reward):
                score+=1
                rewards.remove(reward)
    
        for obstical in obsticals:
            if fuzzball.colliderect(obstical):
                lives-=1
                obsticals.remove(obstical)
                if lives == 0: 
                    is_game_over = True

        if fuzzball.y > HEIGHT:
            is_game_over = True
        elif fuzzball.y < 20:
            fuzzball.y = 21
            fuzzball.vy = 0


def on_key_down(key):
    if key == keys.UP or keys.SPACE:
        fuzzball.vy = JUMP_POWER

pgzrun.go()