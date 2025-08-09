import pygame
from menu import mostrar_menu
from joguinho import jogo
#
pygame.init()

if mostrar_menu():  # abre o menu e espera o jogador clicar "Jogar"
    jogo()  # executa o jogo após sair do menu

pygame.quit()  # só fecha Pygame depois do jogo acabar
