from tkinter import *
import os

Fen = Tk()
Fen.title("Calculatrice")
Fen.minsize(236, 260)
Fen.maxsize(236, 260)
Fen.config(bg = '#F1DCCA')
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'datas')
Fen.iconbitmap(os.path.join(DATA_DIR, 'calc.ico'))

#__________________________________________________________
# Définitions et initialisations :

def process():
    global part_av, resultat, egality
    if egality == 1:
        Afficheur.delete(0, END)
        egality = 0

    if resultat == None:
        part_av = Afficheur.get()
        opérateur()

    elif part_av != '':
        for car in Afficheur.get():
            if car == '.' or car == ',':
                part_av = float(Afficheur.get())
                break
        opérateur()
    Afficheur.delete(0, END)

def plus():
    global opé
    process()
    opé = 1
    
def moins():
    global opé
    process()
    opé = 2

def mult():
    global opé
    process()
    opé = 3

def div():
    global opé
    process()
    opé = 4

def opérateur():
    global part_av, resultat
    
    if opé == 0:
        try :
            resultat = int(part_av)
        except:
            resultat = float(part_av)
    
    elif opé == 1:
        try :
            resultat += int(part_av)
        except:
            resultat += float(part_av)

    elif opé == 2:
        try :
            resultat -= int(part_av)
        except:
            resultat -= float(part_av)

    elif opé == 3:
        try :
            resultat *= int(part_av)
        except:
            resultat *= float(part_av)

    elif opé == 4:
        try :
            resultat /= int(part_av)
        except:
            resultat /= float(part_av)
        
    if len(str(resultat)) > 8:
        resultat = round(resultat, 3)
    part_av = ''

def egal():
    global resultat, opé, part_av, egality
    if egality == 1:
        None
    else:
        opérateur()
        Afficheur.delete(0, END)
        Afficheur.insert(0, resultat)
        opé = 0
        egality = 1
        
def retour():
    global part_av
    nouv = ''
    aff_taille = len(Afficheur.get())

    try: 
        cond = int(Afficheur.get()) != resultat
    except:
        cond = float(Afficheur.get()) != resultat

    if (cond):
        Afficheur.delete(aff_taille - 1, END)
        for i in range(aff_taille - 1):
            nouv += part_av[i]
    part_av = nouv

def reset():
    global opé, part_av, resultat, egality
    opé = 0
    part_av = ''
    resultat = None
    egality = 0
    Afficheur.delete(0, END)

def carré():
    global part_av
    try:
        part_av = int(Afficheur.get()) ** 2
    except:
        part_av = float(Afficheur.get()) ** 2
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)

#__________________________________________________________
# Mise en plan :

Label_Afficheur = LabelFrame(Fen, border = 4, bg = '#8B5E34', height = 4, width = 30)
Label_Afficheur.pack(pady = 5)

Label_Touches_h = Label(Fen, bg = '#F1DCCA', height = 17, width = 30)
Label_Touches_h.pack()

Label_Touches_b = Label(Fen, bg = '#F1DCCA', height = 17, width = 30)
Label_Touches_b.pack()

Afficheur = Entry(Label_Afficheur, font = ('Aero Matics', 14))
Afficheur.pack()

#__________________________________________________________
# Boutons gauches :

Part_gauche = Label(Label_Touches_h, bg = 'grey')
Part_gauche.grid(row = 0, column = 0)

Bouton_reset = Button(Part_gauche, text = 'CE', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = reset)
Bouton_reset.grid(row=0)

def b7 ():
    global part_av
    part_av = (str(part_av) + '7')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_7 = Button(Part_gauche, text = '7', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b7)
Bouton_7.grid(row = 1)

def b4 ():
    global part_av
    part_av = (str(part_av) + '4')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_4 = Button(Part_gauche, text = '4', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b4)
Bouton_4.grid(row = 2)

def b1 ():
    global part_av
    part_av = (str(part_av) + '1')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_1 = Button(Part_gauche, text = '1', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b1)
Bouton_1.grid(row = 3)

#__________________________________________________________
# Boutons milieux gauches:

Part_milieu_g = Label(Label_Touches_h, bg = 'grey')
Part_milieu_g.grid(row = 0, column = 1)

Bouton_retour = Button(Part_milieu_g, text = 'back', bg = '#BC8A5F', font = ("Aero Matics", 15), width = 4, command = retour)
Bouton_retour.grid(row = 0)

def b8 ():
    global part_av
    part_av = str(part_av) + '8'
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_8 = Button(Part_milieu_g, text = '8', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b8)
Bouton_8.grid(row = 1)

def b5 ():
    global part_av
    part_av = (str(part_av) + '5')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_5 = Button(Part_milieu_g, text = '5', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b5)
Bouton_5.grid(row = 2)

def b2 ():
    global part_av
    part_av = (str(part_av) + '2')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_2 = Button(Part_milieu_g, text = '2', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b2)
Bouton_2.grid(row = 3)

#__________________________________________________________
# Boutons milieux droits :

Part_milieu_d = Label(Label_Touches_h, bg = 'grey')
Part_milieu_d.grid(row = 0, column = 2)

Bouton_carré = Button(Part_milieu_d, text = 'x²', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = carré)
Bouton_carré.grid(row = 0)

def b9 ():
    global part_av
    part_av = (str(part_av) + '9')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_9 = Button(Part_milieu_d, text = '9', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b9)
Bouton_9.grid(row = 1)

def b6 ():
    global part_av
    part_av = (str(part_av) + '6')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_6 = Button(Part_milieu_d, text = '6', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b6)
Bouton_6.grid(row = 2)

def b3 ():
    global part_av
    part_av = (str(part_av)+'3')
    Afficheur.delete(0,END)
    Afficheur.insert(0,part_av)
Bouton_3 = Button(Part_milieu_d, text = '3', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = b3)
Bouton_3.grid(row = 3)

#__________________________________________________________
# Boutons droits :

Part_droite = Label(Label_Touches_h, bg = 'grey')
Part_droite.grid(row = 0,column = 3)

Bouton_div = Button(Part_droite, text = '/', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = div)
Bouton_div.grid(row = 0)

Bouton_mult = Button(Part_droite, text = 'x', bg = '#BC8A5F', font = ("Aero Matics", 15), width = 4, command = mult)
Bouton_mult.grid(row = 1)

Bouton_moins = Button(Part_droite, text = '-', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = moins)
Bouton_moins.grid(row = 2)

Bouton_plus = Button(Part_droite, text = '+', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = plus)
Bouton_plus.grid(row = 3)

#__________________________________________________________
# Boutons bas :

Part_bas = Label(Label_Touches_b, bg = 'grey')
Part_bas.grid(row = 1)

droite = Label(Part_bas, bg = 'grey')
droite.grid(row = 0,column = 0)

milieu = Label(Part_bas, bg = 'grey')
milieu.grid(row = 0,column = 1)

gauche = Label(Part_bas, bg = 'grey')
gauche.grid(row = 0,column = 2)

def b0 ():
    global part_av
    part_av = (str(part_av) + '0')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_0 = Button(droite, text = '0', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 9, command = b0)
Bouton_0.grid()

def virg ():
    global part_av
    part_av = (str(part_av) + '.')
    Afficheur.delete(0, END)
    Afficheur.insert(0, part_av)
Bouton_virg = Button(milieu, text = '.', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = virg)
Bouton_virg.grid()

Bouton_egal = Button(gauche, text = '=', bg = '#BC8A5F', font = ('Aero Matics', 15), width = 4, command = egal)
Bouton_egal.grid()

reset()
Fen.mainloop()