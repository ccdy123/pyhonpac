# -*-coding:utf-8 -*-
import json
import time
import numpy as np
import base64
import functools
from PIL import Image, ImageChops
from io import BytesIO
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import ShippingQueryGUI
class GeetestCracker:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.BORDER = 8
        self.table = [0 if i < 50 else 1 for i in range(256)]

    def get_images(self):

        time.sleep(1)
        bg_script = 'return document.getElementsByClassName("geetest_canvas_bg")[0].toDataURL("image/png");'
        fullbg_script = 'return document.getElementsByClassName("geetest_canvas_fullbg")[0].toDataURL("image/png");'

        bg_base64 = self.driver.execute_script(bg_script).split(",")[1]
        fullbg_base64 = self.driver.execute_script(fullbg_script).split(",")[1]
        return bg_base64, fullbg_base64

    def decode_image(self, data):

        img = base64.b64decode(data)
        return Image.open(BytesIO(img)).convert("RGB")

    def compute_gap(self, img1, img2):

        diff = ImageChops.difference(img1, img2)
        diff = diff.convert("L").point(self.table, '1')

        for w in range(60, diff.size[0]):
            pixels = []
            for h in range(diff.size[1]):
                if diff.load()[w, h] == 1:
                    pixels.append(w)
            if len(pixels) > 5:
                return w - 6  # 微调偏移量

    def ease_out_quart(self, x):
        return 1 - pow(1 - x, 4)


    def get_tracks(self, distance):

        distance += 6  # 精确补偿值
        tracks = []
        current = 0

        while current < distance:
            step = min(distance - current, np.random.randint(3, 7))
            tracks.append(step)
            current += step

        if current > distance:
            tracks[-1] -= (current - distance)
        return tracks

    def drag_slider(self, target):

        try:
            slider = self.wait.until(EC.element_to_be_clickable(
                (By.CLASS_NAME, 'geetest_slider_button')))
            AC = ActionChains(self.driver)
            AC.click_and_hold(slider).perform()
            AC.move_by_offset(target - 20, 0).perform()
            AC.move_by_offset(19, 0).perform()
            AC.move_by_offset(2, 0).perform()
            AC.move_by_offset(-1, 0).perform()

            time.sleep(0.2)
            AC.release().perform()
            if driver.find_element(By.CLASS_NAME, 'login_btn').is_enabled():
                return True
            else:
                return "不对"
        except Exception as e:
            print("拖动异常:", e)
            return False

    def crack(self):

        max_retry = 3
        for attempt in range(max_retry):
            try:
                bg_data, fullbg_data = self.get_images()
                bg_img = self.decode_image(bg_data)
                fullbg_img = self.decode_image(fullbg_data)


                gap = self.compute_gap(fullbg_img, bg_img)
                if not gap:
                    print("未识别到缺口位置")
                    continue

                print(f"精确缺口位置: {gap}px (尝试{attempt + 1}/{max_retry})")


                target = gap - self.BORDER
                tracks = self.get_tracks(target + 6)
                print("精确轨迹:", tracks, "总距离:", sum(tracks))
                tracks = sum(tracks)

                if self.drag_slider(tracks):

                    time.sleep(1)
                    if self.wait.until(EC.invisibility_of_element_located(
                            (By.CLASS_NAME, 'geetest_slider_button'))):
                        print("验证成功")
                        return True
                if self.drag_slider(tracks) == "不对":
                    none = driver.find_element(By.CLASS_NAME, 'geetest_panel_ghost')
                    none.click()


            except Exception as e:
                print(f"验证异常: {str(e)}")


            self.driver.find_element(By.CLASS_NAME, 'geetest_refresh').click()
            time.sleep(1)

        print("已达最大重试次数")
        return False


