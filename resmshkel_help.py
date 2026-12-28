import flet as ft

def open_page(e, module_name):
    """
    این تابع وظیفه اجرای صفحات دیگر برنامه را دارد.

    e:
        رویدادی است که هنگام کلیک روی دکمه ایجاد می‌شود.

    module_name:
        نام فایل موردنظر در پوشه help است.
    """

    # دریافت صفحه فعلی برنامه
    page = e.page
def back_button(e):
    
    import main
    main.show_home(e.page)
def main_web(e):
    open_page(e, "help.resmshekl")

def main(resm: ft.Page):
    btnsign = ft.Button()
    resm.title ="برنامه رسم شکل"
    resm.padding = 20
    resm.spacing = 15
    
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
            "این برنامه برای ساخت شکل‌های متنوع با رنگ مختلف می‌باشد"
        )

    resm.add(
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