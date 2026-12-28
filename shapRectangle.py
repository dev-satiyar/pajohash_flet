import flet as ft

def main(page: ft.Page):

    txt_radius = ft.TextField(
        label="طول مستطیل را وارد کنید", hint_text="طول به عدد "
    )
    txt_radius1 = ft.TextField(
            label="عرض مستطیل را وارد کنید",hint_text="عرض به عدد "
        )

    result = ft.TextField(label='نتیجه برابر است با :',read_only=True)
    def back_button(e):
    
        import main
        main.show_home(e.page)
    def area(e):
        heathe= float(txt_radius.value)
        withe= float(txt_radius1.value)
        area1 = withe*heathe
        result.value = f"نتیجه برابر است با :{area1}"
        page.update()

    def perimeter(e):
        heathe= float(txt_radius.value)
        withe= float(txt_radius1.value)
        perimeter1 = 2 * (heathe+withe)

        result.value = f"نتیجه برابر است با : {perimeter1}"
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
        on_click=back_button,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12)
        )
    )
    page.add(
        txt_radius,
        txt_radius1,
        result,
        ft.Column(
            controls=[
                ft.Row(
                    controls=[btnarea, btnperimeter,btn_back],
                    alignment=ft.MainAxisAlignment.CENTER
                )
            ]
        )
    )

ft.run(main)