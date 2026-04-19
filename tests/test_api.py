from playwright.sync_api import sync_playwright

def test_api():
    with sync_playwright() as playwright:
       request = playwright.request.new_context()
       response = request.get("https://gorest.co.in/public/v2/users", headers={"Content-Type": "application/json", "Authorization":"Bearer beb5d759595ea6f5377c3ad5cf333479913cd092a533d5c8b8ae96344f3b2b76"})

       print(response)
       print(response.status)
       print(response.json())

def test_api_post():
    with sync_playwright() as playwright:
        request = playwright.request.new_context()
        response = request.post(
            "https://gorest.co.in/public/v2/users", headers={"Content-Type": "application/json", "Authorization":"Bearer beb5d759595ea6f5377c3ad5cf333479913cd092a533d5c8b8ae96344f3b2b76" },
                data={"name":"Kenali king", "gender":"male", "email":"Kenali.krishna@15ce.com", "status":"active"})
        print(response)
        print(response.status)
        print(response.json())

def test_dummy_web():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://gorest.co.in/my-account/access-tokens")
        