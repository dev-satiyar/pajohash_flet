import flet as ft

def main_web(e):
    import password
def back_button(e):
    import main
    main.show_home(e.page)
def main(password: ft.Page):
    btnsign = ft.Button()
    password.title =" برنامه ساخت رمز"
    password.padding = 20
    password.spacing = 15
    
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
        on_click=back_button,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=12)
        )
    )
    lbl = ft.Text(
            "این برنامه برای ساخت رمز با  استفاده از حروف و عدد  میباشد"
        )

    password.add(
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