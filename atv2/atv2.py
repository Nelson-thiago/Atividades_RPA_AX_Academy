from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com/")

dados_extraidos = []

try:
    wait = WebDriverWait(driver, 10)
    #o codigo só avança quando todos com classe card surgirem no html
    cards = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "quote")))
    
    #looping pra extração continua em cada card
    for i, card in enumerate(cards, start=1):
        try:
            texto = card.find_element(By.CLASS_NAME, "text").text
            autor = card.find_element(By.CLASS_NAME, "author").text

            elementos_tags = card.find_elements(By.CLASS_NAME, "tag")
            lista_tags = [tag.text for tag in elementos_tags]
            
            dados_extraidos.append({
            "texto": texto,
            "autor": autor,
            "tags": lista_tags
            })
        except Exception as e:
            print(f"Erro ao extrair dados do card {i}: {e}")
        finally:
            print(f"card {i} extraído: autor: {autor}")

except Exception as e:
    print(f"Erro ao localizar os cards: {e}")

# ==========================================
# IMPRESSÃO AGRUPADA NO FINAL
# ==========================================

print("\n" + "="*40)
print("=== TODOS OS TEXTOS ===")
for item in dados_extraidos:
    print(item["texto"])

print("\n" + "="*40)
print("=== TODOS OS AUTORES ===")
for item in dados_extraidos:
    print(item["autor"])

print("\n" + "="*40)
print("=== TODAS AS TAGS ===")
for item in dados_extraidos:
    # Como as tags são uma lista, transformamos em string separada por vírgula para ficar bonito
    tags_formatadas = ", ".join(item["tags"])
    print(tags_formatadas)