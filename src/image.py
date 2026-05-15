import pygame


class Image(pygame.sprite.Sprite):
    def __init__(self, pathFmt,pathIndex=0,position=(0,0), pathIndexCount = 0,size = None):
        self.image = None
        self.pathFmt = pathFmt
        self.pathIndex = pathIndex
        self.pathIndexCount = pathIndexCount
        self.position = list(position)          #unchangable to changeable
        self.size = size
        self.updateImage()                     #instead of path = self.pathFmt

    def updateImage(self):
        path = self.pathFmt
        if self.pathIndexCount != 0:
            path = f"{path}/{self.pathIndex}.png"
        self.image = pygame.image.load(path)
        if self.size:
            self.image = pygame.transform.scale(self.image,self.size)

    def updateSize(self, size):
        self.size = size
        self.updateImage()

    def updateIndex(self, pathIndex):
        self.pathIndex = pathIndex
        self.updateImage()

    def my_get_rect(self):
        rect = self.image.get_rect()
        rect.x, rect.y = self.position
        return rect

    def generate(self, windows):
        # generate the image
        # windows.blit(image, image.get_rect())
        windows.blit(self.image, self.my_get_rect())

    def left(self):
        self.position[0] -= 0.25