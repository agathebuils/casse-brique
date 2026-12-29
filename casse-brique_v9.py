import random as r,sys as s, pygame as p, pygame.freetype as f , math as m

# à faire:
""" - afficher nombre de vie (fait)
    - faire la page game over (fait)
    - faire écran d'acceuil 
    - faire théme couleurs (abandonner)
    - faire jeux à deux (abandonner)
    - ajouter bonus + niveaux (fait)
   """


p.init()# init pygame

#pour texte
f.init()
myfont=f.SysFont(None, 20)
myBigFont=f.SysFont(None, 40)

#taille fenétre
width ,height = 800, 550
screen = p.display.set_mode((width ,height))
p.display.set_caption("Casse-Briques")

clock = p.time.Clock() #limite nb image/s

BLANC = (255,255,255)
NOIR =(0,0,0)
FOND = (37, 253, 233)
RAYON_BALLE = 10
XMIN, YMIN = 0,50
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
        p.draw.circle(screen, BLANC, (int(self.x), int(self.y)), RAYON_BALLE)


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
                jeu.vie -= 1
                self.sur_raquette = True
            if self.y - RAYON_BALLE < YMIN:
                self.vy = - self.vy


    def rebond_raquette(self,raquette):
        diff = raquette.x - self.x
        longueur_totale = raquette.longueur/2 + RAYON_BALLE
        angle =-( 90 + 80 * diff/ longueur_totale)
        self.vitesse_par_angle(angle)




class Couleur :
    def __init__(self) -> None:
        self.c_rose =["rose","Cerise","fushia","Héliotrope","Magenta"] #l'indice + 1 correspond au nombre de vie de la brique
        self.c_bonus = ["rouge" # ralenti la balle
                        ,"vert" # donne 1 vie supplémentaire
                        , "orange" # accelere la balle
                        ,"Aigue-marine" # donne 30 points
                        ]

    def c_aleatoire(self):
        """défini aléatoirement la couleur de la brique avec une chance sur 4 d'avoir une brique avec bonus"""
        return r.choice(self.c_rose + self.c_rose + self.c_rose + self.c_bonus)

    def ref_couleur(self,c):
        """renvoi le code rgb de la couleur"""
        # https://www.toutes-les-couleurs.com/code-couleur-rvb.php : lien du site   avec code couleurs
        self.couleurs= {"rose":(253, 108, 158),"Cerise":(222, 49, 99),"fushia":(253, 63, 146),"Héliotrope":(223, 115, 255),"Magenta":(255, 0, 255), "rouge": (255, 0, 0) ,"vert":(159, 232, 85),"orange":(237, 127, 16),"Aigue-marine":(121, 248, 248)}
        return self.couleurs[c]


    def nb_vie(self,c:str) :
        """renvoi le nombre de vie par rapport à la couleur """
        if c == "rose":
            return 1
        elif c == "Cerise":
            return 2
        elif c == "fushia":
            return 3
        elif c == "Héliotrope":
            return 4
        elif c == "Magenta":
            return 5
        else:
            return 1

    def bonus(self, c):
        """gere les bonus """
        if c == "rouge":
            balle.vitesse -= 1 # ralenti la balle
        if c == "vert":
            jeu.vie += 1   # donne 1 vie supplémentaire
        if c == "orange" :
            balle.vitesse += 1  # accelere la balle
        if c == "Aigue-marine":
            jeu.score += 30 # donne 30 points
        
    


class Raquette:
    def __init__(self):
        self.x = (XMIN+XMAX) / 2
        self.y = YMAX - RAYON_BALLE
        self.longueur = 10 * RAYON_BALLE

    def afficher(self):
        """affiche la raquette"""
        p.draw.rect(screen, BLANC , (int(self.x-self.longueur/2), int(self.y-RAYON_BALLE),self.longueur, 2* RAYON_BALLE), 0)

    def deplacer(self, x_souris):
        if x_souris - self.longueur/2 < XMIN:
            self.x = XMIN + self.longueur/2
        elif x_souris + self.longueur/2 > XMAX:
            self.x = XMAX - self.longueur/2
        else:
            self.x = x_souris

    def collision_balle(self , balle):
        """tst si la balle touche la raquette"""
        vertical = abs(self.y - balle.y) < 2* RAYON_BALLE
        horizontal = abs(self.x - balle.x) < self.longueur/2 + RAYON_BALLE
        return vertical and horizontal




