import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

class LoginEmail():
    def __init__(self):
        self.service=Service('D:/app/chromedriver-win64/chromedriver.exe')
        self.driver=webdriver.Chrome(service=self.service)

    def open_url(self,login_url):
        self.driver.get(login_url)
        time.sleep(3)

    def login(self,email_count,password):
        # 切入到子页面
        iframe=self.driver.find_element(By.XPATH,'/html/body/div[3]/div[3]/div[1]/div/div[3]/div[1]/div[2]/iframe')
        self.driver.switch_to.frame(iframe)

        # 账号
        count=self.driver.find_element(By.XPATH,'//input[@name="email"]').send_keys(email_count)
        # 密码
        pwd=self.driver.find_element(By.XPATH,'//div[@class="u-input box"]//input[@name="password"]').send_keys(password)

        time.sleep(2)
        # 点击登录
        click=self.driver.find_element(By.ID,'dologin').click()

        time.sleep(5)
        self.driver.quit()

if __name__ == '__main__':
    url='https://mail.163.com/'
    count='123456'
    passwordd='pangxueying'
    l=LoginEmail()
    l.open_url(url)
    l.login(count,passwordd)