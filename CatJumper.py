import pygame
import math
import random
import time
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (100, 100, 100)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_BLUE = (0, 0, 140)
BLUE = (0, 0, 255)
GOLD = (255, 210, 0)
DARK_GREEN = (0, 100, 0)
MENUCOLOR = (0, 0, 65)
LEVELS_COLOR = (0, 0, 230)
PLATCOLOR = (80, 0, 170)
HOVERBG = (50, 100, 255)

pygame.init()
pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)

info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h
scr = pygame.display.set_mode((WIDTH, HEIGHT))
scenterx = WIDTH / 2
scentery = HEIGHT / 2
clock = pygame.time.Clock()

def sound(filename):
    sound1 = pygame.mixer.Sound(resource_path(filename))
    return sound1

def load_image(filename, size=None, convert_alpha=True):
    image = pygame.image.load(resource_path(filename))
    if convert_alpha:
        image = image.convert_alpha()
    else:
        image = image.convert()
    if size:
        image = pygame.transform.scale(image, size)
    return image

pygame.mixer.music.load(resource_path('Sounds/background.wav'))
pygame.mixer.music.play(-1)
class Assets:
    shot = sound('Sounds/shot.wav')
    shot.set_volume(0.5)
    win = sound('Sounds/win.wav')
    clap = sound('Sounds/clap.wav')
    exp = sound('Sounds/exp.flac')
    lose = sound('Sounds/lose.wav')
    kill = sound('Sounds/killmonstr.wav')
    zombie1 = sound('Sounds/Zombie Sound.wav')
    zombie2 = sound('Sounds/Zombie Attack Sound.wav')
    zombie3 = sound('Sounds/Zombie Boss Sound.wav')
    losel = sound('Sounds/losel.wav')
    loseh = sound('Sounds/loseh.wav')
    jump = sound('Sounds/jump.wav')
    jump.set_volume(0.2)
    coinsound = sound('Sounds/coinso.wav')
    open = sound('Sounds/Chest Creak.wav')
    hs = sound('Sounds/hs.mp3')
    hs.set_volume(0.3)
    opk = sound('Sounds/keyl.wav')

    sky = load_image('Images/sky1.jpg', (WIDTH, HEIGHT), False)
    key = load_image('Images/key.png', (30, 30))
    heart = load_image('Images/heart.png', (35, 35))
    cat = load_image('Images/cat.png', (60, 60))
    catArm = load_image('Images/catArm.png', (60, 60))
    catArmshop = load_image('Images/catArm.png', (150, 150))
    star = load_image('Images/star.png', (40, 40))
    spikes = load_image('Images/spikes1.png')
    bronze = load_image('Images/bronz.png', (80, 80))
    silver = load_image('Images/silver.png', (80, 80))
    gold = load_image('Images/gold.png', (80, 80))
    starcoin = load_image('Images/starcoin.png', (50, 50))
    zombie = load_image('Images/zombie.png', (150, 200))
    rock = load_image('Images/rock.png', (40, 40))
    bomba = load_image('Images/000.png', (90, 90))
    granada = load_image('Images/granada.png', (30, 30))
    granada1 = load_image('Images/granada1.png', (30, 30))
    enemy = load_image('Images/mutant.png', (60, 60))
    AKM = load_image('Images/AKM.png', (60, 25))
    AKM1 = load_image('Images/AKM1.png', (60, 25))
    chest = load_image('Images/treasure chest0001.png', (90, 90))
    chestop = load_image('Images/treasure chest0007.png', (90, 90))
frames4 = []
for i in range(0, 7):
    image = load_image(f"Images/treasure chest000{i}.png", (90, 90))
    frames4.append(image)
frames3 = []
for i in range(1, 5):
    image = load_image(f"Images/explosion-0{i}.png", (60, 60))
    frames3.append(image)
frames2 = []
for i in range(1, 5):
    image = load_image(f"Images/explosion-0{i}.png", (150, 150))
    frames2.append(image)
frames = []
for i in range(0, 10):
    image = load_image(f"Images/00{i}.png", (90, 90))
    frames.append(image)
heartim = pygame.transform.scale(Assets.heart, (120, 120))
font = pygame.font.SysFont("Arial", 32)
font2 = pygame.font.SysFont("Arial", 35)
mefont = pygame.font.SysFont("Arial", 40)
lfont = pygame.font.SysFont("Arial", 60)
lffont = pygame.font.SysFont("Arial", 100)
class Hp:
    def __init__(self, x, y, size=35, image=Assets.heart):
        self.x = x
        self.y = y
        self.size = size
        self.image = image

    def draw(self):
        scr.blit(self.image, (self.x, self.y))

class Sprite:
    def __init__(self, x, y, width=60, height=60, orimage=Assets.cat):
        self.rect = pygame.Rect(x, y, width, height)
        self.orimage = orimage
        self.image = orimage
        self.mask = pygame.mask.from_surface(self.orimage)
        self.speed_y = 0
        self.gravity = 0.5
        self.jump_power = -10.5
        self.jump_power2 = -10
        self.speed = 8
        self.speedx = 10
        self.on_ground = False
        self.collected_stars = 0
        self.facing_right = True

    def update(self, platforms, stars):
        self.speed_y += self.gravity
        self.rect.y += self.speed_y

        self.on_ground = False
        for platform in platforms[:]:
            for platform in platforms:
                for platform in platforms:
                    if self.rect.colliderect(platform.rect) and self.speed_y > 0:
                        self.rect.bottom = platform.rect.top
                        self.speed_y = 0
                        self.on_ground = True

                        if hasattr(platform, 'last_dx'):
                            self.rect.x += platform.last_dx
                        if hasattr(platform, 'last_dy'):
                            self.rect.y += platform.last_dy
                        if getattr(platform, 'disap', False) and platform.touched_time is None:
                            platform.touched_time = pygame.time.get_ticks()

        for star in stars[:]:
            if self.rect.colliderect(star.rect):
                Assets.coinsound.play()
                stars.remove(star)
                self.collected_stars += 1
    def colb_right(self):
        if self.rect.x < WIDTH:
            for _ in range(10):
                self.rect.x += self.speedx
                self.speed_y = self.jump_power2

    def colb_left(self):
        if self.rect.x > 0:
            for _ in range(10):
                self.rect.x -= self.speedx
                self.speed_y = self.jump_power2

    def jump(self):
        if self.on_ground:
            self.speed_y = self.jump_power
            Assets.jump.play()

    def move_left(self):
        if self.rect.left > 0:
            self.rect.x -= self.speed
            self.facing_right = False

    def move_right(self):
        if self.rect.right < WIDTH:
            self.rect.x += self.speed
            self.facing_right = True

    def draw(self):
        if self.facing_right:
            self.image = self.orimage
        else:
            self.image = pygame.transform.flip(self.orimage, True, False)
        scr.blit(self.image, (self.rect.x, self.rect.y))

class Pl:
    def __init__(self, x, y, width=80, height=20, color2=PLATCOLOR, color=BLACK, move_x=False, move_y=False, x_min=None, x_max=None, y_min=None, y_max=None, speed=5, disap=False):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.color2 = color2
        self.move_x = move_x
        self.move_y = move_y
        self.speed = speed
        self.disap = disap

        self.x_min = x_min if x_min is not None else 0
        self.x_max = x_max if x_max is not None else WIDTH
        self.y_min = y_min if y_min is not None else 0
        self.y_max = y_max if y_max is not None else HEIGHT

        self.direction_x = 1
        self.direction_y = 1
        self.last_dx = 0
        self.last_dy = 0

        self.touched_time = None

        self.fall_speed = 0
        self.gravity = 0.5
        self.falling = False

    def update(self):
        self.last_dx = 0
        self.last_dy = 0

        if self.move_x:
            dx = self.speed * self.direction_x
            self.rect.x += dx
            self.last_dx = dx
            if self.rect.left <= self.x_min or self.rect.right >= self.x_max:
                self.direction_x *= -1

        if self.move_y:
            dy = self.speed * self.direction_y
            self.rect.y += dy
            self.last_dy = dy
            if self.rect.top <= self.y_min or self.rect.bottom >= self.y_max:
                self.direction_y *= -1

        if self.disap and self.touched_time is not None:
            self.falling = True

        if self.falling:
            self.fall_speed += self.gravity
            self.rect.y += self.fall_speed

    def draw(self):
        pygame.draw.rect(scr, BLACK, self.rect, border_radius=8)
        inrect = self.rect.inflate(-10, -10)
        pygame.draw.rect(scr, self.color2, inrect, border_radius=6)

class Star:
    def __init__(self, x, y, size=40, image=Assets.star):
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))

    def draw(self):
        scr.blit(self.image, self.rect)
class Point:
    def __init__(self, x, y, radius, color=WHITE):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color

    def draw(self):
        pygame.draw.circle(scr, self.color, (self.x, self.y), self.radius)

