import pygame

class Ammus:

    def __init__(self, x, y, koko, nopeus):
        #Alusta parametrit
        self.x = x
        self.y = y
        self.koko = koko
        self.nopeus = nopeus

        #kuva
        self.ammus_kuva = pygame.image.load("Data/Spaceships bullets/Ammus.png").convert_alpha()
        self.ammus_kuva = pygame.transform.scale(self.ammus_kuva,(self.koko, self.koko))

        #ammuksen rect
        self.ammus_rect = pygame.Rect(self.x, self.y, self.koko, self.koko)

    #Päivittää ammuksen
    def päivitä(self, näyttö):
        self.y -= self.nopeus #liikuta ylöspäin
        self.ammus_rect.y = self.y

        self.piirrä(näyttö=näyttö) 

    #Piirtää ammuksen
    def piirrä(self, näyttö):
        näyttö.blit(self.ammus_kuva, (self.x, self.y))