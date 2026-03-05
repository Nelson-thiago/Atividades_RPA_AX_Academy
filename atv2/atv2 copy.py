from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://rpachallenge.com/")

# Espera a página carregar completamente
time.sleep(2)

# xpaths = {
#     "last_name":        "/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/div/div[1]/input",
#     "phone_number":     "/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/div/div[2]/input",
#     "email":            "/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/div/div[3]/input",
#     "first_name":       "/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/div/div[4]/input",
#     "address":          "/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/div/div[5]/input",
#     "role_in_company":  "/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/div/div[6]/input",
#     "company_name": "/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/div/div[7]/input",
    
#     # Botões de controle (Botão de envio e botões de ação)
#     "submit": "/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/input",
#     "start_btn": "/html/body/app-root/div[2]/app-rpa1/div/div[1]/div[6]/button",
#     "download_excel": "/html/body/app-root/div[2]/app-rpa1/div/div[1]/div[6]/a"
# }

dados_reais = {}

# 1. Mapeia os botões PRIMEIRO (antes da página mudar de estado)
botoes = {
    "start_btn": "//button[text()='Start']",
    "download_excel": "//a[contains(@href, 'challenge.xlsx')]", # XPath blindado pelo link
    "submit": "//input[@type='submit']"
}

for nome_btn, xpath_btn in botoes.items():
    try:
        btn_elemento = driver.find_element(By.XPATH, xpath_btn)
        id_attr = btn_elemento.get_attribute('id')
        html_bruto = btn_elemento.get_attribute('outerHTML')
        
        dados_reais[nome_btn] = {
            "selector": f"#{id_attr}" if id_attr else "N/A (sem ID)",
            "xpath": xpath_btn,
            "elemento": html_bruto
        }
    except Exception as e:
        dados_reais[nome_btn] = {"selector": "Erro", "xpath": xpath_btn, "elemento": f"Não encontrado: {e}"}

# 2. Agora clica no Start para ativar os IDs dinâmicos dos inputs
try:
    driver.find_element(By.XPATH, "//button[text()='Start']").click()
    time.sleep(1) # Tempo para o Angular mudar a tela
except:
    pass

# 3. Extração Dinâmica dos Campos de Texto
inputs = driver.find_elements(By.XPATH, "//input[@ng-reflect-name]")

for input_field in inputs:
    nome_ng = input_field.get_attribute("ng-reflect-name")
    id_attr = input_field.get_attribute('id')
    html_bruto = input_field.get_attribute('outerHTML')
    
    xpath_seguro = f"//input[@ng-reflect-name='{nome_ng}']"

    dados_reais[nome_ng] = {
        "selector": f"#{id_attr}" if id_attr else "N/A (sem ID)",
        "xpath": xpath_seguro,
        "elemento": html_bruto
    }

# --- IMPRESSÃO DOS BLOCOS FORMATADOS ---

print("=== TODOS OS SELECTORS ===")
for nome, info in dados_reais.items():
    print(f"{nome}: {info['selector']}")

print("\n" + "="*40)
print("=== TODOS OS XPATHS ===")
for nome, info in dados_reais.items():
    print(f"{nome}: {info['xpath']}")

print("\n" + "="*40)
print("=== TODOS OS ELEMENTOS (HTML) ===")
for nome, info in dados_reais.items():
    print(f"{nome}: {info['elemento']}")

driver.quit()