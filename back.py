from main import main

def back_to_main(page):
    page.clean()
    page.update()
    main(page)

pass