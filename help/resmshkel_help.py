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
    
    lbl = ft.Text(
            "این برنامه برای ساخت شکل‌های متنوع با رنگ مختلف می‌باشد"
        )

    resm.add(
            ft.Column(
                controls=[
                    ft.Row(
                        controls=[btnsign],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    lbl
                ]
            )
        )

if __name__ == "__main__":
    ft.run(main)