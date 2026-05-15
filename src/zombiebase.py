import objectbase


class ZombieBase(objectbase.ObjectBase):
   def __init__(self, num, position=(0, 0)):
       super().__init__(num, position)
