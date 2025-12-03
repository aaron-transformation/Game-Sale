from robocorp.tasks import task
from robocorp import browser
from datetime import date
from RPA.Excel.Files import Files

@task
def get_sales():
    game_table = ["Platform,Link,Image,Game,%,Original Price,Final Price"]
    get_steam_game(game_table)
    get_xbox_game(game_table)

    game_file = f"output/game-sales-{date.today()}.csv"
    print(f"### Saving to the CSV file: {game_file}")
    with open(game_file, mode="w") as csv:
        csv.writelines([line + "\n" for line in game_table])
    
    print("### Done!")

def get_steam_game(game_csv):
    try: 
        page = browser.page()
        page.goto("https://store.steampowered.com/search/?supportedlang=english&specials=1&ndl=1")
        page.wait_for_load_state()

        special_table = page.locator('#search_resultsRows')
        special_table.wait_for(timeout=2000, state="visible")
        assert special_table.is_visible()
        page.screenshot(path="output/sales.png")
        for index in range (1, 11):
            game_link = page.locator(f".search_result_row:nth-child({index})")
            game_link.wait_for(timeout=2000, state="visible")
            assert game_link.is_visible()
            link = game_link.get_attribute("href")

            game_img = page.locator(f".search_result_row:nth-child({index}) img")
            game_img.wait_for(timeout=2000, state="visible")
            assert game_img.is_visible()
            image = game_img.get_attribute("src")

            game_name = page.locator(f".search_result_row:nth-child({index}) .title")
            game_name.wait_for(timeout=2000, state="visible")
            assert game_name.is_visible()
            name = game_name.inner_text()

            game_discount = page.locator(f".search_result_row:nth-child({index}) .discount_pct")
            game_discount.wait_for(timeout=2000, state="visible")
            assert game_discount.is_visible()
            discount = game_discount.inner_text()

            game_orig_price = page.locator(f".search_result_row:nth-child({index}) .discount_original_price")
            game_orig_price.wait_for(timeout=2000, state="visible")
            assert game_orig_price.is_visible()
            orig_price = game_orig_price.inner_text()

            game_price = page.locator(f".search_result_row:nth-child({index}) .discount_final_price")
            game_price.wait_for(timeout=2000, state="visible")
            assert game_price.is_visible()
            price = game_price.inner_text()
            
            game_csv.append(f'{"Steam"},{link},{image},{name},{discount},{orig_price},{price}')
            print_table(index, name, orig_price, price)
    
    finally:
        print("Done!\n")

def get_xbox_game(game_csv):
    try: 
        page = browser.page()
        page.goto("https://www.xbox.com/en-US/games/browse/DynamicChannel.GameDeals")
        page.wait_for_load_state()

        special_table = page.locator('.SearchProductGrid-module__container___jew-i')
        special_table.wait_for(timeout=2000, state="visible")
        assert special_table.is_visible()

        for index in range(1, 11):
            game_link = page.locator(f".SearchProductGrid-module__container___jew-i li:nth-child({index}) a")
            game_link.wait_for(timeout=2000, state="visible")
            assert game_link.is_visible()
            link = game_link.get_attribute("href")

            game_img = page.locator(f".SearchProductGrid-module__container___jew-i li:nth-child({index}) img")
            game_img.wait_for(timeout=2000, state="visible")
            assert game_img.is_visible()
            image = game_img.get_attribute("src")

            game_name = page.locator(f".SearchProductGrid-module__container___jew-i li:nth-child({index}) .ProductCard-module__title___nHGIp")
            game_name.wait_for(timeout=2000, state="visible")
            assert game_name.is_visible()
            name = game_name.inner_text()

            game_discount = page.locator(f".SearchProductGrid-module__container___jew-i li:nth-child({index}) .ProductCard-module__discountTag___OjGFy")
            game_discount.wait_for(timeout=2000, state="visible")
            assert game_discount.is_visible()
            discount = game_discount.inner_text()

            game_orig_price = page.locator(f".SearchProductGrid-module__container___jew-i li:nth-child({index}) .Price-module__originalPrice___XNCxs")
            game_discount.hover()
            game_orig_price.wait_for(timeout=2000, state="visible")
            assert game_orig_price.is_visible()
            orig_price = game_orig_price.inner_text()

            game_price = page.locator(f".SearchProductGrid-module__container___jew-i li:nth-child({index}) .Price-module__boldText___1i2Li")
            game_price.wait_for(timeout=2000, state="visible")
            assert game_price.is_visible()
            price = game_price.inner_text()

            game_csv.append(f'{"Xbox"},{link},{image},{name},{discount},{orig_price},{price}')
            print_table(index, name, orig_price, price)
    
    finally:
        browser.context().close()
        browser.browser().close()

def print_table(index, name, original_price, price):
    i_space = 3 - len(str(index))
    tab_space = 48 - len(name)
    price_space = 8 - len(price)
    print(f"### {index}{' '*i_space}| {name}{' '*tab_space}| {original_price}{' '*price_space}| {price}")
