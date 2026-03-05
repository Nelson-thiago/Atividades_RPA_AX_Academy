import webbrowser
import pyautogui
import time

def preencher_campo(valor, avancar_com_tab=True):
    print(f"Preenchendo: {valor}")
    pyautogui.write(valor)
    
    if avancar_com_tab:
        pyautogui.press('tab')
        
    time.sleep(0.3) # Pausa leve entre o preenchimento dos campos


if __name__ == "__main__":
    url = "http://localhost:8000"
    email = "nelson.thiago@email.com"
    print(f"Abrindo a página: {url}")
    webbrowser.open(url)
    time.sleep(3)
    
    # 1. Preenche os campos na ordem, avançando com Tab
    pyautogui.press('tab')
    time.sleep(1)
    preencher_campo("Nelson Thiago", avancar_com_tab=True)          # Nome
    preencher_campo(email, avancar_com_tab=True)                    # Email
    preencher_campo("12345678900", avancar_com_tab=True)            # CPF
    preencher_campo("92999999999", avancar_com_tab=True)            # Telefone
    preencher_campo("Rua das Flores, 123", avancar_com_tab=True)    # Endereço
    preencher_campo("Manaus", avancar_com_tab=True)                 # Cidade
    preencher_campo("AM", avancar_com_tab=True)                     # Estado
    preencher_campo("69000000", avancar_com_tab=True)               # CEP
    preencher_campo("Aluno", avancar_com_tab=True)                  # Categoria
    preencher_campo("************", avancar_com_tab=True)           # observaçoes
    time.sleep(4)

    pyautogui.hotkey('alt', 'f4')

    # 2. Último campo, de Observações, copiando e email e colando aqui
    webbrowser.open(url)
    time.sleep(3)

    pyautogui.press('tab',interval= 0.5)
    pyautogui.press('tab',interval= 0.5)

    preencher_campo(email,avancar_com_tab=False)   
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(1)
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(1)


    for i in range(8):
        pyautogui.press('tab', interval= 0.5)

    pyautogui.hotkey('ctrl', 'v')
    time.sleep(3)

    pyautogui.hotkey('alt', 'f4')
    time.sleep(3)

    # 3. abrindo pop-up, preenchendo e fechando
    webbrowser.open(url)
    time.sleep(3)
    for i in range(13):
        pyautogui.press('tab', interval= 0.5)

    pyautogui.press('enter')
    preencher_campo("Aluno", avancar_com_tab=True)                  # Categoria
    preencher_campo("Aluno2", avancar_com_tab=True)                  # Categoria
    preencher_campo("*******************", avancar_com_tab=True)                  # Categoria
    for i in range(4):
        pyautogui.hotkey('shift', 'tab')
    pyautogui.press('enter')

    for i in range(10):
        pyautogui.press('tab', interval= 0.5)
    
    time.sleep(5)
    pyautogui.hotkey('alt', 'f4')




