import random
import time
import pygame.mouse
import data_object
import image
import peashooter
import sunflower
import zombiebase
from const import *


class Game(object):
    def __init__(self,windows):
        self.money = INITIAL_MONEY
        self.moneyFont = pygame.font.Font(None,60)

        self.zombie_count = self.loadScore()
        self.zombieFont = pygame.font.Font(None, 60)
        self.isGameOver = False
        self.windows = windows
        self.bgp = image.Image( GAME_BACKGROUND_PICTURE )
        self.plants = []
        self.zombies = []
        self.summons = []
        self.hasPlant = []
        self.zombieGenerateTime = 0
        for i in range(GRID_SIZE[0]):
            col = []
            for j in range(GRID_SIZE[1]):
                col.append(0)
            self.hasPlant.append(col)
        self.addSunFlower(0,0)

    def renderFont(self):
        text = self.moneyFont.render("Money: "+ str(self.money),True,(0,0,0))
        text2 = self.moneyFont.render("Money: " + str(self.money), True, (255, 255, 255))
        self.windows.blit(text,(13,23))
        self.windows.blit(text2, (10, 23))

        text = self.zombieFont.render("Total defect "+ str(self.zombie_count),True,(0,0,0))
        text2 = self.zombieFont.render("Total defect  " + str(self.zombie_count), True, (255, 255, 255))
        self.windows.blit(text,(13,83))
        self.windows.blit(text2, (10, 83))

    def getIndexByPos(self,pos):
        x = (pos[0] - LEFT_TOP[0]-10) // GRID_SIZE[0]
        y = (pos[1] - LEFT_TOP[1]) // GRID_SIZE[1]
        return x,y

    def generate(self):
        self.bgp.generate(self.windows)
        for plant in self.plants:
            plant.generate(self.windows)
        for summon in self.summons:
            summon.generate(self.windows)
        for zombie in self.zombies:
            zombie.generate(self.windows)
        self.renderFont()
        if self.isGameOver:
            text = self.moneyFont.render("Game Over ", True, (0, 0, 0))
            text2 = self.moneyFont.render("Game Over", True, (255, 255, 255))
            self.windows.blit(text, (600, 500))
            self.windows.blit(text2, (597, 500))

    def update(self):
        self.bgp.update()
        for plant in self.plants:
            plant.update()
            if plant.hasSummon():
                summon = plant.doSummon()
                self.summons.append(summon)
        for summon in self.summons:
            summon.update()
        for zombie in self.zombies:
            zombie.update()
        if time.time() -self.zombieGenerateTime > ZOMBIE_CD:#刷新波数
            self.zombieGenerateTime = time.time()
            self.addZombie(13,random.randint(0,4))
        self.checkSummonVSZombie()
        self.checkZVP()
        for zombie in self.zombies:
            if zombie.my_get_rect().x < 0:
                self.isGameOver = True

        for summon in self.summons:
            if summon.my_get_rect().x > WINDOW_SIZE[0] or summon.my_get_rect().y > WINDOW_SIZE [1]:
                self.summons.remove(summon)
                break

    def checkSummonVSZombie(self):
        for summon in self.summons:
            for zombie in self.zombies:
                if summon.isCollide(zombie):
                    self.fight(summon,zombie)
                    if zombie.hp <= 0:
                        self.zombies.remove(zombie)
                        self.zombie_count += 1
                        self.saveScore()
                    if summon.hp <= 0:
                        self.summons.remove(summon)
                    return

    def checkZVP(self):
        for zombie in self.zombies:
            for plant in self.plants:
                if zombie.zombieEat(plant):
                    self.fight(zombie, plant)
                    if plant.hp <= 0:
                        x = plant.grid_x
                        y = plant.grid_y
                        self.hasPlant[x][y] = 0
                        self.plants.remove(plant)
                        break

    def addZombie(self,x,y):
        position = LEFT_TOP[0] + x * GRID_SIZE[0], LEFT_TOP[1] + y * GRID_SIZE[1]
        zm = zombiebase.ZombieBase(1,position)
        self.zombies.append(zm)

    def addSunFlower(self,x,y):
        self.hasPlant[x][y] = 1
        position = LEFT_TOP[0] + x * GRID_SIZE[0], LEFT_TOP[1] + y * GRID_SIZE[1]
        sf = sunflower.SunFlower(3, position)
        sf.grid_x = x
        sf.grid_y = y
        self.plants.append(sf)

    def addPeaShooter(self,x,y):
        self.hasPlant[x][y] = 1
        position = LEFT_TOP[0] + x * GRID_SIZE[0], LEFT_TOP[1] + y * GRID_SIZE[1]
        sf = peashooter.PeaShooter(PEASHOOTER, position)
        sf.grid_x = x
        sf.grid_y = y
        self.plants.append(sf)

    def mouseClickHandler(self, button):
        if self.isGameOver:
            return
        mouse_position = pygame.mouse.get_pos()
        if self.checkLoot(mouse_position):
            return
        self.checkLoot(mouse_position)
        if button == 1:
            self.checkAddPlant(mouse_position,SUNFLOWER)
        if button == 3:
            self.checkAddPlant(mouse_position,PEASHOOTER)

    def checkLoot(self, mouse_position):
        for summon in self.summons:
            if not summon.canLoot():
                continue
            rect = summon.my_get_rect()
            if rect.collidepoint(mouse_position):
                self.summons.remove(summon)
                self.money += summon.getValue()
                return True
        return False

    def checkAddPlant(self, mouse_position, objId):
        x,y = self.getIndexByPos(mouse_position)
        if x < 0 or x >= GRID_COUNT[0]:
            return
        if y < 0 or y >= GRID_COUNT[1]:
            return
        if self.hasPlant[x][y] == 1:
            return
        if self.money < data_object.data[objId]['VALUE']:
            return
        self.money -= data_object.data[objId]['VALUE']
        if objId == SUNFLOWER:
            self.addSunFlower(x,y)
        elif objId == PEASHOOTER:
            self.addPeaShooter(x,y)

    def fight(self, a, b):
        while True or a.hp > 100 or b.hp > 100:
            a.hp -= b.attack
            b.hp -= a.attack
            if b.hp <= 0:
                return True
            if a.hp <= 0:
                return False
        return False

    def loadScore(self):
        try:
            with open(SCORE_FILE, "r") as f:
                return int(f.read())
        except:
            return 0

    def saveScore(self):
        with open(SCORE_FILE, "w") as f:
            f.write(str(self.zombie_count))