import objectbase
import sunlight


class SunFlower(objectbase.ObjectBase):
    def __init__(self, num, position=(0, 0)):
        super().__init__(num, position)
        self.hasSunlight = False

    def hasSummon(self):
        return self.hasSunlight

    def doSummon(self):
        if self.hasSunlight:
            self.hasSunlight = False
            return sunlight.SunLight(2,(self.position[0]+35,self.position[1]-10))
        return None

    def preSummon(self):
        self.hasSunlight = True

