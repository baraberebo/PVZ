import time

import objectbase
import peabullet
import sunlight


class PeaShooter(objectbase.ObjectBase):
    def __init__(self, num, position=(0, 0)):
        super().__init__(num, position)
        self.hasShoot = False
        self.hasBullet = False

    def hasSummon(self):
        return self.hasBullet

    def doSummon(self):
        if self.hasBullet:
            self.hasBullet = False
            return peabullet.PeaBullet(0,(self.position[0]+40,self.position[1]+30))
        return None

    def preSummon(self):
        self.hasShoot = True
        self.pathIndex = 0

    def checkImageIndex(self):
        if time.time() - self.preIndexTime <= self.getImageIndexCD():
            return
        self.preIndexTime = time.time()
        idx = self.pathIndex + 1
        if idx == 8 and self.hasShoot:
            self.hasBullet = True
        if idx >= self.pathIndexCount:
            idx = 0
        self.updateIndex(idx)
