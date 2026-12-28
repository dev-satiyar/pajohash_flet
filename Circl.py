import flet as ft
from back import back_to_main

def main(page: ft.Page):

    txt_radius = ft.TextField(
        label="شعاع دایره"
    )

    result = ft.Text()
    def back_button(e):
        import main
        main.show_home(e.page)
    def area(e):
        pi = 3.14
        r = float(txt_radius.value)

        area1 = pi * r ** 2

        result.value = f"مساحت دایره: {area1}"
        page.update()

    def perimeter(e):

        pi = 3.14
        r = float(txt_radius.value)

        perimeter1 = 2 * pi * r

        result.value = f"محیط دایره: {perimeter1}"
        page.update()

    btnarea = ft.Button(
        content="مساحت",
        on_click=area
    )

    btnperimeter = ft.Button(
        content="محیط",
        on_click=perimeter
    )
    btn_back = ft.Button(
        content="برگشت به صفحه اصلی",
        icon=ft.Icons.HOME,
        bgcolor="red",
        color="white",
        on_click=lambda  e: back_to_main(page),
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12)
        )
    )
    page.add(
        txt_radius,
        result,
        ft.Column(
            controls=[
                ft.Row(
                    controls=[btnarea, btnperimeter , btn_back],
                    alignment=ft.MainAxisAlignment.CENTER
                )
            ]
        )
    )

ft.run(main)