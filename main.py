import pygame
import random
import os

pygame.init()
largura, altura = 600, 400
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jogo da Cobrinha")

fonte = pygame.font.SysFont("arial", 28, True)
fonte_pequena = pygame.font.SysFont("arial", 18)
som_comida = pygame.mixer.Sound(os.path.join(pygame.__path__[0], 'examples', 'data', 'car_door.wav'))

def desenhar_fundo():
    for y in range(0, altura, 10):
        cor = (0, 30 + y // 4, 0)
        pygame.draw.rect(tela, cor, (0, y, largura, 10))

def desenhar_cobra(cobra):
    for i, parte in enumerate(cobra):
        cor = (0, 255 - i*5, 0)
        pygame.draw.rect(tela, cor, (*parte, 10, 10))

def desenhar_comida(pos, especial=False):
    cor = (255, 215, 0) if especial else (255, 0, 0)
    pygame.draw.rect(tela, cor, (*pos, 10, 10))

def desenhar_obstaculos(obstaculos):
    for obs in obstaculos:
        pygame.draw.rect(tela, (128, 128, 128), (*obs, 10, 10))

def desenhar_pontuacao(pontos, recorde):
    texto = fonte_pequena.render(f"Pontos: {pontos}  Recorde: {recorde}", True, (255,255,255))
    tela.blit(texto, (10, 10))

def tela_inicio():
    tela.fill((0, 100, 0))
    texto = fonte.render("Jogo da Cobrinha", True, (255,255,255))
    tela.blit(texto, (largura//2 - texto.get_width()//2, altura//2 - 60))
    texto2 = fonte_pequena.render("Pressione qualquer tecla para começar", True, (255,255,255))
    tela.blit(texto2, (largura//2 - texto2.get_width()//2, altura//2))
    pygame.display.update()
    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                esperando = False

def tela_fim(pontos):
    tela.fill((0, 0, 0))
    texto = fonte.render("Game Over!", True, (255,0,0))
    tela.blit(texto, (largura//2 - texto.get_width()//2, altura//2 - 60))
    texto2 = fonte_pequena.render(f"Sua pontuação: {pontos}", True, (255,255,255))
    tela.blit(texto2, (largura//2 - texto2.get_width()//2, altura//2))
    texto3 = fonte_pequena.render("Pressione R para reiniciar ou ESC para sair", True, (255,255,255))
    tela.blit(texto3, (largura//2 - texto3.get_width()//2, altura//2 + 40))
    pygame.display.update()
    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    esperando = False
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()

def gerar_obstaculos(qtd, cobra, comida):
    obstaculos = []
    while len(obstaculos) < qtd:
        pos = (random.randrange(0, largura, 10), random.randrange(0, altura, 10))
        if pos not in cobra and pos != comida:
            obstaculos.append(pos)
    return obstaculos

def main():
    recorde = 0
    while True:
        tela_inicio()
        cobra = [(100, 50)]
        direcao = (10, 0)
        comida = (300, 200)
        pontos = 0
        obstaculos = gerar_obstaculos(10, cobra, comida)
        relogio = pygame.time.Clock()
        rodando = True
        direcao_ant = direcao
        comida_especial = None
        especial_timer = 0

        while rodando:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_UP and direcao_ant != (0, 10):
                        direcao = (0, -10)
                    elif evento.key == pygame.K_DOWN and direcao_ant != (0, -10):
                        direcao = (0, 10)
                    elif evento.key == pygame.K_LEFT and direcao_ant != (10, 0):
                        direcao = (-10, 0)
                    elif evento.key == pygame.K_RIGHT and direcao_ant != (-10, 0):
                        direcao = (10, 0)

            nova_cabeca = (cobra[0][0] + direcao[0], cobra[0][1] + direcao[1])
            cobra.insert(0, nova_cabeca)

            # Comida especial aparece ocasionalmente
            if not comida_especial and random.randint(0, 100) == 1:
                comida_especial = (random.randrange(0, largura, 10), random.randrange(0, altura, 10))
                especial_timer = 60  # frames

            if nova_cabeca == comida:
                pontos += 1
                som_comida.play()
                comida = (random.randrange(0, largura, 10), random.randrange(0, altura, 10))
            elif comida_especial and nova_cabeca == comida_especial:
                pontos += 5
                som_comida.play()
                comida_especial = None
            else:
                cobra.pop()

            if comida_especial:
                especial_timer -= 1
                if especial_timer <= 0:
                    comida_especial = None

            # Colisão
            if (nova_cabeca in cobra[1:] or
                nova_cabeca[0] < 0 or nova_cabeca[0] >= largura or
                nova_cabeca[1] < 0 or nova_cabeca[1] >= altura or
                nova_cabeca in obstaculos):
                rodando = False

            desenhar_fundo()
            desenhar_cobra(cobra)
            desenhar_comida(comida)
            if comida_especial:
                desenhar_comida(comida_especial, especial=True)
            desenhar_obstaculos(obstaculos)
            desenhar_pontuacao(pontos, recorde)
            pygame.display.update()
            relogio.tick(15)
            direcao_ant = direcao

        if pontos > recorde:
            recorde = pontos
        tela_fim(pontos)

if __name__ == "__main__":
    main()