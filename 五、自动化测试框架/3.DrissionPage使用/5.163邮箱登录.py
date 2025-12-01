import time
from DrissionPage import ChromiumPage
from DrissionPage.common import By

class Email_Login():
    def __init__(self):
        self.page=ChromiumPage()
        self.url='https://mail.163.com/'

    def login(self):
        self.page.get(self.url)
        self.page.ele((By.XPATH,'/html/body/div[2]/div[2]/div[2]/form/div/div[1]/div[2]/input')).input(121014)
        self.page.ele((By.XPATH,'/html/body/div[2]/div[2]/div[2]/form/div/div[3]/div[2]/input[2]')).input('pangxueying')
        self.page.ele((By.XPATH,'//*[@id="dologin"]')).click()

if __name__ == '__main__':
    e=Email_Login()
    e.login()