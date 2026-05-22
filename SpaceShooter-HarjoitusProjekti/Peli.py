#Lisää Moduulit
import pygame
import random

from scripts.Nappi import Nappi
from scripts.Pelaaja import Pelaaja
from scripts.Vihollinen import Vihollinen

class Peli:
    #Alustaa kaiken
    def __init__(self):
        #Luo näytön
        pygame.init()
        self.leveys, self.korkeus = 640, 720
        self.näyttö = pygame.display.set_mode((self.leveys, self.korkeus))
        pygame.display.set_caption("SpaceShooter")

        #Aika
        self.kello = pygame.time.Clock() #FPS
        self.päällä = True
        self.pelin_alku_aika = pygame.time.get_ticks()

        #kuvat
        self.taustakuva = pygame.image.load("Data/Backgrounds/Taustakuva.png")
        self.taustakuva = pygame.transform.scale(self.taustakuva, (self.leveys, self.korkeus))

        #Pelaaja
        self.pelaaja = Pelaaja(300, 600, 50, 10, self)

        #Vihollinen
        self.viholliset = []
        self.vihollinen_cooldown = 1000
        self.viimeinen_vihollinen = pygame.time.get_ticks()
        self.spawnatut_viholliset = 0 # kuinka monta vihollista on tehty

        #Pisteet
        self.pisteet = 0

        #Teksti
        self.text_font = pygame.font.SysFont("Arial", 30, bold=True)
        self.nappi_font = pygame.font.SysFont("Arial", 30, bold=True)

        #Napit
        self.pelaa_uudelleen_nappi = Nappi(220, 300, 220, 60, "  Uusi Peli?", (255, 255, 255), (211, 211, 211), self.nappi_font) #Teksti väri

        #Pelitila esim peli, voitto, häviö mahdollisesti main menu
        self.tila = "peli"

    #lisää piste funktio simppeli mutta helppo käyttää muissa scripteissä
    def lisääpiste(self, määrä):
        self.pisteet += määrä
        print(self.pisteet)


    #Tekstin lisäys
    def piirrä_teksti(self, text, font, text_color, x, y):
        kuva = font.render(text, True, text_color)
        self.näyttö.blit(kuva, (x, y))

    #Luo vihollisia sen verran kun määrä on ja odottaa 100 millisekuntia kunnes spawnaa uuden määrittää randonm x akselin
    def luo_viholliset(self, määrä):
        nykyinen_aika = pygame.time.get_ticks()

        if self.spawnatut_viholliset < määrä:

            if nykyinen_aika - self.viimeinen_vihollinen >= self.vihollinen_cooldown: #tarkista että cooldown on mennyt
                uusi = Vihollinen(random.randint(0, self.leveys - 30), -100, 50, 3) #Luo vihollinen
                self.viholliset.append(uusi) #lisää vihollinen listaan
                
                self.spawnatut_viholliset += 1
                self.viimeinen_vihollinen = nykyinen_aika
    
    #Voittaminen
    def voitto(self):
        self.tila = "voitto"

    #Häviäminen
    def häviö(self):
        self.tila = "häviö"
    
    #Käsittelee uuden pelin aloittamisen
    def pelaa_uudelleen(self):
        self.resetoi_peli()
    
    # mitä tapahtuu kun peli resettaa
    def resetoi_peli(self):
        self.tila = "peli" #menee pelitilaan
        self.pisteet = 0 #pisteet nollille
        self.viholliset = [] #tyhjätään vihollislista varmasti
        self.spawnatut_viholliset = 0 #vihollis laskuri myös
        self.viimeinen_vihollinen = pygame.time.get_ticks() #otetaan aika uudelleen
        self.pelin_alku_aika = pygame.time.get_ticks() #resetataan aika
        self.pelaaja = Pelaaja(300, 600, 50, 10, self) # asetetaan pelaaja uudelleen
        


    #Main looppi
    def main(self):
        while self.päällä:
            #Käsittelee pelin sulkemisen
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                
                # tarkistaa tilan jos on voitto ja häviö pelaa uudelleen nappi toimii
                if self.tila in ("voitto", "häviö"):
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if self.pelaa_uudelleen_nappi.klikattu(event):
                            self.pelaa_uudelleen()
                            

            #Jos on peli tilassa    
            if self.tila == "peli":
                self.näyttö.fill("blue")   #Lisää näytölle väri
                self.näyttö.blit(self.taustakuva, (0, 0))

                #Renderöi peli tähän

                #Käy läpi kaikki viholliset ja renderaa hoida myös luominen
                self.luo_viholliset(20)

                for vihollinen in self.viholliset:
                    vihollinen.päivitä(näyttö=self.näyttö)

                    # Jos menee yli näytön häviää pelin
                    if vihollinen.y > self.leveys + 100:
                        self.häviö()
                
                #Pelin voittaminen
                if pygame.time.get_ticks() - self.pelin_alku_aika > 1500:
                    if self.viholliset == []:
                        self.voitto()

                #Teksti
                self.piirrä_teksti(f"Pisteet: {self.pisteet}", self.text_font, (255, 255, 255), 10, 10)

                #Pelaaja lisäys
                self.pelaaja.päivitä(näyttö=self.näyttö)
    
                pygame.display.flip()

                self.kello.tick(60)

            #jos on voitto tilassa
            elif self.tila == "voitto":
                self.näyttö.blit(self.taustakuva, (0, 0))
                self.piirrä_teksti("Voitit pelin!", self.text_font, (0,255,0), 250, 200)
                self.piirrä_teksti(f"Pisteet: {self.pisteet}", self.text_font, (255, 255, 255), 250, 250)
                self.pelaa_uudelleen_nappi.piirrä(self.näyttö)
                pygame.display.update()
                continue
            
            #Jos on häviö tilassa
            elif self.tila == "häviö":
                self.näyttö.blit(self.taustakuva, (0, 0))
                self.piirrä_teksti("Hävisit pelin!", self.text_font, (255,0,0), 240, 200)
                self.piirrä_teksti(f"Pisteet: {self.pisteet}", self.text_font, (255, 255, 255), 260, 250)
                self.pelaa_uudelleen_nappi.piirrä(self.näyttö)
                pygame.display.update()
                continue
            
            else:
                raise ValueError("Tilaa ei löydetty")
        
        pygame.quit

#Aloita peli
peli = Peli()
peli.main()