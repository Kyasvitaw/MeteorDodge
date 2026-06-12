import pygame
import sys
import random

pygame.init()

WIDTH=800
HEIGHT=800

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("METEOR DODGE")

background=pygame.image.load("galaxy.jpg").convert()
background=pygame.transform.scale(background,(WIDTH,HEIGHT))

#spaceship
spaceship_img=pygame.image.load("spaceRockets.png").convert_alpha()
spaceship_img=pygame.transform.scale(spaceship_img,(60,60))

class spaceship:
    def __init__(self,x,y,img):
        self.x=x
        self.y=y
        self.img=img
        self.width=img.get_width()
        self.height=img.get_height()
        self.speed=6

    def move(self,keys):
        if keys[pygame.K_LEFT]:
            self.x-=self.speed
        if keys[pygame.K_RIGHT]:
            self.x+=self.speed
        if keys[pygame.K_UP]:
            self.y-=self.speed
        if keys[pygame.K_DOWN]:
            self.y+=self.speed
        self.x = max(0, min(WIDTH - self.width, self.x))

    def draw(self,screen):
        screen.blit(self.img,(self.x,self.y))

    def get_rect(self):
        return pygame.Rect(self.x,self.y,self.width,self.height)
    
    def reached_top(self):
        return self.y<=0
    
#meteor
meteor_img=pygame.image.load("spaceMeteors.png").convert_alpha()
meteor_img=pygame.transform.scale(meteor_img,(40,40))

class meteor:
    def __init__(self,x,y,img,speed):
        self.x=x
        self.y=y
        self.img=img
        self.width=img.get_width()
        self.height=img.get_height()
        self.speed=speed

    def move(self):
        self.y+=self.speed

    def draw(self,screen):
        screen.blit(self.img,(self.x,self.y))

    def get_rect(self):
        return pygame.Rect(self.x,self.y,self.width,self.height)
    
    def collide_with_player(self,player):
        return self.get_rect().colliderect(player.get_rect())
    
    def is_off_screen(self):
        return self.y>=HEIGHT

clock=pygame.time.Clock()
font=pygame.font.SysFont(None,36)
bigfont=pygame.font.SysFont(None,72)

start_time = pygame.time.get_ticks()

player=spaceship(WIDTH//2-30,HEIGHT-62,spaceship_img)
meteors = []
meteors.append(meteor(random.randint(0, WIDTH - 40), 0, meteor_img, 4))
spawn_timer=0


running=True
gameover=False
won=False

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    elapsed=(pygame.time.get_ticks()-start_time)/1000
    tl=60-elapsed

    for m in meteors:
        if m.collide_with_player(player):
            tl=-1
    if tl>=0 and not won:
        keys=pygame.key.get_pressed()
        player.move(keys)

        if player.reached_top():
            won=True
        
        spawn_timer += 1
        if spawn_timer > 30:  
            meteors.append(meteor(random.randint(0, WIDTH - 40), 0, meteor_img, 4))
            spawn_timer = 0

        for m in meteors:
            m.move()

        meteors=[m for m in meteors if not m.is_off_screen() ]

        

        screen.blit(background,(0,0))
        player.draw(screen)
        for m in meteors:
            m.draw(screen)
        text2=font.render(f"Time Left: {int(tl)}",True,(255,255,255))
        screen.blit(text2,(600,50))

    else:
        screen.fill((0, 0, 0))
        
        if won:
            over_text=bigfont.render("YOU WON:)", True, (255,255,255))
            final_text = font.render("Dont play again Get back to work",True, (0,0,255))

        else:
            over_text = bigfont.render("GAME OVER", True, (255, 0, 0))
            final_text = font.render(":(", True, (255, 255, 255))

        screen.blit(over_text, (250, 250))
        screen.blit(final_text, (320, 340))

    pygame.display.update()

pygame.quit()
sys.exit()