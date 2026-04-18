import json
from asyncio import timeout

import page
import pytest
from playwright.sync_api import Page, expect

from pages.project1_loginpage import loginPage

def get_user_data():
 with open("data/login_creds.json") as f:
     creds = json.load(f)
     return creds['useer_data']

def test_loginpagebyjsondata(presetup):
    user_data = get_user_data()
    obj1 = loginPage(presetup)            #creating objet for login class
    obj1.loginfunctionality(user_data)

def test_loginbytakedaatafromfixture(presetup, userr_daata):
    obj1 = loginPage(presetup)
    obj1.checkin(userr_daata)

def test_loginbyinvalid(presetup, userr_daata):
    page = presetup
    obj1 = loginPage(page)
    obj1.loginfailure(userr_daata, "Incorrect email or password.")