class Button:
    def __init__(self, x, y, w, h, text, font, color=WHITE, bg=(0, 0, 0, 0), hoverbg=HOVERBG, outline_color=BLACK, infl=10, outline_width=4):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = font
        self.color = color
        self.bg = bg
        self.hoverbg = hoverbg
        self.infl = infl
        self.outline_width = outline_width
        self.outline_color = outline_color

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        current_bg = self.hoverbg if self.rect.collidepoint(mouse_pos) else self.bg
        button_surf = pygame.Surface(self.rect.size, pygame.SRCALPHA)

        pygame.draw.rect(button_surf, self.color, button_surf.get_rect(), border_radius=8)
        inner_rect = pygame.Rect(0, 0, self.rect.width, self.rect.height).inflate(-self.infl, -self.infl)
        pygame.draw.rect(button_surf, current_bg, inner_rect, border_radius=8)

        surface.blit(button_surf, self.rect.topleft)

        text_surface = self.font.render(self.text, True, self.color)
        outline_surface = self.font.render(self.text, True, self.outline_color)

        text_width = text_surface.get_width()
        text_height = text_surface.get_height()
        center_x = self.rect.x + self.rect.width // 2
        center_y = self.rect.y + self.rect.height // 2

        for dx in range(-self.outline_width, self.outline_width + 1):
            for dy in range(-self.outline_width, self.outline_width + 1):
                if dx != 0 or dy != 0:
                    surface.blit(outline_surface,
                                 (center_x - text_width // 2 + dx,
                                  center_y - text_height // 2 + dy))

        surface.blit(text_surface,
                     (center_x - text_width // 2,
                      center_y - text_height // 2))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class Spike:
    def __init__(self, x, y, w, h, ang, image=Assets.spikes):
        self.rect = pygame.Rect(x, y, w, h)
        self.image = image
        self.image = pygame.transform.scale(self.image, (w, h))
        self.image = pygame.transform.rotate(self.image, ang)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.mask = pygame.mask.from_surface(self.image)
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.ang = ang

    def draw(self):
        scr.blit(self.image, (self.x, self.y))

class Rock:
    def __init__(self, x, y=0, w=40, h=40, image=Assets.rock, speed=3.5):
        self.rect = pygame.Rect(x, y, w, h)
        self.image = image
        self.speed = speed
        self.x = x
        self.y = y
    def update(self):
        self.y += self.speed
        self.rect.y = self.y
    def draw(self):
        scr.blit(self.image, (self.x, self.y))

class Keyl:
    def __init__(self, x, y, size=30, image=Assets.key):
        self.rect = pygame.Rect(x, y, size, size)
        self.image = image
    def draw(self):
        scr.blit(self.image, (self.rect.x, self.rect.y))

class Boss:
    def __init__(self, x, y, w=150, h=200, speed=1.3, image=Assets.zombie):
        self.rect = pygame.Rect(x, y, w, h)
        self.image = image
        self.x = x
        self.y = y
        self.speed = speed
        self.facing_right = True
        self.speed_y = 0
        self.gravity = 0.5

    def walkply(self, player):
        if abs(self.x - player.rect.x) < 2:
            return
        if self.x < player.rect.x:
            self.x += self.speed
            self.facing_right = True
        elif self.x > player.rect.x:
            self.x -= self.speed
            self.facing_right = False
        self.rect.x = self.x

    def del_(self):
        self.x = 10000
        self.rect.x = 10000

    def update(self, platforms):
        self.speed_y += self.gravity
        self.rect.y += self.speed_y

        self.on_ground = False
        for platform in platforms[:]:
            for platform in platforms:
                for platform in platforms:
                    if self.rect.colliderect(platform.rect) and self.speed_y > 0:
                        self.rect.bottom = platform.rect.top
                        self.speed_y = 0
                        self.on_ground = True

                        if hasattr(platform, 'last_dx'):
                            self.rect.x += platform.last_dx
                        if hasattr(platform, 'last_dy'):
                            self.rect.y += platform.last_dy
                        if getattr(platform, 'disap', False) and platform.touched_time is None:
                            platform.touched_time = pygame.time.get_ticks()

    def draw(self):
        if self.facing_right:
            scr.blit(self.image, (self.x, self.y))
        else:
            flipped_image = pygame.transform.flip(self.image, True, False)
            scr.blit(flipped_image, (self.x, self.y))

class Enemy:
    def __init__(self, x, y, w=60, h=60, image=Assets.enemy, speed=2):
        self.rect = pygame.Rect(x, y, w, h)
        self.image = image
        self.x = x
        self.y = y
        self.speed = speed
        self.speedx = 300
        facing_right = True

    def walkplyx(self, player):
        if self.x < player.rect.x:
            self.x += self.speed
            self.facing_right = True
        elif self.x > player.rect.x:
            self.x -= self.speed
            self.facing_right = False
        self.rect.x = self.x

    def walkplyy(self, player):
        if self.y < player.rect.y:
            self.y += self.speed
            self.facing_right = True
        elif self.y > player.rect.y:
            self.y -= self.speed
            self.facing_right = False
        self.rect.y = self.y

    def draw(self):
        if self.facing_right:
            scr.blit(self.image, (self.x, self.y))
        else:
            flipped_image = pygame.transform.flip(self.image, True, False)
            scr.blit(flipped_image, (self.x, self.y))

class Bullet:
    def __init__(self, x=10, y=10, angle=0, color=GOLD, speed=50, r=3):
        self.rect = pygame.Rect(x, y, 5, 5)
        self.radius = r
        self.x = x
        self.y = y
        self.speed = speed
        rad = math.radians(angle)
        self.dx = math.cos(rad) * speed
        self.dy = -math.sin(rad) * speed
        self.color = color

    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)

class Bomba:
    def __init__(self, x, y, w=40, h=40, image=Assets.bomba):
        self.rect = pygame.Rect(x, y, w, h)
        self.image = image
        self.x = x
        self.y = y
        self.w = w
        self.h = h

    def draw(self):
        scr.blit(self.image, (self.x, self.y))

class Explosion:
    def __init__(self, x, y, frames=frames):
        self.frames = frames
        self.index = 0
        self.timer = 0
        self.x = x
        self.y = y
        self.finished = False

    def update(self):
        self.timer += 1
        if self.timer % 5 == 0:
            self.index += 1
            if self.index >= len(self.frames):
                self.finished = True

    def draw(self):
        if not self.finished:
            scr.blit(self.frames[self.index], (self.x, self.y))

class Granada:
    def __init__(self, x=10, y=10, angle=0, speed=8, image=Assets.granada):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.x = x
        self.y = y
        self.speed = speed
        rad = math.radians(angle)
        self.dx = math.cos(rad) * speed
        self.dy = -math.sin(rad) * speed
        self.image = image

    def update(self):
        self.x += self.dx
        self.y += self.dy
        self.rect.x = self.x
        self.rect.y = self.y

    def draw(self):
        scr.blit(self.image, (self.x, self.y))

def draw_text(surface, text, font, x, y, text_color, outline_color, outline_width=1):
    text_surface = font.render(text, True, text_color)
    outline_surface = font.render(text, True, outline_color)

    for dx in range(-outline_width, outline_width + 1):
        for dy in range(-outline_width, outline_width + 1):
            if dx != 0 or dy != 0:
                surface.blit(outline_surface, (x + dx, y + dy))

        surface.blit(text_surface, (x, y))
points = []
def pointssp(color):
    sc = False
    for _ in range(100):
        points.append(Point(x=random.randint(5, WIDTH-5), y=random.randint(5, HEIGHT-5), radius=random.randint(1, 4)))
    for p in points:
        p.draw()
    sc = random.choice([True, False])
    if sc:
        scr.fill(color)
        points.clear()

lives = []
explosions = []
player = Sprite(1, 1)
skins = []
def gethp():
    global lives
    for _ in range(5):
        life = []
        for i in range(3):
            life.append(Hp(200 + i * 40, 25))
        lives.append(life)

def lose_heart(res):
    global lives, game_state
    if lives:
        current_life = lives[0]
        if current_life:
            current_life.pop()
            Assets.losel.play()
            if not current_life:
                lives.pop(0)
                Assets.loseh.play()
                res()
                if not lives:
                    game_state = "shop"
                    Assets.lose.play()
                    pygame.mixer.music.play()

def lose_lives(res):
    global lives, game_state
    if lives:
        del lives[0]
        Assets.loseh.play()
        res()
        if not lives:
            game_state = "shop"
            Assets.lose.play()
            pygame.mixer.music.play()

def draw_hearts():
    global lives
    current_life = lives[0]
    for h in current_life:
        h.draw()

win1 = pygame.Rect(1200, 200, 50, 50)
best_lvlstars1 = 0
lvlstars1 = 0
def res1():
    global player, stars1, plat1
    player.rect.topleft = (100, 500)
    player.speed_y = 0
    player.collected_stars = 0
    plat1 = [
        Pl(100, 650),
        Pl(385, 570),
        Pl(120, 450),
        Pl(600, 375, move_x=True, x_min=340, x_max=780, speed=4),
        Pl(1000, 700),
        Pl(1250, 380, move_y=True, y_min=330, y_max=655, speed=3),
    ]
    stars1 = [
        Star(180, 300),
        Star(980, 400),
        Star(305, 530),
        Star(400, 240)
    ]
plat1 = []
stars1 = []

win2 = pygame.Rect(700, 600, 40, 40)
lvlstars2 = 0
best_lvlstars2 = 0
def res2():
    global player, stars2, plat2
    player.rect.topleft = (230, 100)
    player.speed_y = 0
    player.collected_stars = 0
    plat2 = [
        Pl(200, 300),
        Pl(680, 550),
        Pl(1000, 600),
        Pl(1250, 500),
        Pl(1050, 390),
        Pl(800, 700),
        Pl(1000, 270),
    ]
    stars2 = [
        Star(670, 400),
        Star(900, 400),
        Star(1290, 350),
        Star(1090, 250),
        Star(840, 600),
        Star(1050, 100),
    ]
plat2 = []
stars2 = []

win3 = pygame.Rect(700, 600, 40, 40)
lvlstars3 = 0
best_lvlstars3 = 0
def res3():
    global player, stars3, plat3, spikes3
    player.rect.topleft = (130, 100)
    player.speed_y = 0
    player.collected_stars = 0
    plat3 = [
        Pl(130, 300),
        Pl(400, 300),
        Pl(620, 300, width=300),
        Pl(1030, 400),
        Pl(650, 420, width=300),
        Pl(550, 550, width=300),

        Pl(360, 545, width=20, height=110),
        Pl(530, 545, width=20, height=110),
        Pl(380, 750, width=200),
    ]
    stars3 = [
        Star(750, 250),
        Star(730, 370),
        Star(275, 160),
        Star(430, 600),
    ]
    spikes3 = [
        Spike(650, 200, 100, 40, 180),
        Spike(750, 200, 100, 40, 180),
        Spike(850, 200, 100, 40, 180),
        Spike(620, 320, 100, 40, 180),
        Spike(720, 320, 100, 40, 180),
        Spike(820, 320, 100, 40, 180),
        Spike(235, 250, 130, 50, 360),
        Spike(490, 300, 120, 40, 360),
        Spike(380, 550, 100, 40, 270),
        Spike(490, 550, 100, 40, 90),
    ]
plat3 = []
stars3 = []
spikes3 = []

lvlstars4 = 0
best_lvlstars4 = 0
win4 = pygame.Rect(60, 680, 40, 40)
clear_spike4 = Keyl(1320, 250)
def res4():
    global player, stars4, plat4, spikes4
    player.rect.topleft = (1310, 400)
    player.speed_y = 0
    player.collected_stars = 0
    plat4 = [
        Pl(1300, 500),
        Pl(1000, 500, disap=True, color2=RED),
        Pl(700, 500, disap=True, color2=RED),
        Pl(400, 500, disap=True, color2=RED),
        Pl(100, 400),

        Pl(1000, 300, disap=True, color2=RED),
        Pl(700, 300, disap=True, color2=RED),
        Pl(400, 300, disap=True, color2=RED),
        Pl(1300, 300),
    ]
    stars4 = [
        Star(1020, 460),
        Star(720, 460),
        Star(420, 460),
        Star(1020, 260),
        Star(720, 260),
        Star(420, 260),
    ]
    spikes4 = [
        Spike(30, 610, 100, 40, 0),
        Spike(0, 650, 100, 40, 90),
        Spike(30, 740, 100, 40, 180),
        Spike(125, 645, 100, 40, 270),
    ]
plat4 = []
stars4 = []
spikes4 = []

lvlstars5 = 0
best_lvlstars5 = 0
win5 = pygame.Rect(1280, 680, 40, 40)
spkt5 = True
clear_spike5 = Keyl(40, 200)
spkt52 = True
clear_spike52 = Keyl(40, 620)
def res5():
    global player, stars5, plat5, spikes5
    player.rect.topleft = (1310, 460)
    player.speed_y = 0
    player.collected_stars = 0
    plat5 = [
        Pl(1300, 500),
        Pl(1300, 380, disap=True, color2=RED),
        Pl(1300, 250),
        Pl(500, 250, move_x=True, x_min=350, x_max=1200, speed=4),
        Pl(130, 250),
        Pl(5, 400),
        Pl(190, 400),
        Pl(5, 600, width=300),
    ]
    stars5 = [
        Star(900, 100),
        Star(600, 100),
        Star(120, 420),
        Star(600, 650),
    ]
    spikes5 = [
        Spike(90, 370, 100, 40, 0),
        Spike(1250, 620, 100, 40, 0),
        Spike(1215, 650, 100, 40, 90),
        Spike(1250, 740, 100, 40, 180),
        Spike(1340, 647, 100, 40, 270),
        Spike(100, 620, 100, 40, 180),
        Spike(200, 620, 100, 40, 180),
    ]
plat5 = []
stars5 = []
spikes5 = []

lvlstars6 = 0
best_lvlstars6 = 0
win6 = pygame.Rect(1250, 680, 40, 40)
spkt6 = True
clear_spike6 = Keyl(1200, 500)
def res6():
    global player, stars6, plat6, spikes6
    player.rect.topleft = (100, 500)
    player.speed_y = 0
    player.collected_stars = 0
    plat6 = [
        Pl(100, 600),
        Pl(300, 500, disap=True, color2=RED),
        Pl(100, 400, disap=True, color2=RED),
        Pl(300, 300, disap=True, color2=RED),
        Pl(500, 200, disap=True, color2=RED),
        Pl(770, 200, disap=True, color2=RED),
    ]
    stars6 = [
        Star(315, 400),
        Star(100, 300),
        Star(320, 220),
        Star(520, 100),
        Star(720, 100),
        Star(1200, 300)
    ]
plat6 = []
stars6 = []
spikes6 = []

best_lvlstars7 = 0
lvlstars7 = 0
clear_spike7 = Keyl(1200, 150)
win7 = pygame.Rect(1280, 680, 40, 40)
def res7():
    global player, stars7, plat7, spikes7
    player.rect.topleft = (50, 650)
    player.speed_y = 0
    player.collected_stars = 0
    plat7 = [
        Pl(50, 750),
        Pl(300, 650, disap=True, color2=RED),
        Pl(100, 550, disap=True, color2=RED),
        Pl(300, 430, disap=True, color2=RED),
        Pl(1100, 300, disap=True, color2=RED),
        Pl(800, 300, disap=True, color2=RED),
        Pl(500, 0, width=60, height=100),
        Pl(500, 300, width=60, height=500),
    ]
    stars7 = [
        Star(315, 500),
        Star(120, 450),
        Star(1110, 250),
        Star(810, 250)
    ]
    spikes7 = [
        Spike(460, 350, 100, 40, 90),
        Spike(460, 450, 100, 40, 90),
        Spike(460, 550, 100, 40, 90),
        Spike(460, 650, 100, 40, 90),
        Spike(560, 350, 100, 40, 270),
        Spike(560, 450, 100, 40, 270),
        Spike(560, 550, 100, 40, 270),
        Spike(560, 650, 100, 40, 270),
        Spike(460, 0, 100, 40, 90),
        Spike(560, 0, 100, 40, 270),
        Spike(1340, 647, 100, 40, 270),
        Spike(1250, 620, 100, 40, 0),
        Spike(1215, 650, 100, 40, 90),
        Spike(1250, 747, 100, 40, 180),
    ]
plat7 = []
stars7 = []
spikes7 = []

best_lvlstars8 = 0
lvlstars8 = 0
unplat8 = Keyl(1100, 250)
unplat82 = Keyl(880, 400)
unplat83 = Keyl(720, 340)
unplat84 = Keyl(480, 250)
win8 = pygame.Rect(100, 600, 40, 40)
def res8():
    global player, stars8, plat8, spikes8
    player.rect.topleft = (710, 100)
    player.speed_y = 0
    player.collected_stars = 0
    plat8 = [
        Pl(700, 200),
    ]
    stars8 = [
        Star(1110, 290),
        Star(880, 450),
        Star(200, 340),
        Star(110, 500)
    ]
plat8 = []
stars8 = []
spikes8 = []

best_lvlstars9 = 0
lvlstars9 = 0
unplat9 = Keyl(570, 620)
unplat92 = Keyl(340, 620)
unplat93 = Keyl(160, 620)
unplat94 = Keyl(340, 340)
unplat95 = Keyl(370, 140)
unplat96 = Keyl(1200, 600)
unplat97 = Keyl(1200, 500)
win9 = pygame.Rect(980, 680, 40, 40)
def res9():
    global player, stars9, plat9, spikes9, dr1, dr2, dr3, dr4, dr5, dr6, dr7, spavnenen, weapons, enemys, curweapon
    weapons.clear()
    curweapon = None
    enemys.clear()
    player.rect.topleft = (800, 600)
    player.speed_y = 0
    player.collected_stars = 0
    plat9 = [
        Pl(800, 700),
    ]
    stars9 = []
    spikes9 = [
        Spike(1040, 647, 100, 40, 270),
        Spike(950, 620, 100, 40, 0),
        Spike(920, 650, 100, 40, 90),
        Spike(950, 740, 100, 40, 180),
    ]
    dr1 = True
    dr2 = False
    dr3 = False
    dr4 = False
    dr5 = False
    dr6 = False
    dr7 = False
    spavnenen = False
dr1 = True
dr2 = False
dr3 = False
dr4 = False
dr5 = False
dr6 = False
dr7 = False
spavnenen = False
plat9 = []
stars9 = []
spikes9 = []
def spavnen_en():
    Assets.hs.play()
    for _ in range(5):
        enemys.append(Enemy(x=1350, y=random.randint(50, 750)))
    for _ in range(5):
        enemys.append(Enemy(x=50, y=random.randint(50, 750)))

winboss4 = 4
winboss = 1
lvlstars10 = 0
best_lvlstars10 = 0
def res10():
    global player, plat10, stars10, spikes10, boss, bhp, bombs, enemys, spavn_enemy, spavnall, spavn_gren, spavn, curweapon, granades_ply
    enemys.clear()
    granades_ply = 1
    boss = Boss(700, 500)
    bhp = 400
    player.rect.topleft = (650, 200)
    player.speed_y = 0
    player.collected_stars = 0
    curweapon = "ak47"
    plat10 = [
        Pl(10, 700, WIDTH-20, 30),
        Pl(1150, 580),
        Pl(170, 580),
        Pl(150, 450),
        Pl(350, 350),
        Pl(500, 450),
        Pl(650, 350),
        Pl(800, 450),
        Pl(950, 350),
        Pl(1170, 450),
    ]
    stars10 = [
        Star(220, 665),
        Star(520, 665),
        Star(1120, 665),
        Star(820, 665),
    ]
    spikes10 = [
        Spike(0, 0, 100, 40, 270),
        Spike(0, 100, 100, 40, 270),
        Spike(0, 200, 100, 40, 270),
        Spike(0, 300, 100, 40, 270),
        Spike(0, 400, 100, 40, 270),
        Spike(0, 500, 100, 40, 270),
        Spike(0, 600, 100, 40, 270),
        Spike(WIDTH-40, 0, 100, 40, 90),
        Spike(WIDTH-40, 100, 100, 40, 90),
        Spike(WIDTH-40, 200, 100, 40, 90),
        Spike(WIDTH-40, 300, 100, 40, 90),
        Spike(WIDTH-40, 400, 100, 40, 90),
        Spike(WIDTH-40, 500, 100, 40, 90),
        Spike(WIDTH-40, 600, 100, 40, 90),
    ]
    bombs = [
        Bomba(200, 635),
        Bomba(1100, 635),
    ]
    spavnall = True
    spavn_enemy = False
    spavn = False
    spavn_gren = False
spavnall = True
spavn_enemy = False
spavn = False
spavn_gren = False
plat10 = []
stars10 = []
spikes10 = []
rocks = []
enemys = []
bombs = []
def spavn_rock():
    xcor = [1170, 150, 350, 500, 650, 800, 950, 1170]
    for _ in range(2):
        rocks.append(Rock(random.choice(xcor)))
        rocks.append(Rock(random.randint(100, 1300)))
def spavn_en():
    for i in range(2):
        Assets.hs.play()
        xcor = [(1170, 50), (150, 50), (350, 50), (500, 50), (650, 50), (800, 50), (950, 50)]
        x, y = random.choice(xcor)
        enemys.append(Enemy(x=x, y=y))
        enemys.append(Enemy(x=random.randint(100, 1300), y=150))
def megaspavn():
    Assets.hs.play()
    global granades_ply
    vrs = random.choice([True, False])
    if vrs:
        granades_ply += 1
    for i in range(10):
        xcor = [(1170, 50), (150, 50), (350, 50), (500, 50), (650, 50), (800, 50), (950, 50)]
        x, y = random.choice(xcor)
        enemys.append(Enemy(x=x, y=y))
        enemys.append(Enemy(random.randint(100, 1300), random.randint(10, 100)))

last_shot_time = 0
shot_cooldown = 200
last_shot_time2 = 0
shot_cooldown2 = 700
bullets = []
granades = []
granades_ply = 0
weapons = []
curweapon = None
cur_skin = "cat"

hp = []
starimg3 = pygame.transform.scale(Assets.star, (50, 50))
keyb = [Button(scenterx-100, 35, 200, 60, "MENU", mefont),]
lvl = [
    Button(scenterx-200, 15, 90, 55, 'menu', font, infl=6, outline_width=2),
    Button(scenterx-100, 15, 100, 55, 'restart', font, infl=6, outline_width=2),
]
shop = [Button(scenterx-100, 35, 200, 60, "MENU", mefont),
    Button(50, 250, 140, 55, 'GET HP', mefont),
    Button(50, 600, 140, 55, 'CatArm', mefont)
]
menu_buttons = [
    Button(scenterx-150, 200, 300, 60, "LEVELS", mefont),
    Button(scenterx-150, 300, 300, 60, "SHOP", mefont),
    Button(scenterx-150, 500, 300, 60, "EXIT", mefont),
    Button(scenterx-150, 400, 300, 60, 'KEYBOARD', mefont)
]
level_buttons = [
    Button(scenterx-100, 35, 200, 60, "MENU", mefont),
    Button(scenterx-450, 250, 100, 100, "1", lfont, infl=8),
    Button(scenterx-250, 250, 100, 100, "2", lfont, infl=8),
    Button(scenterx-50, 250, 100, 100, "3", lfont, infl=8),
    Button(scenterx+150, 250, 100, 100, "4", lfont, infl=8),
    Button(scenterx+350, 250, 100, 100, "5", lfont, infl=8),
    Button(scenterx-450, 500, 100, 100, "6", lfont, infl=8),
    Button(scenterx-250, 500, 100, 100, "7", lfont, infl=8),
    Button(scenterx-50, 500, 100, 100, "8", lfont, infl=8),
    Button(scenterx+150, 500, 100, 100, "9", lfont, infl=8),
    Button(scenterx+350, 500, 100, 100, "10", lfont, infl=8),
]
def lock():
    draw_text(scr, 'THIS LEVEL IS LOCKED!', font, scenterx-150, 100, RED, BLACK, 2)
start_time = time.time()
start_time2 = time.time()
start_time3 = time.time()
start_time4 = time.time()
event_interval = random.uniform(2.0, 5.0)
event_interval2 = random.uniform(8.0, 12.0)
event_interval3 = random.uniform(15.0, 30.0)
event_interval4 = random.uniform(2.0, 10.0)

gethp()
game_state = "menu"
unlock = 1
starcoins = 0
running = True
while running:
    clock.tick(60)
    scr.fill(MENUCOLOR)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = pygame.mouse.get_pos()
            if game_state == "menu":
                if menu_buttons[0].is_clicked(pos) and len(lives) > 0:
                    game_state = "levels"
                elif menu_buttons[1].is_clicked(pos):
                    game_state = "shop"
                elif menu_buttons[2].is_clicked(pos):
                    running = False
                elif menu_buttons[3].is_clicked(pos):
                    game_state = "keyboard"
            elif game_state == "levels":
                if level_buttons[0].is_clicked(pos):
                    game_state = "menu"
                elif level_buttons[1].is_clicked(pos):
                    game_state = "1"
                    res1()
                elif level_buttons[2].is_clicked(pos) and unlock >= 2:
                    game_state = "2"
                    res2()
                elif level_buttons[3].is_clicked(pos) and unlock >= 3:
                    game_state = "3"
                    res3()
                elif level_buttons[4].is_clicked(pos) and unlock >= 4:
                    game_state = "4"
                    res4()
                elif level_buttons[5].is_clicked(pos) and unlock >= 5:
                    game_state = "5"
                    res5()
                elif level_buttons[6].is_clicked(pos) and unlock >= 6:
                    game_state = "6"
                    res6()
                elif level_buttons[7].is_clicked(pos) and unlock >= 7:
                    game_state = "7"
                    res7()
                elif level_buttons[8].is_clicked(pos) and unlock >= 8:
                    game_state = "8"
                    res8()
                elif level_buttons[9].is_clicked(pos) and unlock >= 9:
                    game_state = "9"
                    res9()
                elif level_buttons[10].is_clicked(pos) and unlock >= 10:
                    game_state = "10"
                    res10()
            elif game_state == "keyboard":
                if keyb[0].is_clicked(pos):
                    game_state = "menu"
            elif game_state == "shop":
                if shop[0].is_clicked(pos):
                    game_state = "menu"
                elif shop[1].is_clicked(pos) and starcoins >= 3 and len(lives) == 0:
                    gethp()
                    starcoins -= 5
                elif shop[2].is_clicked(pos) and starcoins >= 20 and "catArm" not in skins:
                    skins.append("catArm")
                    cur_skin = "catArm"
                    starcoins -= 20
            elif game_state == "1":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res1()
            elif game_state == "2":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res2()
            elif game_state == "3":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res3()
            elif game_state == "4":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res4()
            elif game_state == "5":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res5()
            elif game_state == "6":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res6()
            elif game_state == "7":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res7()
            elif game_state == "8":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res8()
            elif game_state == "9":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res9()
            elif game_state == "10":
                if lvl[0].is_clicked(pos):
                    game_state = "levels"
                    enemys.clear()
                    pygame.mixer.music.play(-1)
                elif lvl[1].is_clicked(pos):
                    res10()

    if game_state == "menu":
        pointssp(MENUCOLOR)
        for btn in menu_buttons:
            btn.draw(scr)
        draw_text(scr, "CAT JUMPER", lffont, scenterx-250, 50, (0, 0, 0), (255, 255, 255), 4)

    elif game_state == "keyboard":
        pointssp(MENUCOLOR)
        for btn in keyb:
            btn.draw(scr)
        if unlock < 9:
            draw_text(scr,'PRESS SPACE TO JUMP', mefont, 100, 100, (255, 255, 255), (0, 0, 0), 4)
            draw_text(scr, 'PRESS "A" TO MOVE LEFT', mefont, 100, 150, (255, 255, 255), (0, 0, 0), 4)
            draw_text(scr, 'PRESS "D" TO MOVE RIGHT', mefont, 100, 200, (255, 255, 255), (0, 0, 0), 4)
            draw_text(scr, 'PRESS "Z-X" WHEN YOU IN SHOP TO CHANGE SKINS', mefont, 100, 250, (255, 255, 255), (0, 0, 0), 4)
        elif unlock > 8:
            draw_text(scr, 'PRESS SPACE TO JUMP', mefont, 100, 100, (255, 255, 255), (0, 0, 0), 4)
            draw_text(scr, 'PRESS "A" TO MOVE LEFT', mefont, 100, 150, (255, 255, 255), (0, 0, 0), 4)
            draw_text(scr, 'PRESS "D" TO MOVE RIGHT', mefont, 100, 200, (255, 255, 255), (0, 0, 0), 4)
            draw_text(scr, 'PRESS "Z-X" WHEN YOU IN SHOP TO CHANGE SKINS', mefont, 100, 250, (255, 255, 255), (0, 0, 0),4)
            draw_text(scr, 'PRESS LKM TO SHOT', mefont, 100, 300, (255, 255, 255), (0, 0, 0), 4)
            draw_text(scr, 'PRESS 1-2 TO CHANGE WEAPONS', mefont, 100, 350, (255, 255, 255), (0, 0, 0), 4)
    elif game_state == "shop":
        pointssp(MENUCOLOR)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_z]:
            cur_skin = "cat"
        if keys[pygame.K_x] and "catArm" in skins:
            cur_skin = "catArm"

        if cur_skin == "cat":
            player.orimage = Assets.cat
        elif cur_skin == "catArm":
            player.orimage = Assets.catArm
        for btn in shop:
            btn.draw(scr)
        draw_text(scr, f'X{starcoins}', font, 60, 20, GOLD, BLACK, 2)
        draw_text(scr, 'X5 StarCoins', font, 200, 260, GOLD, BLACK, 2)
        draw_text(scr, 'X20 StarCoins', font, 200, 610, GOLD, BLACK, 2)
        draw_text(scr, '5X', lfont, 40, 150, RED, BLACK, 2)
        scr.blit(Assets.starcoin, (10, 10))
        scr.blit(Assets.catArmshop, (55, 440))
        scr.blit(heartim, (100, 120))
        if starcoins <= 9:
            draw_text(scr, 'StarCoins', font, 110, 20, GOLD, BLACK, 2)
        if starcoins >= 10 and starcoins < 100:
            draw_text(scr, 'StarCoins', font, 120, 20, GOLD, BLACK, 2)
        if starcoins >= 100 and starcoins < 1000:
            draw_text(scr, 'StarCoins', font, 140, 20, GOLD, BLACK, 2)
        if starcoins >= 1000:
            draw_text(scr, 'StarCoins', font, 210, 20, GOLD, BLACK, 2)

    elif game_state == "levels":
        pointssp(MENUCOLOR)
        if level_buttons[2].is_clicked(pos) and unlock < 2:
            lock()
        elif level_buttons[3].is_clicked(pos) and unlock < 3:
            lock()
        elif level_buttons[4].is_clicked(pos) and unlock < 4:
            lock()
        elif level_buttons[5].is_clicked(pos) and unlock < 5:
            lock()
        elif level_buttons[6].is_clicked(pos) and unlock < 6:
            lock()
        elif level_buttons[7].is_clicked(pos) and unlock < 7:
            lock()
        elif level_buttons[8].is_clicked(pos) and unlock < 8:
            lock()
        elif level_buttons[9].is_clicked(pos) and unlock < 9:
            lock()
        elif level_buttons[10].is_clicked(pos) and unlock < 10:
            lock()

        for btn in level_buttons:
            btn.draw(scr)
        if best_lvlstars1 > 0:
            if best_lvlstars1 == 2 or best_lvlstars1 == 1:
                scr.blit(Assets.bronze, (300, 215))
            elif best_lvlstars1 == 3:
                scr.blit(Assets.silver, (300, 215))
            elif best_lvlstars1 >= 4:
                scr.blit(Assets.gold, (300, 215))

        if best_lvlstars2 > 0:
            if best_lvlstars2 == 2 or best_lvlstars2 == 1 or best_lvlstars2 == 3:
                scr.blit(Assets.bronze, (500, 215))
            elif best_lvlstars2 == 4 or best_lvlstars2 == 5:
                scr.blit(Assets.silver, (500, 215))
            elif best_lvlstars2 > 5:
                scr.blit(Assets.gold, (500, 215))

        if best_lvlstars3 > 0:
            if best_lvlstars3 == 2 or best_lvlstars3 == 1:
                scr.blit(Assets.bronze, (700, 215))
            elif best_lvlstars3 == 3:
                scr.blit(Assets.silver, (700, 215))
            elif best_lvlstars3 >= 4:
                scr.blit(Assets.gold, (700, 215))

        if best_lvlstars4 > 0:
            if best_lvlstars4 == 2 or best_lvlstars4 == 1:
                scr.blit(Assets.bronze, (900, 215))
            elif best_lvlstars4 == 4:
                scr.blit(Assets.silver, (900, 215))
            elif best_lvlstars4 >= 5:
                scr.blit(Assets.gold, (900, 215))

        if best_lvlstars5 > 0:
            if best_lvlstars5 == 2 or best_lvlstars5 == 1:
                scr.blit(Assets.bronze, (1100, 215))
            elif best_lvlstars5 == 3:
                scr.blit(Assets.silver, (1100, 215))
            elif best_lvlstars5 >= 4:
                scr.blit(Assets.gold, (1100, 215))

        if best_lvlstars6 > 0:
            if best_lvlstars6 == 2 or best_lvlstars6 == 1:
                scr.blit(Assets.bronze, (300, 465))
            elif best_lvlstars6 == 4 or best_lvlstars6 == 5:
                scr.blit(Assets.silver, (300, 465))
            elif best_lvlstars6 > 5:
                scr.blit(Assets.gold, (300, 465))

        if best_lvlstars7 > 0:
            if best_lvlstars7 == 2 or best_lvlstars7 == 1:
                scr.blit(Assets.bronze, (500, 465))
            elif best_lvlstars7 == 3:
                scr.blit(Assets.silver, (500, 465))
            elif best_lvlstars7 >= 4:
                scr.blit(Assets.gold, (500, 465))

        if best_lvlstars8 > 0:
            if best_lvlstars8 == 2 or best_lvlstars8 == 1:
                scr.blit(Assets.bronze, (700, 465))
            elif best_lvlstars8 == 3:
                scr.blit(Assets.silver, (700, 465))
            elif best_lvlstars8 >= 4:
                scr.blit(Assets.gold, (700, 465))

        if best_lvlstars9 > 0:
            if best_lvlstars9 == 2 or best_lvlstars9 == 1:
                scr.blit(Assets.bronze, (900, 465))
            elif best_lvlstars9 == 4 or best_lvlstars9 == 5:
                scr.blit(Assets.silver, (900, 465))
            elif best_lvlstars9 > 5:
                scr.blit(Assets.gold, (900, 465))

        if best_lvlstars10 > 0:
            if best_lvlstars10 == 2 or best_lvlstars10 == 1:
                scr.blit(Assets.bronze, (1100, 465))
            elif best_lvlstars10 == 3:
                scr.blit(Assets.silver, (1100, 465))
            elif best_lvlstars10 >= 4:
                scr.blit(Assets.gold, (1100, 465))

    elif game_state == "1":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        pygame.draw.ellipse(scr, GREEN, win1,)
        pygame.draw.ellipse(scr, BLACK, win1, 5)
        for btn in lvl:
            btn.draw(scr)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font,165, 25, RED, BLACK, 3)
        draw_hearts()

        now = pygame.time.get_ticks()
        plat1 = [p for p in plat1 if not (p.disap and p.touched_time and now - p.touched_time >= 250)]

        for platform in plat1:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat1, stars1)
        player.draw()

        for star in stars1:
            star.draw()
        draw_text(scr, f'X{player.collected_stars}/4', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res1)

        if player.rect.colliderect(win1):
            Assets.win.play()
            lvlstars1 = player.collected_stars
            if player.collected_stars > best_lvlstars1:
                best_lvlstars1 = player.collected_stars
            if unlock < 2:
                unlock += 1
            starcoins += 1
            game_state = "2"
            res2()

    elif game_state == "2":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        pygame.draw.ellipse(scr, GREEN, win2, )
        pygame.draw.ellipse(scr, BLACK, win2, 5)
        for btn in lvl:
            btn.draw(scr)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font, 165, 25, RED, BLACK, 3)
        draw_hearts()

        now = pygame.time.get_ticks()
        plat2 = [p for p in plat2 if not (p.disap and p.touched_time and now - p.touched_time >= 250)]
        for platform in plat2:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat2, stars2)
        player.draw()

        for star in stars2:
            star.draw()

        draw_text(scr, f'X{player.collected_stars}/6', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res2)

        if player.rect.colliderect(win2):
            Assets.win.play()
            lvlstars2 = player.collected_stars
            if player.collected_stars > best_lvlstars2:
                best_lvlstars2 = player.collected_stars
            if unlock < 3:
                unlock += 1
            starcoins += 1
            game_state = "3"
            res3()

    elif game_state == "3":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        for btn in lvl:
            btn.draw(scr)
        pygame.draw.ellipse(scr, GREEN, win3, )
        pygame.draw.ellipse(scr, BLACK, win3, 5)
        for btn in lvl:
            btn.draw(scr)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font,165, 25, RED, BLACK, 3)
        draw_hearts()

        now = pygame.time.get_ticks()
        plat3 = [p for p in plat3 if not (p.disap and p.touched_time and now - p.touched_time >= 250)]

        for platform in plat3:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat3, stars3)
        player.draw()

        for spike in spikes3:
            offset_x = spike.rect.x - player.rect.x
            offset_y = spike.rect.y - player.rect.y
            if player.mask.overlap(spike.mask, (offset_x, offset_y)):
                lose_lives(res3)
                break

        for spike in spikes3:
            spike.draw()

        for star in stars3:
            star.draw()

        draw_text(scr, f'X{player.collected_stars}/4', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res3)

        if player.rect.colliderect(win3):
            Assets.win.play()
            lvlstars3 = player.collected_stars
            if player.collected_stars > best_lvlstars3:
                best_lvlstars3 = player.collected_stars
            if unlock < 4:
                unlock += 1
            starcoins += 1
            game_state = "4"
            res4()

    elif game_state == "4":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        for btn in lvl:
            btn.draw(scr)
        pygame.draw.ellipse(scr, GREEN, win4)
        pygame.draw.ellipse(scr, BLACK, win4, 5)
        if spikes4:
            clear_spike4.draw()
            if player.rect.colliderect(clear_spike4.rect):
                Assets.opk.play()
                spikes4.clear()
                plat4.clear()
                plat4.append(Pl(1300, 300))
                plat4.append(Pl(1000, 200, move_x=True, x_min=100, x_max=1350, speed=4))

        for btn in lvl:
            btn.draw(scr)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font, 165, 25, RED, BLACK, 3)
        draw_hearts()

        now = pygame.time.get_ticks()
        plat4 = [p for p in plat4 if not (p.disap and p.touched_time and now - p.touched_time >= 300)]

        for platform in plat4:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat4, stars4)
        player.draw()

        for spike in spikes4:
            offset_x = spike.rect.x - player.rect.x
            offset_y = spike.rect.y - player.rect.y
            if player.mask.overlap(spike.mask, (offset_x, offset_y)):
                lose_lives(res4)
                break

        for spike in spikes4:
            spike.draw()

        for star in stars4:
            star.draw()
        draw_text(scr, f'X{player.collected_stars}/6', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res4)

        if player.rect.colliderect(win4):
            Assets.win.play()
            lvlstars4 = player.collected_stars
            if player.collected_stars > best_lvlstars4:
                best_lvlstars4 = player.collected_stars
            if unlock < 5:
                unlock += 1
            starcoins += 1
            game_state = "5"
            res5()
    elif game_state == "5":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        for btn in lvl:
            btn.draw(scr)
        pygame.draw.ellipse(scr, GREEN, win5, )
        pygame.draw.ellipse(scr, BLACK, win5, 5)
        if len(spikes5) > 6:
            clear_spike5.draw()
        if len(spikes5) > 4:
            clear_spike52.draw()
        if player.rect.colliderect(clear_spike52.rect) and spkt52:
            Assets.opk.play()
            spikes5.clear()
            spikes5.append(Spike(100, 620, 100, 40, 180))
            spikes5.append(Spike(200, 620, 100, 40, 180))
            spkt52 = False
        if player.rect.colliderect(clear_spike5.rect) and spkt5:
            Assets.opk.play()
            spikes5.clear()
            spikes5.append(Spike(1250, 620, 100, 40, 0))
            spikes5.append(Spike(1215, 660, 100, 40, 90))
            spikes5.append(Spike(1245, 740, 100, 40, 180))
            spikes5.append(Spike(1340, 647, 100, 40, 270))
            spikes5.append(Spike(100, 620, 100, 40, 180))
            spikes5.append(Spike(200, 620, 100, 40, 180))
            plat5.append(Pl(301, 720, move_x=True, x_min=10, x_max=1350, speed=4))
            spkt5 = False

        for btn in lvl:
            btn.draw(scr)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font, 165, 25, RED, BLACK, 3)
        draw_hearts()

        now = pygame.time.get_ticks()
        plat5 = [p for p in plat5 if not (p.disap and p.touched_time and now - p.touched_time >= 250)]

        for platform in plat5:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat5, stars5)
        player.draw()

        for spike in spikes5:
            offset_x = spike.rect.x - player.rect.x
            offset_y = spike.rect.y - player.rect.y
            if player.mask.overlap(spike.mask, (offset_x, offset_y)):
                lose_lives(res5)
                break

        for spike in spikes5:
            spike.draw()

        for star in stars5:
            star.draw()
        draw_text(scr, f'X{player.collected_stars}/4', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res5)

        if player.rect.colliderect(win5):
            Assets.win.play()
            lvlstars5 = player.collected_stars
            if player.collected_stars > best_lvlstars5:
                best_lvlstars5 = player.collected_stars
            if unlock < 6:
                unlock += 1
            starcoins += 1
            game_state = "6"
            res6()

    elif game_state == "6":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        for btn in lvl:
            btn.draw(scr)
        pygame.draw.ellipse(scr, GREEN, win6, )
        pygame.draw.ellipse(scr, BLACK, win6, 5)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font, 165, 25, RED, BLACK, 3)
        draw_hearts()
        now = pygame.time.get_ticks()

        plat6 = [p for p in plat6 if not (p.disap and p.touched_time and now - p.touched_time >= 250)]
        for platform in plat6:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat6, stars6)
        player.draw()

        for star in stars6:
            star.draw()

        draw_text(scr, f'X{player.collected_stars}/6', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res6)

        if player.rect.colliderect(win6):
            Assets.win.play()
            lvlstars6 = player.collected_stars
            if player.collected_stars > best_lvlstars6:
                best_lvlstars6 = player.collected_stars
            if unlock < 7:
                unlock += 1
            starcoins += 2
            game_state = "7"
            res7()
    elif game_state == "7":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        pygame.draw.ellipse(scr, GREEN, win7, )
        pygame.draw.ellipse(scr, BLACK, win7, 5)
        if len(spikes7) > 13:
            clear_spike7.draw()
            if player.rect.colliderect(clear_spike7.rect):
                Assets.opk.play()
                spikes7.clear()
                spikes7.append(Spike(460, 350, 100, 40, 90))
                spikes7.append(Spike(460, 450, 100, 40, 90))
                spikes7.append(Spike(460, 550, 100, 40, 90))
                spikes7.append(Spike(460, 650, 100, 40, 90))
                spikes7.append(Spike(560, 350, 100, 40, 270))
                spikes7.append(Spike(560, 450, 100, 40, 270))
                spikes7.append(Spike(560, 550, 100, 40, 270))
                spikes7.append(Spike(560, 650, 100, 40, 270))
                spikes7.append(Spike(460, 0, 100, 40, 90))
                spikes7.append(Spike(560, 0, 100, 40, 270))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font, 165, 25, RED, BLACK, 3)
        draw_hearts()

        for spike in spikes7:
            offset_x = spike.rect.x - player.rect.x
            offset_y = spike.rect.y - player.rect.y
            if player.mask.overlap(spike.mask, (offset_x, offset_y)):
                lose_lives(res7)
                break

        for spike in spikes7:
            spike.draw()

        now = pygame.time.get_ticks()
        plat7 = [p for p in plat7 if not (p.disap and p.touched_time and now - p.touched_time >= 250)]
        for platform in plat7:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat7, stars7)
        player.draw()

        for star in stars7:
            star.draw()

        for btn in lvl:
            btn.draw(scr)

        draw_text(scr, f'X{player.collected_stars}/4', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res7)

        if player.rect.colliderect(win7):
            Assets.win.play()
            lvlstars7 = player.collected_stars
            if player.collected_stars > best_lvlstars7:
                best_lvlstars7 = player.collected_stars
            if unlock < 8:
                unlock += 1
            starcoins += 2
            game_state = "8"
            res8()

    elif game_state == "8":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        for btn in lvl:
            btn.draw(scr)
        pygame.draw.ellipse(scr, GREEN, win8, )
        pygame.draw.ellipse(scr, BLACK, win8, 5)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font, 165, 25, RED, BLACK, 3)
        draw_hearts()

        if len(plat8) == 1:
            unplat8.draw()
            if player.rect.colliderect(unplat8.rect):
                Assets.opk.play()
                plat8.append(Pl(1100, 400))

        if len(plat8) == 2:
            unplat82.draw()
            if player.rect.colliderect(unplat82.rect):
                Assets.opk.play()
                plat8.append(Pl(870, 500))

        if len(plat8) == 3:
            unplat83.draw()
            if player.rect.colliderect(unplat83.rect):
                Assets.opk.play()
                plat8.append(Pl(680, 400))

        if len(plat8) == 4:
            unplat84.draw()
            if player.rect.colliderect(unplat84.rect):
                Assets.opk.play()
                plat8.append(Pl(480, 300))

        now = pygame.time.get_ticks()
        plat8 = [p for p in plat8 if not (p.disap and p.touched_time and now - p.touched_time >= 300)]
        for platform in plat8:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat8, stars8)
        player.draw()

        for star in stars8:
            star.draw()

        draw_text(scr, f'X{player.collected_stars}/4', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res8)

        if player.rect.colliderect(win8):
            Assets.win.play()
            lvlstars8 = player.collected_stars
            if player.collected_stars > best_lvlstars8:
                best_lvlstars8 = player.collected_stars
            if unlock < 9:
                unlock += 1
            starcoins += 2
            game_state = "9"
            res9()

    elif game_state == "9":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        for btn in lvl:
            btn.draw(scr)
        pygame.draw.ellipse(scr, GREEN, win9, )
        pygame.draw.ellipse(scr, BLACK, win9, 5)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()
        draw_text(scr, f'{len(lives)}X', font, 165, 25, RED, BLACK, 3)
        draw_hearts()

        if dr1:
            unplat9.draw()
            if player.rect.colliderect(unplat9.rect):
                Assets.opk.play()
                plat9.clear()
                plat9.append(Pl(550, 700))
                dr1 = False
                dr2 = True

        if dr2:
            unplat92.draw()
            if player.rect.colliderect(unplat92.rect):
                Assets.opk.play()
                plat9.clear()
                plat9.append(Pl(320, 700))
                dr2 = False
                dr3 = True

        if dr3:
            unplat93.draw()
            if player.rect.colliderect(unplat93.rect):
                Assets.opk.play()
                plat9.clear()
                player.rect.topleft = (100, 350)
                plat9.append(Pl(100, 450))
                dr3 = False
                dr4 = True

        if dr4:
            unplat94.draw()
            if player.rect.colliderect(unplat94.rect):
                Assets.opk.play()
                plat9.clear()
                player.rect.topleft = (100, 150)
                plat9.append(Pl(140, 250))
                dr4 = False
                dr5 = True

        if dr5:
            unplat95.draw()
            if player.rect.colliderect(unplat95.rect):
                Assets.opk.play()
                plat9.clear()
                plat9.append(Pl(420, 250, disap=True, color2=RED))
                plat9.append(Pl(730, 250, disap=True, color2=RED))
                stars9 += [Star(1110, 200), Star(1150, 300), Star(1190, 400), Star(1200, 500)]
                dr5 = False
                dr6 = True

        if dr6:
            unplat96.draw()
            if player.rect.colliderect(unplat96.rect):
                Assets.opk.play()
                player.rect.topleft = (600, 50)
                plat9.clear()
                plat9.append(Pl(600, 250, width=300))
                dr6 = False
                dr7 = True

        if dr7:
            if not weapons:
                scr.blit(Assets.chest, (800, 160))
                chestrect = pygame.Rect(800, 160, 90, 70)
                if player.rect.colliderect(chestrect):
                    Assets.open.play()
                    explosions.append(Explosion(800, 160, frames=frames4))
                    weapons.append("ak47")
                    dr7 = False
                    spavnenen = True

                if curweapon != "ak47":
                    draw_text(scr, 'PRESS 1', lfont, scenterx - 130, 80, WHITE, BLACK, 3)
                if curweapon == "ak47":
                    show_press1 = False

        if weapons:
            if len(enemys) == 0:
                unplat97.draw()
                if player.rect.colliderect(unplat97.rect):
                    Assets.opk.play()
                    player.rect.topleft = (980, 100)
                    plat9.clear()
                    spikes9.clear()
                    stars9 += [Star(980, 300), Star(980, 500)]

        if spavnenen:
            spavnen_en()
            spavnenen = False

        for bullet in bullets[:]:
            bullet.update()
            bullet.draw(scr)
            if (bullet.x < 0 or bullet.x > WIDTH or bullet.y < 0 or bullet.y > HEIGHT):
                if bullet in bullets:
                    bullets.remove(bullet)
                    continue

        for enemy in enemys:
            enemy.walkplyx(player)
            enemy.walkplyy(player)
            enemy.draw()
            for bullet in bullets:
                if bullet.rect.colliderect(enemy.rect):
                    enemys.remove(enemy)
                    Assets.kill.play()
                    explosions.append(Explosion(enemy.rect.x, enemy.rect.y, frames=frames3))
        for enemy in enemys:
            if enemy.rect.colliderect(player.rect):
                enemys.remove(enemy)
                Assets.kill.play()
                lose_heart(res9)

        for spike in spikes9:
            offset_x = spike.rect.x - player.rect.x
            offset_y = spike.rect.y - player.rect.y
            if player.mask.overlap(spike.mask, (offset_x, offset_y)):
                lose_lives(res9)
                break

        for spike in spikes9:
            spike.draw()

        now = pygame.time.get_ticks()
        plat9 = [p for p in plat9 if not (p.disap and p.touched_time and now - p.touched_time >= 250)]
        for platform in plat9:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        player.update(plat9, stars9)
        player.draw()

        for star in stars9:
            star.draw()

        for explosion in explosions[:]:
            explosion.update()
            explosion.draw()
            if explosion.finished:
                explosions.remove(explosion)

        draw_text(scr, f'X{player.collected_stars}/6', font, 60, 20, GOLD, BLACK, 3)
        scr.blit(starimg3, (10, 10))

        if keys[pygame.K_1]:
            if "ak47" in weapons:
                curweapon = "ak47"

        if curweapon == "ak47":
            player_center = (player.rect.x + player.rect.width // 2 + 10, player.rect.y + player.rect.height // 2 + 20)
            mouse_x, mouse_y = pygame.mouse.get_pos()
            dx = mouse_x - player_center[0]
            dy = mouse_y - player_center[1]
            angle = math.degrees(math.atan2(-dy, dx))

            if angle > 90 or angle < -90:
                an = -3
                rotated_weapon = pygame.transform.rotate(Assets.AKM1, angle)
            else:
                an = 3
                rotated_weapon = pygame.transform.rotate(Assets.AKM, angle)
            weapon_pos = rotated_weapon.get_rect(center=player_center)
            scr.blit(rotated_weapon, weapon_pos)

            mouse_buttons = pygame.mouse.get_pressed()
            if mouse_buttons[0]:
                current_time = pygame.time.get_ticks()
                if current_time - last_shot_time > shot_cooldown:
                    Assets.shot.play()
                    last_shot_time = current_time
                    bullets.append(Bullet(player_center[0], player_center[1], angle=angle+an))

        if player.rect.bottom >= HEIGHT:
            lose_lives(res9)

        if player.rect.colliderect(win9):
            Assets.win.play()
            lvlstars9 = player.collected_stars
            if player.collected_stars > best_lvlstars9:
                best_lvlstars9 = player.collected_stars
            if unlock < 10:
                unlock += 1
            starcoins += 2
            game_state = "10"
            res10()

    elif game_state == "10":
        pygame.mixer.music.stop()
        scr.blit(Assets.sky, (0, 0))
        if bhp > 0:
            bphp = pygame.Rect(950, 20, 410, 40)
            pygame.draw.rect(scr, BLACK, bphp, border_radius=12)
            bhp2 = pygame.Rect(955, 25, 400, 30)
            pygame.draw.rect(scr, RED, bhp2, border_radius=12)
            bphp1 = pygame.Rect(955, 25, bhp, 30)
            pygame.draw.rect(scr, GREEN, bphp1,border_radius=12)
            texthp = font.render(f"{bhp}", True, BLACK)
            scr.blit(texthp, (1100, 23))
        if spavnall:
            current_time3 = time.time()
            elapsed_time3 = current_time3 - start_time3
            if elapsed_time3 >= event_interval3:
                megaspavn()
                start_time3 = current_time3
                event_interval3 = random.uniform(15.0, 30.0)

            current_time2 = time.time()
            elapsed_time2 = current_time2 - start_time2
            if elapsed_time2 >= event_interval2:
                spavn_en()
                start_time2 = current_time2
                event_interval2 = random.uniform(8.0, 12.0)

            current_time = time.time()
            elapsed_time = current_time - start_time
            if elapsed_time >= event_interval:
                spavn_rock()
                start_time = current_time
                event_interval = random.uniform(2.0, 5.0)

            current_time4 = time.time()
            elapsed_time4 = current_time4 - start_time4
            if elapsed_time4 >= event_interval4:
                pl = random.choice([Assets.zombie1, Assets.zombie2, Assets.zombie3])
                pl.play()
                start_time4 = current_time4
                event_interval4 = random.uniform(2.0, 10.0)

        for btn in lvl:
            btn.draw(scr)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            player.jump()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            player.move_left()
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            player.move_right()

        draw_hearts()
        draw_text(scr, f'{len(lives)}X', font, 165, 25, RED, BLACK, 3)

        for rock in rocks:
            if rock.rect.colliderect(player.rect):
                rocks.remove(rock)
                lose_heart(res10)
                break

        for spike in spikes10:
            offset_x = spike.rect.x - player.rect.x
            offset_y = spike.rect.y - player.rect.y
            if player.mask.overlap(spike.mask, (offset_x, offset_y)):
                lose_lives(res10)
                break

        now = pygame.time.get_ticks()
        plat10 = [p for p in plat10 if not (p.disap and p.touched_time and now - p.touched_time >= 250)]
        for platform in plat10:
            if hasattr(platform, 'update'):
                platform.update()
            platform.draw()

        for star in stars10:
            star.draw()

        for spike in spikes10:
            spike.draw()

        for bullet in bullets[:]:
            bullet.update()
            bullet.draw(scr)
            if (bullet.x < 0 or bullet.x > WIDTH or bullet.y < 0 or bullet.y > HEIGHT):
                if bullet in bullets:
                    bullets.remove(bullet)
                    continue

            if bullet.rect.colliderect(boss.rect):
                if bullet in bullets:
                    bullets.remove(bullet)
                    bhp -= 1

        for g in granades[:]:
            g.update()
            g.draw()
            if (g.x < 0 or g.x > WIDTH or g.y < 0 or g.y > HEIGHT):
                if g in granades:
                    granades.remove(g)
                    continue

            if g.rect.colliderect(boss.rect):
                if g in granades:
                    Assets.exp.play()
                    explosions.append(Explosion(g.rect.x, g.rect.y, frames=frames3))
                    granades.remove(g)
                    bhp -= 20

        for enemy in enemys:
            enemy.walkplyx(player)
            enemy.walkplyy(player)
            enemy.draw()
            for bullet in bullets:
                if bullet.rect.colliderect(enemy.rect):
                    Assets.kill.play()
                    enemys.remove(enemy)
                    explosions.append(Explosion(enemy.rect.x, enemy.rect.y, frames=frames3))

        for enemy in enemys:
            if enemy.rect.colliderect(player.rect):
                Assets.kill.play()
                explosions.append(Explosion(enemy.rect.x, enemy.rect.y, frames=frames3))
                enemys.remove(enemy)
                lose_heart(res10)

        for explosion in explosions[:]:
            explosion.update()
            explosion.draw()
            if explosion.finished:
                explosions.remove(explosion)

        boss.update(plat10)
        boss.walkply(player)
        boss.draw()

        for rock in rocks:
            rock.update()
            rock.draw()

        player.update(plat10, stars10)
        player.draw()

        if keys[pygame.K_1]:
                curweapon = "ak47"
        if keys[pygame.K_2]:
            if granades_ply > 0:
                curweapon = "granada"

        if curweapon == "ak47":
            player_center = (player.rect.x + player.rect.width // 2 + 10, player.rect.y + player.rect.height // 2 + 20)
            mouse_x, mouse_y = pygame.mouse.get_pos()
            dx = mouse_x - player_center[0]
            dy = mouse_y - player_center[1]
            angle = math.degrees(math.atan2(-dy, dx))

            if angle > 90 or angle < -90:
                an = -3
                rotated_weapon = pygame.transform.rotate(Assets.AKM1, angle)
            else:
                an = 3
                rotated_weapon = pygame.transform.rotate(Assets.AKM, angle)
            weapon_pos = rotated_weapon.get_rect(center=player_center)
            scr.blit(rotated_weapon, weapon_pos)

            mouse_buttons = pygame.mouse.get_pressed()
            if mouse_buttons[0]:
                current_time = pygame.time.get_ticks()
                if current_time - last_shot_time > shot_cooldown:
                    Assets.shot.play()
                    last_shot_time = current_time
                    bullets.append(Bullet(player_center[0], player_center[1], angle=angle+ an + random.choice([random.randint(0, 2), -random.randint(0, 2)])))

        if curweapon == "granada":
            player_center = (player.rect.x + player.rect.width // 2, player.rect.y + player.rect.height // 2 + 20)
            mouse_x, mouse_y = pygame.mouse.get_pos()
            dx = mouse_x - player_center[0]
            dy = mouse_y - player_center[1]
            angle = math.degrees(math.atan2(-dy, dx))

            if angle > 90 or angle < -90:
                rotated_weapon = pygame.transform.rotate(Assets.granada1, angle)
            else:
                rotated_weapon = pygame.transform.rotate(Assets.granada, angle)
            weapon_pos = rotated_weapon.get_rect(center=player_center)
            scr.blit(rotated_weapon, weapon_pos)

            mouse_buttons = pygame.mouse.get_pressed()
            if mouse_buttons[0]:
                current_time = pygame.time.get_ticks()
                if current_time - last_shot_time2 > shot_cooldown2:
                    last_shot_time2 = current_time
                    if granades_ply > 0:
                        granades.append(Granada(player_center[0], player_center[1], angle=angle + random.choice([random.randint(1, 5), -random.randint(1, 5)])))
                        granades_ply -= 1
                        if granades_ply < 1:
                            curweapon = "ak47"

        draw_text(scr, f'X{granades_ply}', font, 400, 30, DARK_GREEN, BLACK, 3)
        scr.blit(Assets.granada, (370, 30))
        draw_text(scr, f'X{player.collected_stars}/4', font, 90, 25, GOLD, BLACK, 3)
        scr.blit(starimg3, (40, 15))

        for bomba in bombs:
            bomba.draw()
        for bomba in bombs:
            if boss.rect.colliderect(bomba.rect):
                Assets.exp.play()
                bhp -= 50
                explosions.append(Explosion(bomba.x, bomba.y))
                bombs.remove(bomba)
                granades_ply += 1
        for bomba in bombs:
            if player.rect.colliderect(bomba.rect):
                lose_lives(res10)
                Assets.exp.play()

        if player.rect.colliderect(boss.rect):
            lose_heart(res10)
            if player.rect.x > boss.rect.x:
                player.colb_right()
            elif player.rect.x < boss.rect.x:
                player.colb_left()
        if player.rect.bottom >= HEIGHT:
            lose_lives(res10)

        if bhp <= 0:
            explosions.append(Explosion(boss.x, boss.y, frames=frames2))
            boss.del_()
            winboss = 4

        if winboss == winboss4:
            for _ in range(4):
                megaspavn()
            winboss4 = 3
        if bhp <= 0 and len(enemys) == 0:
            spavnall = False
            win10 = pygame.Rect(660, 600, 40, 40)
            pygame.draw.ellipse(scr, GREEN, win10, )
            pygame.draw.ellipse(scr, BLACK, win10, 5)
            if player.rect.colliderect(win10):
                Assets.win.play()
                Assets.clap.play()
                scr.fill(GREEN)
                draw_text(scr, 'YOU WON BOSS!', lfont, scenterx-200, scentery-50, WHITE, BLACK, 4)
                pygame.display.flip()
                pygame.time.wait(3000)
                lvlstars10 = player.collected_stars
                if player.collected_stars > best_lvlstars10:
                    best_lvlstars10 = player.collected_stars
                if unlock < 11:
                    unlock += 1
                starcoins += 20
                game_state = "levels"

    pygame.display.flip()