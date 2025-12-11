import time, pyautogui, pygame, os, sys
width = 500
height = 350
lines = 0
# clock=pygame.time.Clock()
# screen = pygame.display.set_mode((width,height))
def path(file_in):
    fileDir = os.path.abspath(__file__)
    parentDir = os.path.dirname(fileDir) 
    return os.path.join(parentDir, file_in)
pyautogui.hotkey("alt", "tab")
time.sleep(1)
pyautogui.hold("w")
while True:
    print("a")
#     for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 sys.exit()  
#             if event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_g:
#                     pyautogui.hotkey('alt','tab')
#                     time.sleep()