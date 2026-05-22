import pygame

class VFX:

    def __init__(self, x, y, koko, frames, frame_viive):
        self.x = x
        self.y = y
        self.koko = koko
        self.frames = frames #montako framea
        self.frame_viive = frame_viive #kuinka nopeasti käy framet läpi

        self.tämänhetkinen_frame = 0
        self.viime_päivitys = pygame.time.get_ticks()
        self.valmis = False #onko animaatio valmis?

        self.vfx_rect = pygame.Rect(self.x, self.y, self.koko, self.koko)

        #kuvat listassa käydään läpi framen perusteella
        self.kuvat = [
            pygame.image.load("Data/VFX/spr_explosion_01.png").convert_alpha(),
            pygame.image.load("Data/VFX/spr_explosion_02.png").convert_alpha(),
            pygame.image.load("Data/VFX/spr_explosion_03.png").convert_alpha(),
            pygame.image.load("Data/VFX/spr_explosion_04.png").convert_alpha(),
            pygame.image.load("Data/VFX/spr_explosion_05.png").convert_alpha(),
            pygame.image.load("Data/VFX/spr_explosion_06.png").convert_alpha(),
            pygame.image.load("Data/VFX/spr_explosion_07.png").convert_alpha(),
            pygame.image.load("Data/VFX/spr_explosion_08.png").convert_alpha(),
        ]

        #muuta kuvien koko
        for i in range(len(self.kuvat)):
            self.kuvat[i] = pygame.transform.scale(self.kuvat[i], (self.koko, self.koko))


    def päivitä(self, näyttö):
        nykyinen_aika = pygame.time.get_ticks()

        if nykyinen_aika - self.viime_päivitys >= self.frame_viive: #kun frame viive mennyt
            self.tämänhetkinen_frame += 1   #siirry uuteen frameen
            self.viime_päivitys = nykyinen_aika #päivitä aika

            if self.tämänhetkinen_frame >= self.frames: #jos kaikki framet käyty
                self.valmis = True #Valmis
        
        self.piirrä(näyttö=näyttö)

    def piirrä(self, näyttö):
        try:
            näyttö.blit(self.kuvat[self.tämänhetkinen_frame], (self.x, self.y)) #piirtää kuvan tämän hetkisen framen pohjalta
        except IndexError:
            pass