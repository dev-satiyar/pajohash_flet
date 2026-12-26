import flet as ft

def main(page: ft.Page):

    txt_radius = ft.TextField(
        label="شعاع دایره"
    )

    result = ft.Text()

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

    page.add(
        txt_radius,
        result,
        ft.Column(
            controls=[
                ft.Row(
                    controls=[btnarea, btnperimeter],
                    alignment=ft.MainAxisAlignment.CENTER
                )
            ]
        )
    )

ft.run(main)