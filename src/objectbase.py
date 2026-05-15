import time
import data_object
import image


class ObjectBase(image.Image):
    def __init__(self, num, position=(0, 0),):
        self.num = num
        self.preIndexTime = 0
        self.prePositionTime = 0
        self.preSummonTime = 0
        self.hp = self.getData()['HP']
        self.attack = self.getData()['ATT']
        super().__init__(
            self.getData()['PATH'],
            0,
            position,
            self.getData()['IMAGE_INDEX_MAX'],
            self.getData()['SIZE'],
        )

    def isCollide(self, other):
        return self.my_get_rect().colliderect( other.my_get_rect() )

    def zombieEat(self, other):
        zombie_rect = self.my_get_rect()
        plant_rect = other.my_get_rect()

        # 先判断是不是同一行
        if abs(zombie_rect.centery - plant_rect.centery) > 20:
            return False

        attack_rect = zombie_rect.copy()
        attack_rect.x -= 30
        attack_rect.width += 30

        return attack_rect.colliderect(plant_rect)

    def getData(self):
        return data_object.data[self.num]

    def getPositionCD(self)->float:
        return self.getData()['POSITION_CD']

    def getImageIndexCD(self):
        return self.getData()['IMAGE_INDEX_CD']

    def getSpeed(self):
        return self.getData()['SPEED']

    def getSummonCd(self):
        return self.getData()['SUMMON_CD']

    def update(self):
        self.checkImageIndex()
        self.checkPosition()
        self.checkSummon()

    def checkSummon(self):
        if time.time() - self.preSummonTime <= self.getSummonCd():
            return
        self.preSummonTime = time.time()
        self.preSummon()

    def checkImageIndex(self):
        if time.time() - self.preIndexTime <= self.getImageIndexCD():
            return
        self.preIndexTime = time.time()
        idx = self.pathIndex + 1
        if idx >= self.pathIndexCount:
            idx = 0
        self.updateIndex(idx)


    def checkPosition(self):
        if time.time() - self.prePositionTime <= self.getPositionCD():
            return False
        self.prePositionTime = time.time()
        speed = self.getSpeed()
        self.position = (self.position[0] + speed[0],self.position[1] + speed[1])
        return True

    def canLoot(self):
        return self.getData()['CAN_LOOT']

    def getValue(self):
        return self.getData()['VALUE']

    def preSummon(self):
        pass

    def hasSummon(self):
        pass

    def doSummon(self):
        pass
