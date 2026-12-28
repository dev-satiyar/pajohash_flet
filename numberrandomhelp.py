import flet as ft
from back import back_to_main
def main_web(e):
    import numberrandom
def back_button(e):
    import main
    main.show_home(e.page)
def main(number: ft.Page):
    btnsign = ft.Button()
    number.title ="برنامه عدد تصادفی"
    number.padding = 20
    number.spacing = 15
    
    btnsign= ft.Button(
            content="برای اجرا برنامه  کلیک کنید",
            on_click=main_web,
            width=220
        )
    btn_back = ft.Button(
        content="برگشت به صفحه اصلی",
        icon=ft.Icons.HOME,
        bgcolor="red",
        color="white",
        on_click=lambda  e: back_to_main(number),
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12)
        )
    )
    lbl = ft.Text(
            "این برنامه برای ساخت عدد تصادفی و جمع ان میباشد"
        )

    number.add(
            ft.Column(
                controls=[
                    ft.Row(
                        controls=[btnsign,btn_back],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    lbl
                ]
            )
        )

if __name__ == "__main__":
    ft.run(main)