def web_login(username, driver,ma,c,cse):
    driver.maximize_window()


    try:
        # 最小化弹窗
        # time.sleep(10)#等待页面加载完毕，可以自己调节时间
        driver.refresh()
        minimize_btn = WebDriverWait(driver, 100).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "div#ks_dir_t_sm > div"))
        )

        ActionChains(driver) \
            .move_to_element(minimize_btn) \
            .pause(0.3) \
            .click() \
            .pause(0.5) \
            .perform()
        # 切换账号密码登录
        account_login = WebDriverWait(driver, 100).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".account_login span"))
        )

        account_login.click()
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password']"))
        )
        # 输入手机号
        phone_input = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[placeholder*="手机号"]'))
        )
        phone_input.send_keys(username)
        password_input = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
        password_input.send_keys(ma)

        # time.sleep(2)


        # 提交登录
        submit_btn = WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '.login_btn[data-v-11663567]'))
        )
        driver.execute_script("arguments[0].click();", submit_btn)

        # account_login = WebDriverWait(driver, 10).until(
        #     EC.element_to_be_clickable((By.CSS_SELECTOR, ".account_login span"))
        # )
        # ActionChains(driver).click_and_hold(account_login).pause(1).release().perform()
        # account_login.click()
        print("登录信息已提交")
        time.sleep(1)
        enhanced_mmm(driver,c,cse)

    except Exception as e:
        print("登录流程异常:", str(e))
        driver.save_screenshot("login_error.png")
    finally:
        time.sleep(5)
        print("程序运行完成")




def set_select_value(driver, input_locator,c):

    input_elem = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(input_locator)
    )
    # 添加人工操作痕迹
    ActionChains(driver) \
        .move_to_element(input_elem) \
        .pause(0.3) \
        .click() \
        .send_keys(c) \
        .pause(1) \
        .move_by_offset(0, 50) \
        .click() \
        .pause(0.5) \
        .perform()


    return True


# 船司
def set_chuansi_value(driver, input_locator, chuansi_value):

    # 定位输入框并确保可见
    input_elem = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(input_locator)
    )

    ActionChains(driver) \
        .move_to_element(input_elem) \
        .pause(0.3) \
        .click() \
        .send_keys(f'{chuansi_value}') \
        .pause(1) \
        .move_by_offset(0, 50) \
        .click() \
        .pause(0.5) \
        .perform()

    return True


'''
数据处理
翻页功能
'''
#数据获取
def shuJ(driver):
    # 等待数据加载
    WebDriverWait(driver, 100).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".table-card.card-open"))
    )
    results = []

    # 获取所有数据
    cards = driver.find_elements(By.CSS_SELECTOR, ".table-card.card-open")

    for card in cards:
        try:
            # 提取出发港
            departure_port = card.find_element(
                By.XPATH, './/div[contains(text(), "起运港/码头")]/preceding-sibling::div'
            ).text.split("/")

            # 提取目的港
            destination_port = card.find_element(
                By.XPATH, './/p[contains(text(), "目的港/码头：")]/following-sibling::p'
            ).text.split("/")

            # 提取40HC运价
            hc40_price = card.find_element(
                By.XPATH, './/div[contains(@class, "yunjia_item")][.//div[text()="40HC"]]//span'
            ).text.strip("*")  # 去除星号

            # 提取ETD日期
            etd_date = card.find_element(
                By.CSS_SELECTOR, ".port_sty_top_left span"
            ).text.split("(")[0].strip()

            results.append({
                "departure_port": departure_port[0].strip()+"/"+departure_port[1].strip(),
                "destination_port": destination_port[0].strip(),
                "destination_port1": destination_port[1].strip(),
                "40hc_price": hc40_price,
                "etd_date": etd_date
            })

        except Exception as e:
            print(f"数据提取异常: {str(e)}")
            continue

    return results



