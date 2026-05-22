import pygame
from scripts.Ammus import Ammus
from scripts.VFX import VFX

class Pelaaja:

    def __init__(self, x, y, koko, nopeus, peli):
        #Alusta parametrit
        self.x = x
        self.y = y
        self.koko = koko
        self.nopeus = nopeus

        #Pelaaja kuva muuta oikeaan kokoon
        self.pelaaja_kuva = pygame.image.load("Data/Spaceships/Pelaaja.png").convert_alpha()
        self.pelaaja_kuva = pygame.transform.scale(self.pelaaja_kuva,(self.koko, self.koko))
        self.pelaaja_kuva = pygame.transform.rotate(self.pelaaja_kuva, 180) #flippaa pelaaja näyttää fiksummalta

        #Pelaajan rect
        self.pelaaja_rect = pygame.Rect(self.x, self.y, self.koko, self.koko)

        #Ammus
        self.cooldown = 500 #millisekunteja
        self.viimeinen_aika = pygame.time.get_ticks()
        self.ammus_lista = []

        #Viittaus peliin
        self.peli = peli

        #VFX
        self.räjähdykset = []

    #Päivittää pelaajaa esimerkiksi sijainnin ja käsittelee liikkumista
    def päivitä(self, näyttö):

        #Kaikki liikkuminen tähän
        näppäimet = pygame.key.get_pressed()

        if näppäimet[pygame.K_LEFT]: #Liiku Vasemmalle
            self.x -= self.nopeus
        if näppäimet[pygame.K_RIGHT]: #Liiku Oikealle
            self.x += self.nopeus

        #Ampuminen

        for ammus in self.ammus_lista[:]:
            ammus.päivitä(näyttö=näyttö)

            #poista ammus jos menee näytöltä pois
            if ammus.y < 0:
                self.ammus_lista.remove(ammus)
                continue
            
            #Poista vihollinen jos luoti osuu
            for vihollinen in self.peli.viholliset[:]:
                if ammus.ammus_rect.colliderect(vihollinen.vihollinen_rect):
                    self.peli.viholliset.remove(vihollinen)
                    räjähdys = (VFX(vihollinen.vihollinen_rect.x, vihollinen.vihollinen_rect.y, 100, 8, 50)) #Luo räjähdys VFX
                    self.räjähdykset.append(räjähdys) #lisää listaan
                    self.ammus_lista.remove(ammus)
                    self.peli.lisääpiste(1) #Lisää pisteet määrää voi muokata
                    print("Vihollinen tuhottu!")
                    break
        
        #Jos VFX valmis poista se listasta ja päivitä
        for räjähdys in self.räjähdykset[:]:
            räjähdys.päivitä(näyttö)
            if räjähdys.valmis:
                self.räjähdykset.remove(räjähdys)

        if näppäimet[pygame.K_SPACE]:
            self.ammu()

        #Rajoita pelaajan liikkuvuus eivoi poistua näytöltä
        self.näytön_leveys = näyttö.get_width()

        if self.x <= 0:
            self.x = 0
        if self.x > self.näytön_leveys - self.koko:
            self.x = self.näytön_leveys - self.koko


        self.piirrä(näyttö=näyttö)


    #Piirtää pelaajan
    def piirrä(self, näyttö):
        näyttö.blit(self.pelaaja_kuva, (self.x, self.y))
    

    #Ammu funktio käsittelee cooldownin ja luodin ampumisen
    def ammu(self):
        self.nykyinen_aika = pygame.time.get_ticks() #ota tämänhetkinen aika

        #Ammu jos cooldown mennyt
        if self.nykyinen_aika - self.viimeinen_aika >= self.cooldown:
            #Luo ammus
            uusi_ammus = Ammus(self.x + 20, self.y, 15, 10)
            self.ammus_lista.append(uusi_ammus)
            print("Ammu!!!")
        
            self.viimeinen_aika = self.nykyinen_aika