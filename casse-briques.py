import random as r,sys as s, pygame as p, pygame.freetype as f , math as m

p.init()# init pygame

#pour texte
f.init()
myfont=f.SysFont(None, 20)

#taille fenétre
width ,height = 800, 600
screen = p.display.set_mode((width ,height))
p.display.set_caption("Casse-Briques")

clock = p.time.Clock() #limite nb image/s

BLANC = (255,255,255)
NOIR =(0,0,0)

RAYON_BALLE = 10
XMIN, YMIN = 0,0
XMAX , YMAX =  width ,height


class Balle:
    def vitesse_par_angle(self,angle):
        self.vx = self.vitesse *m.cos(m.radians(angle))
        self.vy = self.vitesse *m.sin(m.radians(angle))

    def __init__(self):
        self.x , self.y = (400,400)
        self.vitesse = 5 #vitesse initiale
        self.vitesse_par_angle(60) #vecteur vitesse
        self.sur_raquette = True

    def afficher(self):
        p.draw.rect(screen, BLANC , (int(self.x-RAYON_BALLE),int(self.y-RAYON_BALLE), 2* RAYON_BALLE,2*RAYON_BALLE),0)


    def deplacer(self, raquette):
        if self.sur_raquette:
            self.y = raquette.y - 2*RAYON_BALLE
            self.x = raquette.x

        else:
            self.x += self.vx
            self.y += self.vy

            if raquette.collision_balle(self) and self.vy > 0:
                self.rebond_raquette(raquette)

            if self.x + RAYON_BALLE > XMAX:
                self.vx = - self.vx
            if self.x - RAYON_BALLE < XMIN:
                self.vx = - self.vx
            if self.y + RAYON_BALLE > YMAX:
                self.vy = - self.vy
            if self.y - RAYON_BALLE < YMIN:
                self.vy = - self.vy


    def rebond_raquette(self,raquette):
        diff = raquette.x - self.x
        longueur_totale = raquette.longueur/2 + RAYON_BALLE
        angle =-( 90 + 80 * diff/ longueur_totale)
        self.vitesse_par_angle(angle)





class Raquette:
    def __init__(self):
        self.x = (XMIN+XMAX) / 2
        self.y = YMAX - RAYON_BALLE
        self.longueur = 10 * RAYON_BALLE

    def afficher(self):
        p.draw.rect(screen, BLANC , (int(self.x-self.longueur/2), int(self.y-RAYON_BALLE),self.longueur, 2* RAYON_BALLE), 0)

    def deplacer(self, x_souris):
        if x_souris - self.longueur/2 < XMIN:
            self.x = XMIN + self.longueur/2
        elif x_souris + self.longueur/2 > XMAX:
            self.x = XMAX - self.longueur/2
        else:
            self.x = x_souris

    def collision_balle(self , balle):
        vertical = abs(self.y - balle.y) < 2* RAYON_BALLE
        horizontal = abs(self.x - balle.x) < self.longueur/2 + RAYON_BALLE
        return vertical and horizontal


class Jeu:
    def __init__(self):
        self.balle = Balle()
        self.raquette = Raquette()

    def gestion_evenements(self):
        #gestion des événements
        for event in p.event.get():
            if event.type == p.QUIT: s.exit()#pour quitter
            elif event.type == p.MOUSEBUTTONDOWN:#au clic
                if event.button == 1: #bouton gauche
                    if self.balle.sur_raquette:
                        self.balle.sur_raquette= False
                        self.balle.vitesse_par_angle(60)

    def mise_a_jour(self):
        x_souris , y_souris = p.mouse.get_pos()
        self.balle.deplacer(self.raquette)
        self.raquette.deplacer(x_souris)

    def affichage(self):
        screen.fill(NOIR) #efface l'écran
        self.balle.afficher()
        self.raquette.afficher()




jeu = Jeu()

while True:
    jeu.gestion_evenements()
    jeu.mise_a_jour()
    jeu.affichage()

    p.display.flip()# envoi image à carte graphique
    clock.tick(60)# attend pour avoir 60 images/s