def fanye(driver,name):
    #获取最后的标签
    WebDriverWait(driver,20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "ul.el-pager"))
    )
    x = 0
    last_page = driver.find_element(
        By.CSS_SELECTOR,"ul.el-pager li:last-child"
    )
    # print(last_page.text.strip())
    last_page_number = int(last_page.text.strip())
    print("最大页面：", last_page_number)
    list1 = []
    list2 = []
    list3 = []
    list4 = []
    list5 = []
    list6 = []

    #开始循环处理
    while True:
        data = shuJ(driver)
        if x > last_page_number-1:
            break
        else:
            for kk,item in enumerate(data,1):
                list6.append(name)
                list1.append(item["departure_port"])
                list5.append(item["destination_port"])
                list2.append(item["destination_port1"])
                list3.append(item["40hc_price"])
                list4.append(item["etd_date"])
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)
            next_page_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'button.btn-next.is-last'))
            )
            ActionChains(driver).move_to_element(next_page_button).click().pause(0.4).perform()
            driver.execute_script("window.scrollTo(0, 0);")
            time.sleep(1)
        x+=1
        print(f"当前页面：{x}页")
    d = {
        "船司": list6,
        "出发港": list1,
        "目的港(英文)":list5,
        "目的港(中文)": list2,
        "40HC运价": list3,
        "ETD日期": list4

    }
    Df = pd.DataFrame(data=d)
    m = f'{name}公司航运.xlsx'
    Df.to_excel(m, index=False)
    print("文件已经保存！")


def enhanced_mmm(driver,c,cse):
    WebDriverWait(driver, 20).until(
        lambda d: d.execute_script("""
            return document.querySelector('.fcl-select')?.offsetParent !== null
        """)
    )
    # 设置船司
    # chuansi = ['MSK', 'OOCL', 'EMC', 'CMA', 'COSCO', 'MCS', 'ONE', 'PLT']
    chuansi = [cse]
    for nameU in chuansi:
        # 设置起运港
        set_select_value(
            driver,
            (By.CSS_SELECTOR, "input[aria-controls^='el-id'][role='combobox']"),  # 通用选择器
            c
        )
        set_chuansi_value(
            driver,
            (By.XPATH, "//span[contains(text(),'船司')]/following::input[contains(@class,'el-select__input')]"),
            chuansi_value=nameU
        )
        #查询
        driver.execute_script("""
            document.querySelector('.search .el-button--primary').click();
        """)
        time.sleep(3)
        WebDriverWait(driver, 15).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".el-loading-mask"))
        )
        # 切换数据每页条数
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        nn_page_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'button.btn-prev'))
        )
        #为了数据准确性，点击两次
        ActionChains(driver).move_to_element(nn_page_button).move_by_offset(-145, 0).pause(0.3).click().pause(
            0.5).move_by_offset(0, 200).pause(0.3).click().perform()
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        ActionChains(driver).move_to_element(nn_page_button).move_by_offset(-145, 0).pause(0.3).click().pause(
            0.5).move_by_offset(0, 205).pause(0.3).click().perform()
        #等待加载三秒
        time.sleep(3)
        # WebDriverWait(driver, 120).until(
        #     EC.presence_of_element_located((By.CSS_SELECTOR, ".table-card.card-open"))
        # )
        # driver.execute_script("window.scrollTo(0, 0);")
        print("操作流程完成")
        # 数据爬取
        fanye(driver,nameU)


if __name__ == "__main__":
    jiao = ShippingQueryGUI.ShippingQueryGUI()
    ine = jiao.run()
    zhang = ine['account']
    ma =  ine['password']
    c = ine['origin']
    cse = ine['shipping_company']

    # 浏览器配置
    options = webdriver.EdgeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    driver = webdriver.Edge(options=options)
    driver.get(
        "https://www.sofreight.com/freight_inquiry?pol_seq=&pol_name=&pol_code=&pod_name=&pod_code=&pod_seq=&carrier_code=&carrier_name=")

    # 反检测配置
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    driver.execute_script("window.navigator.chrome = {runtime: {}, app: {}};")

    web_login(zhang, driver,ma,c,cse)
    driver.quit()

    df1 = pd.read_excel('CMA公司航运.xlsx')
    df2 = pd.read_excel('COSCO公司航运.xlsx')
    df3 = pd.read_excel('EMC公司航运.xlsx')
    df4 = pd.read_excel('MCS公司航运.xlsx')
    df5 = pd.read_excel('MSK公司航运.xlsx')
    df6 = pd.read_excel('ONE公司航运.xlsx')
    df7 = pd.read_excel('PLT公司航运.xlsx')
    e = pd.concat([df1, df2, df3, df4, df5, df6, df7], ignore_index=True)
    e.to_excel('xinwen.xlsx', index=False)
