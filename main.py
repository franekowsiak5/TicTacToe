import pygame
import sys
import random

pygame.init()
pygame.font.init()

width,height=800,500

wynik_font = pygame.font.SysFont("Arial", 20)
kolej_font = pygame.font.SysFont("Arial", 20)
font = pygame.font.SysFont('Arial', 32)

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("TicTacToe")
square_size = 100
xn = pygame.image.load("x.png")
xn = pygame.transform.scale(xn,(square_size,square_size))
x_z = pygame.image.load("x_z.png")
x_z = pygame.transform.scale(x_z,(square_size,square_size))
o = pygame.image.load("o.png")
o = pygame.transform.scale(o,(square_size,square_size))
o_z = pygame.image.load("o_z.png")
o_z = pygame.transform.scale(o_z,(square_size,square_size))

margin = 2

# plansza 3x3:
# 0 = puste
# 1 = kółko
# 2 = krzyżyk
# 3/4 = element wygrywającej kombinacji (podświetlenie)
lista = [0,0,0,0,0,0,0,0,0]

wynik=[0,0] #[0] = kolko, [1] = krzyzyk



class Button:
    def __init__(self,x,y,w,h,text):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.text = text

    def draw(self,screen):
        pygame.draw.rect(screen,(255,255,255),(self.x,self.y,self.w,self.h))
        text_surface = font.render(self.text, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=(self.x + self.w / 2, self.y + self.h / 2))
        screen.blit(text_surface, text_rect)
    
    def is_clicked(self,mouse_pos, function):
        if mouse_pos[0] >= self.x and mouse_pos[0] <= self.x + self.w:
            if mouse_pos[1] >= self.y and mouse_pos[1] <= self.y + self.h:
                function()

def get_square_pos(x,y):
    x_pos = (square_size + margin) * x +(width / 2 - ((square_size) * 3 + (margin * 2)) / 2)
    y_pos = (square_size + margin) * y +(height / 2 - ((square_size) * 3 + (margin * 2)) / 2)
    return (x_pos,y_pos)

def sprawdz():
    for y in range(3):
        for x in range(3):
            x_pos, y_pos = get_square_pos(x, y)
            if pygame.mouse.get_pos()[0] >=  x_pos and pygame.mouse.get_pos()[0] <= x_pos + square_size:
                if  pygame.mouse.get_pos()[1] >= y_pos and pygame.mouse.get_pos()[1] <= y_pos + square_size:
                    return x+(y*3)


# sprawdzanie warunków wygranej (8 możliwych kombinacji)      
def czy_wygrana():
    lista_wyg=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for i in lista_wyg:
        if lista[i[0]] == lista[i[1]] == lista[i[2]] and lista[i[0]] != 0:
            return [True, i, lista[i[0]]] #gra została wygrana, wygrywający zestaw, wygrywający symbol 1/2, czyli o/x
    return [False, None]

def reset():
    lista.clear()
    lista.extend([0,0,0,0,0,0,0,0,0])
    global win_condition
    win_condition = False
win_condition = False

kolej = random.choice([True, False]) #True -> kolko, False-> krzyzyk, #random.choice żeby losowac kolej na początku gry

if kolej:
    kolej_symbol = "o"
else:
    kolej_symbol = "x"
    
reset_button = Button(width/2 + 10,10,100,50,"Reset")


while True:
    for event in pygame.event.get() :
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                kwadrat_index = sprawdz()
                # ruch tylko jeśli pole jest wolne i nie ma wygranej
                if kwadrat_index != None and lista[kwadrat_index] == 0 and not win_condition:
                    if kolej :
                        lista[kwadrat_index] = 1
                    else:
                        lista[kwadrat_index] = 2

                    kolej = not kolej # zmiana tury

                    if kolej:
                        kolej_symbol = "o"
                    else:
                        kolej_symbol = "x"

                czy_wygrana_result = czy_wygrana()
                if czy_wygrana_result[0]:
                    #sprawdza kto wygrał i zmienia wynik
                    if czy_wygrana_result[2] == 1: #kolko
                        wynik[0] += 1
                        print(wynik[0])
                    elif czy_wygrana_result[2] == 2: #krzyzyk
                        wynik[1] += 1
                        print(wynik[1])

                    #sprawdza kto wygrał i zmienia kolor symbolu na planszy
                    for i in czy_wygrana_result[1]:
                        if lista[i] == 1: #kolko
                            lista[i] = 3
                        elif lista[i] == 2: #krzyzyk
                            lista[i] = 4


                    win_condition = True

                
                reset_button.is_clicked(pygame.mouse.get_pos(), reset)
                

    screen.fill((128,128,127))
    
    #wynik w UI
    pygame.draw.rect(screen,(255,255,255),(width/2 - 100,10,100,50))
    wynik_text_surf = wynik_font.render((f"o:{wynik[0]} x:{wynik[1]} "), True, (0,0,0))
    wynik_text_rect = wynik_text_surf.get_rect(center=(width/2 - 50,35))
    screen.blit(wynik_text_surf, wynik_text_rect)

    #kolej w UI
    pygame.draw.rect(screen,(255,255,255),(width/2 - 110,415,220,50))
    kolej_text_surf = kolej_font.render((f"kolej {kolej_symbol} "), True, (0,0,0))
    kolej_text_rect = kolej_text_surf.get_rect(center=(width/2,440))
    screen.blit(kolej_text_surf, kolej_text_rect)



    reset_button.draw(screen)
    for y in range(3):
        for x in range(3):
            x_pos, y_pos = get_square_pos(x, y)
            if lista[x+(y*3)] == 1:
                screen.blit(o,(x_pos,y_pos))
            elif lista[x+(y*3)] == 2:
                screen.blit(xn,(x_pos,y_pos))
            elif lista[x+(y*3)] == 3:
                screen.blit(o_z,(x_pos,y_pos))
            elif lista[x+(y*3)] == 4:
                screen.blit(x_z,(x_pos,y_pos))
            else:
                pygame.draw.rect(screen,(255,255,255),(x_pos,y_pos,square_size,square_size))




    pygame.display.flip()