class Brique:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.longueur = 5 * RAYON_BALLE
        self.largeur = 3 * RAYON_BALLE
        self.nom_couleur = couleur.c_aleatoire()
        self.couleur = couleur.ref_couleur(self.nom_couleur)
        self.vie = couleur.nb_vie(self.nom_couleur)

    def en_vie(self):
        return self.vie > 0

    def afficher(self):
        """affiche la brique"""
        p.draw.rect(screen,self.couleur,(int(self.x - self.longueur/2),int(self.y - self.largeur/ 2), self.longueur -1, self.largeur-1))
        p.draw.rect(screen,NOIR,(int(self.x - self.longueur/2),int(self.y - self.largeur/ 2), self.longueur , self.largeur),1)
        



    def collision_balle(self, balle):
        """test si la balle touche la brique est enléve une vie à la brique"""
        # on suppose que largeur<longueur
        marge = self.largeur/2 + RAYON_BALLE
        dy = balle.y - self.y
        touche = False
        if balle.x >= self.x: # on regarde a droite
            dx = balle.x - (self.x + self.longueur/2 - self.largeur/2)
            if abs(dy) <= marge and dx <= marge: # on touche
                touche = True
                if dx <= abs(dy):
                    balle.vy = -balle.vy
                else: # a droite
                    balle.vx = -balle.vx
        else: # on regarde a gauche
            dx = balle.x - (self.x - self.longueur/2 + self.largeur/2)
            if abs(dy) <= marge and -dx <= marge: # on touche
                touche = True
                if -dx <= abs(dy):
                    balle.vy = -balle.vy
                else: # a gauche
                    balle.vx = -balle.vx
        if touche:
            couleur.bonus(self.nom_couleur)
            jeu.score += 10
            self.vie -= 1
            self.nom_couleur = couleur.c_rose[self.vie -1]
            self.couleur = couleur.ref_couleur(self.nom_couleur)
        return touche  


class Game_over:
    def __init__(self):
        self.score = jeu.score
        self.go = False

    def affichage (self):
        """affiche l'écran game over """
        screen.fill(NOIR)

        textego, rect = myBigFont.render("GAME OVER", BLANC,1) 
        rect.center = (width//2,height //2- 60)
        screen.blit(textego, rect)

        texte, rect = myfont.render(f"Score : {jeu.score}", BLANC,1) 
        rect.center = (width//2,height//2)
        screen.blit(texte, rect)

    def gestion_evenements_go(self):
        #gestion des événements
        for event in p.event.get():
            print(p.KEYUP)
            if event.type == p.QUIT: s.exit()#pour quitter
            elif event.type == p.KEYUP:#pour une touche appuyée
                self.restart()

    def restart(self):
        global jeu
        jeu = Jeu()
        gameover.go = False



class Jeu:
    def liste_briques (self):
        """crée une liste qui corespond à toutes les briques"""
        self.briques = []
        longueur = 5 * RAYON_BALLE
        hauteur= 3 * RAYON_BALLE
        rang = int(XMAX / ( 5 * RAYON_BALLE)) +1
        for y in range(8):
            for x in range(rang):
                self.briques.append(Brique(x*longueur+(y%2)*5, y * hauteur + 50))


    def __init__(self):
        self.score = 0
        self.vie = 2
        self.balle = Balle()
        self.raquette = Raquette()
        self.liste_briques()

    def gestion_evenements(self):
        if self.vie <= 0: # si on as plus de vie , on fait game over
            gameover.go = True

        if self.briques == []: # si il n'y as plus de brique , on remet toutes les briques 
            self.liste_briques()
    
        #gestion des événements
        for event in p.event.get():
            if event.type == p.QUIT: s.exit()#pour quitter
            elif event.type == p.MOUSEBUTTONDOWN:#au clic
                if event.button == 1: #bouton gauche
                    if self.balle.sur_raquette:
                        self.balle.sur_raquette= False
                        self.balle.vitesse_par_angle(-60)

    def mise_a_jour(self):
        x_souris , y_souris = p.mouse.get_pos()
        self.balle.deplacer(self.raquette)

        for brique in self.briques:
            casse = 0
            if brique.en_vie() and casse ==0:# pour pas casser plusieurs briques à la fois
                        brique.collision_balle(self.balle)
                        casse = 1

        self.raquette.deplacer(x_souris)

    def afficher_score(self):
        """affiche le score sur le coté droit de l'écran"""
        texte, rect = myfont.render(f"Score : {self.score}", NOIR,1) 
        rect.topright = (width-20 ,10)
        screen.blit(texte, rect)


    def afficher_vie (self):
        """affiche le nombre de vie restante sur le coté gauche de l'écran"""
        texte ,rect= myfont.render(f"vie: {self.vie}", NOIR,1)
        rect.topleft= (20 ,10)
        screen.blit(texte,rect)

    def affichage(self):
        screen.fill( (FOND))#efface l'écran
        p.draw.rect(screen, BLANC, (0, 0, width, 50))
        self.balle.afficher()
        self.raquette.afficher()
        self.afficher_score()
        self.afficher_vie()
        for element in self.briques:
            if element.en_vie():
                    element.afficher()




#############################################################################################################
#                                                CORP DU JEU                                                #     
#############################################################################################################
couleur = Couleur() 
jeu = Jeu()
gameover = Game_over()
balle = Balle()

while True:
    if gameover.go == False:
        jeu.gestion_evenements()
        jeu.mise_a_jour()
        jeu.affichage()
    if gameover.go == True:
        gameover.affichage()
        gameover.gestion_evenements_go()

    p.display.flip()# envoi image à carte graphique
    clock.tick(60)# attend pour avoir 60 images/s
