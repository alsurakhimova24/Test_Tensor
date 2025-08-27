import time
from pages.saby_pages import SabyPage


def test_change_location(initialize_webdriver):
    # на главной саби
    main = SabyPage(initialize_webdriver)
    main.open()
    main.click_contacts()
    main.click_more_offices()

    time.sleep(2)

    initial_region = main.get_region_text()
    expected_region = "Тюменская обл."
    assert initial_region == expected_region, f"Ожидался регион '{expected_region}', а получен '{initial_region}'"

    initial_partners = main.get_partners()
    assert len(initial_partners) > 0, "Список партнёров в изначальном регионе пуст"


    target_region = "Камчатский край"
    target_region_url = "41-kamchatskij-kraj"
    main.change_region(target_region)
    time.sleep(1)
    # Проверяем обновление заголовка страницы
    assert target_region in initialize_webdriver.title, f"В заголовке страницы нет '{target_region}'"

    # Проверяем обновление URL
    assert target_region_url in initialize_webdriver.current_url, f"В URL не найдено '{target_region_url}'"

    # Проверяем смену региона в селекторе
    current_region = main.get_region_text()
    assert current_region == target_region, f"В селекторе региона отображается '{current_region}', ожидалось '{target_region}'"

    # Проверяем, что список партнёров изменился
    new_partners = main.get_partners()
    assert len(new_partners) != len(initial_partners), "Количество партнёров не изменилось после смены региона"
