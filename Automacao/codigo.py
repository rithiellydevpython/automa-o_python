#pesquisar um email proficional, criar um novo github e adicionar o email nele 
#pesquisaar pq esta abrindo sem ser em tela cheia

import subprocess
import pyautogui
import time
import pandas as pd

link = r'"C:\Program Files\Google\Chrome\Application\chrome.exe" https://dlp.hashtagtreinamentos.com/python/intensivao/login'

# Abre o Chrome já com a URL
subprocess.Popen(
    link,
    shell=True
) #salvar esse codigo para reutilizar   

# Espera o Chrome abrir de verdade
time.sleep(3)
pyautogui.PAUSE= 0.5

# Clica no campo de email
pyautogui.click(930, 360)   
# Digita o email  
pyautogui.write('email@exemplo.com')
# Clica no campo de senha
pyautogui.press('tab')   
# Digita a senha
pyautogui.write('senhaexemplo')
pyautogui.press('enter')
time.sleep(3)
pyautogui.click(x=682, y=262)

# importar a base de dados
tabela = pd.read_csv('produtos.csv')

for linha in tabela.index:
    
    pyautogui.click(x=682, y=262)  # clica no campo de busca
    pyautogui.write(tabela.loc[linha, 'codigo'])  # digita o código do produto
    pyautogui.press('tab')  # pressiona Enter para buscar
    
    
    pyautogui.write(str(tabela.loc[linha, 'marca']))  # digita a quantidade 
    pyautogui.press('tab')  # pressiona Tab para ir para o próximo
    
    pyautogui.write(str(tabela.loc[linha, 'tipo']))  # digita o preço
    pyautogui.press('tab')  # pressiona Tab para ir para o próximo
    
    pyautogui.write(str(tabela.loc[linha, 'categoria']))  # digita a quantidade
    pyautogui.press('tab')   
    
    pyautogui.write(str(tabela.loc[linha, 'preco_unitario']))  # digita a quantidade
    pyautogui.press('tab')  #
    pyautogui.write(str(tabela.loc[linha, 'custo']))  # digita a quantidade
    pyautogui.press('tab')   
    
    pyautogui.write(str(tabela.loc[linha, 'obs']))  # digita a quantidade
    # if tabela.loc[linha, 'obs'] != 'nan':
    #     pyautogui.write(obs) 
    pyautogui.press('tab') 
    pyautogui.press('enter')  # pressiona Enter para confirmar o cadastro
     
    pyautogui.scroll(2000)
