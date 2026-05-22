import pygame

#Helposti uudelleen käytettävä nappi
class Nappi():

    def __init__(self, x, y, leveys, korkeus, text, väri, hover_väri, font):
        self.nappi_rect = pygame.Rect(x, y, leveys, korkeus)
        self.text = text
        self.väri = väri
        self.hover_väri = hover_väri
        self.font = font

    
    def piirrä(self, näyttö):
        hiiren_paikka = pygame.mouse.get_pos() # ota hiiren sijainti
        tämänhetkinen_väri = self.hover_väri if self.nappi_rect.collidepoint(hiiren_paikka) else self.väri #onko perus väri vai hover?
        pygame.draw.rect(näyttö, tämänhetkinen_väri, self.nappi_rect) #piirrä

        tekstin_pinta = self.font.render(self.text, True, (0, 0, 0)) # Teksti
        näyttö.blit(tekstin_pinta, (self.nappi_rect.x + 20, self.nappi_rect.y + 10)) #teksti näytöllä

    def klikattu(self, event):
        #Tarkista onko eventti täsmälleen tämä jotta pause ja restart toimii
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.nappi_rect.collidepoint(event.pos):
                return True
        return False