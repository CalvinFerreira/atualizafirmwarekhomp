#import socket
import time

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By


NAV_MAP = {
    "khomp": {
        'login': '//*[@id="user_name"]',
        'senha': '//*[@id="password"]',
        'loginBtn': '//*[@id="login"]',
        'admin': '//*[@id="menuMainList"]/li[5]',
        'admin2': '//*[@id="menuMainList"]/li[6]',
        'WebRemoteLegalIP': '//*[@name="WebRemoteLegalIP"]',
        'ProfileRule' : '//*[@name="profile_rule"]',
    }
}


navegador = webdriver.Chrome()

# List of passwords to try
passwords = ["Uniscrs27@", "glock9mm", "Unisc202@", "khomp"]
arquivo_resultado_lista = r'C:\Users\calvin.rosa\Desktop\Python\arquivos\resultado-testeportaata.txt'
pasta_fw = r'C:\Users\calvin.rosa\Desktop\Python\Firmware_Khomp'
arq_208v1 = r'\KAP208_KHOMP_V3.22_202311061143_T.bin'
arq_208v2 = r'\KAP208V2_KHOMP_1.0.6_202310301602_Test.bin'
arq_302v1 = r'\KAP302_KHOMP_V3.32_202311061130_T.bin'
arq_302v2 = r'\KAP302_E2_KHOMP_V5.2_202311061123_T.bin' #(202304031454)

with open("log.txt", "w") as f:
    with open(arquivo_resultado_lista) as arquivo:
        for row in arquivo:
            endereco = row.strip()
            for password in passwords:
                try:
                    navegador.get(f"{row}")  # Abre a URL do arquivo
                    navegador.find_element('xpath', NAV_MAP["khomp"]["login"]).send_keys("admin")
                    navegador.find_element('xpath', NAV_MAP["khomp"]["senha"]).send_keys(password)
                    navegador.find_element('xpath', NAV_MAP["khomp"]["loginBtn"]).send_keys(Keys.ENTER)
                    time.sleep(0.3)
                    if "KAP302 Login" not in navegador.title and "KAP208 Login" not in navegador.title:
                        break
                except Exception as e:
                    break

            try:
                urlNav = f"{row}/adm/Admin_Frimware_Upgrade.asp"
                navegador.get(urlNav)
                time.sleep(0.2)
                
                
                #with open(r'C:\Users\calvin.rosa\Desktop\Python\Firmware_Khomp\KAP302_KHOMP_V3.32_202311061130_T.bin', 'rb') as f:
                #    file_input = navegador.find_element(By.ID, "Software_Upgrade_File")
                #    file_input.send_file(f)
                
                #RELAÇÃO DE FIRMWARES
                #KAP 208 v1 - KAP208_KHOMP_V3.22_202311061143_T.bin (202110301500) (202305141850)
                #KAP 302 v1 - KAP302_KHOMP_V3.32_202311061130_T.bin (201708101022) (201811211027)
                #KAP 302 v4 - KAP302_E2_KHOMP_V5.2_202311061123_T.bin (202111100934)
                file_input = navegador.find_element(By.ID, "Software_Upgrade_File")
                file_input.send_keys(f'{pasta_fw}{arq_302v1}')
                
                time.sleep(1)
                button_upgrade = navegador.find_element(By.XPATH, '//*[@id="UpgrateButton"]/input')
                button_upgrade.click()

                print(row, ' - Alterações bem-sucedidas!')
                time.sleep(1)
            except Exception as e:
                time.sleep(0.2)
                print(f"{row} - Erro de Senha: {str(e)}")
            else:
                print(row, ' - Outro modelo!')

navegador.quit()
