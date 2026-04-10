import pygame
import sys

pygame.init()

width,height=500,500

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Triple T")

xn = pygame.image.load("x.png")
xn = pygame.transform.scale(xn,(100,100))
x_z = pygame.image.load("x_z.png")
x_z = pygame.transform.scale(x_z,(100,100))
o = pygame.image.load("o.png")
o = pygame.transform.scale(o,(100,100))
o_z = pygame.image.load("o_z.png")
o_z = pygame.transform.scale(o_z,(100,100))

margin = 10

lista = [0,0,0,0,0,0,0,0,0] #1-kolko, 2-krzyzyk

def sprawdz():
    for y in range(3):
        for x in range(3):
            if pygame.mouse.get_pos()[0] >=  (margin * x + (x * 100)+85) and pygame.mouse.get_pos()[0] <= (margin * x + (x * 100) + 85 + 100):
                if  pygame.mouse.get_pos()[1] >= (margin * y + (y * 100)+85) and pygame.mouse.get_pos()[1] <= (margin * y + (y * 100) + 85 + 100):
                    return x+(y*3)
                
def czy_wygrana():
    lista_wyg=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for i in lista_wyg:
        if lista[i[0]] == lista[i[1]] == lista[i[2]] and lista[i[0]] != 0:
            if lista[i[0]] == 1:
                wygrany = "o"
            else:
                wygrany = "x"
            print(f"wygrana dla {wygrany}")
            return True
    return False

kolej = True #True -> kolko, False-> krzyzyk
while True:
    for event in pygame.event.get() :
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                print(pygame.mouse.get_pos())
                kwadrat_index = sprawdz()
                if kwadrat_index != None and lista[kwadrat_index] == 0 :
                    if kolej :
                        lista[kwadrat_index] = 1
                    else:
                        lista[kwadrat_index] = 2
                if czy_wygrana():
                    lista = [0,0,0,0,0,0,0,0,0] #1-kolko, 2-krzyzyk

                kolej = not kolej
                



    screen.fill((128,128,127))


    for y in range(3):
        for x in range(3):
            if lista[x+(y*3)] == 1:
                screen.blit(o,((margin * x + (x * 100)+85),(margin * y + (y * 100)+85)))
            elif lista[x+(y*3)] == 2:
                screen.blit(xn,((margin * x + (x * 100)+85),(margin * y + (y * 100)+85)))
            else:
                pygame.draw.rect(screen,(255,255,255),((margin * x + (x * 100)+85),(margin * y + (y * 100)+85),100,100))




    pygame.display.flip()
