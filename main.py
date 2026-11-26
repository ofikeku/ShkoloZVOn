from сall_schedule import get_all_schedule, create_schedule, return_bells, delite_schedule, edit_schedule
from timer import TimerMusic
from music_player import MusicPlayer
from music import MusicHandler
import pystray
from PIL import Image
import threading
import os

import flet as ft

app_page: ft.Page | None = None
tray_icon: pystray.Icon | None = None


def main(page: ft.Page):
    page.window.icon = "icon.ico"
    page.theme_mode = ft.ThemeMode.LIGHT
    global app_page
    app_page = page

    page.window.width = 570
    page.window.height = 700
    page.title = 'ШколоZVOн'
    page.window.resizable = False
    page.window.prevent_close = True

    global tim, edit_mod, timetable
    tim = None
    edit_mod = False

    timetable = ft.TextField(label='Название нового расписания')
    schedule_zvonkov = get_all_schedule()

    schedule = []

    bell_list = ft.Column(
        [
            ft.TextField(label='Название расписания'),
            ft.Button('Добавить урок', on_click=lambda e: new_bell(e))
        ],
        spacing=15,
        width=450,
        height=450,
        scroll=ft.ScrollMode.AUTO
    )

    def on_window_event(e):
        if e.data == "close" or str(e.type) == "WindowEventType.CLOSE":
            page.window.visible = False
            page.update()
            start_tray()

    page.window.on_event = on_window_event

    def close_dialog(e):
        page.close(dialog_window)
        global timetable
        timetable.value = ''
        page.update()

    dialog_window = ft.AlertDialog(
        title=ft.Text("Редактировать задание"),
        content=bell_list,
        actions=[
            ft.Button("Отмена", on_click=close_dialog),
            ft.Button("Сохранить", on_click=lambda e: new_timetable(e)),
        ],
    )

    def get_clicked(e):
        bell_list.controls = [timetable, ft.Button('Добавить урок', on_click=new_bell)]
        dialog_window.open = True
        page.update()

    def new_bell(e):
        bell_list.controls.append(
            ft.Row(
                controls=[
                    ft.Text(f"{len(bell_list.controls) - 1} урок"),
                    ft.TextField(
                        label='Время',
                        width=100,
                        hint_text='00:00',
                        max_length=5,
                        input_filter=ft.InputFilter(
                            allow=True,
                            regex_string=r"^[0-9:]*$",
                            replacement_string=""
                        )
                    ),
                    ft.Text("-"),
                    ft.TextField(
                        label='Время',
                        width=100,
                        hint_text='00:00',
                        max_length=5,
                        input_filter=ft.InputFilter(
                            allow=True,
                            regex_string=r"^[0-9:]*$",
                            replacement_string=""
                        )
                    )
                ],
                spacing=10
            )
        )

        #       bell_list.controls.append(ft.TextField(label='Время',
        #                                              width=100,
        #                                              input_filter=ft.InputFilter(allow=True,
        #                                                                         regex_string=r"^[0-9:]*$",
        #                                                                          replacement_string=""),
        #                                              hint_text='00:00',
        #                                            max_length=5))
        #
        #        bell_list.controls.append(ft.TextField(label='Время',
        #                                               width=100,
        #                                               input_filter=ft.InputFilter(allow=True,
        #                                                                           regex_string=r"^[0-9:]*$",
        #                                                                           replacement_string=""),
        #                                               hint_text='00:00',
        #                                               max_length=5))

        page.update()

    def click_schedule(e):
        for i in view_schedule.controls[-1].controls:
            global tim
            if (tim is not None) and i.data == e.control.data and (not i.content.controls[0].value):
                page.open(
                    ft.SnackBar(content=ft.Text("Уже есть запущенное расписание"),
                                bgcolor=ft.Colors.RED_400))
                i.content.controls[0].value = False
                break
            if i.data == e.control.data:
                i.content.controls[0].value = not i.content.controls[0].value
            else:
                continue

            if i.content.controls[0].value:
                tim = TimerMusic(MusicPlayer().play_music, [MusicHandler().random_music(1), 60],
                                 list_time_music=return_bells(e.control.data))
                tim.start()
            else:
                try:
                    tim.stop()
                except AttributeError:
                    pass
                tim = None

            page.update()

    def change(e):
        global tim
        if tim is not None and e.control.value:
            page.open(
                ft.SnackBar(content=ft.Text("Уже есть запущенное расписание"),
                            bgcolor=ft.Colors.RED_400))
            e.control.value = False
            page.update()
            return
        if e.control.value:
            tim = TimerMusic(MusicPlayer().play_music, [MusicHandler().random_music(1), 60],
                             list_time_music=return_bells(e.control.data))
            tim.start()
        else:
            try:
                tim.stop()
            except AttributeError:
                pass
            tim = None

    def click_delete(e):
        global tim
        delite_schedule(e.control.data)
        schedule_zvonkov.remove(e.control.data)
        try:
            tim.stop()
        except AttributeError:
            pass
        tim = None
        main_column.controls = start()
        page.update()

    def click_edit(e):
        try:
            tim.stop()
        except (NameError, AttributeError):
            pass
        global edit_mod
        edit_mod = True
        timetable.value = e.control.data
        list_edit = [
            timetable,
            ft.Button('Добавить урок', on_click=new_bell)
        ]
        bells = return_bells(e.control.data)
        for i in range(1, len(bells), 4):
            list_edit.append(ft.Row(controls=[
                ft.Text(f"{len(list_edit) - 1} урок"),
                ft.TextField(
                    label="Время",
                    value=bells[i],
                    width=100,
                    max_length=5,
                    input_filter=ft.InputFilter(
                        allow=True,
                        regex_string=r"^[0-9:]*$",
                        replacement_string=""
                    )
                ),
                ft.Text("-"),
                ft.TextField(
                    label="Время",
                    value=bells[i + 2] if i + 2 < len(bells) else "",
                    width=100,
                    max_length=5,
                    input_filter=ft.InputFilter(
                        allow=True,
                        regex_string=r"^[0-9:]*$",
                        replacement_string=""
                    )
                )],
                spacing=10))

        bell_list.controls = list_edit

        dialog_window.open = True
        page.update()

    def start():
        schedule.clear()  # Очищаем старый список перед пересборкой
        for i in schedule_zvonkov:
            schedule.append(ft.Container(
                ft.Row(
                    controls=[
                        ft.Checkbox(value=False, on_change=change, data=i),
                        ft.Text(spans=[ft.TextSpan(i, on_click=click_schedule, data=i)], size=20),
                        ft.Row(controls=[ft.IconButton(
                            icon=ft.Icons.EDIT_OUTLINED,
                            icon_color=ft.Colors.BLUE_600,
                            tooltip="Редактировать",
                            on_click=click_edit, data=i
                        ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINE,
                                icon_color=ft.Colors.RED_400,
                                tooltip="Удалить",
                                on_click=click_delete, data=i
                            )], )
                    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                ),
                alignment=ft.alignment.Alignment(0, 0),
                border_radius=24,
                padding=20,
                shadow=ft.BoxShadow(
                    spread_radius=1,
                    blur_radius=15,
                    color=ft.Colors.BLUE_GREY_300,
                    offset=ft.Offset(0, 0),
                    blur_style=ft.ShadowBlurStyle.OUTER),
                bgcolor="white",
                data=i
            ))
        return schedule

    def new_timetable(e):
        global edit_mod, tim

        if timetable.value:
            list_bells = []

            for item in bell_list.controls[2:]:
                if isinstance(item, ft.Row):
                    for field in item.controls:
                        if field.value:
                            list_bells.append(field.value)

                elif isinstance(item, ft.TextField):
                    if item.value:
                        list_bells.append(item.value)

            if edit_mod:
                edit_schedule(timetable.value, list_bells)
                edit_mod = False
                tim = None
            else:
                try:
                    tim.stop()
                except AttributeError:
                    pass

                tim = None
                schedule_zvonkov.append(timetable.value)
                create_schedule(timetable.value, list_bells)

        main_column.controls = start()

        page.close(dialog_window)
        timetable.value = ''
        page.update()

    main_column = ft.Column(controls=start())

    view_schedule = ft.Column(
        controls=[
            ft.Row(
                controls=[ft.Row([
                    ft.Icon(ft.Icons.SCHOOL, color=ft.Colors.BLUE_600, size=28),
                    ft.Text("ШколоЗВОН", size=22, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                ], spacing=10),
                    ft.ElevatedButton(
                        "Создать новое расписание",
                        icon=ft.Icons.ADD,
                        bgcolor=ft.Colors.BLUE_600,
                        color=ft.Colors.WHITE,
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=10),
                            padding=ft.padding.symmetric(horizontal=20, vertical=15),
                        ),
                        on_click=get_clicked
                    )], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Divider(),
            main_column],
        expand=True, height=page.window.height, scroll=ft.ScrollMode.AUTO
    )

    layout = ft.Column(controls=[
        view_schedule,
        ft.Container(content=ft.Text('made by: ofikeku, uroka09'), padding=15, alignment=ft.alignment.center)
    ], expand=True)

    page.add(dialog_window, layout)


def start_tray():
    global tray_icon
    if tray_icon is not None:
        return

    image = Image.open("assets/icon.ico")

    def show_window(icon, item):
        global tray_icon
        if app_page is None:
            return
        app_page.run_task(restore_window)
        icon.stop()
        tray_icon = None

    def exit_app(icon, item):
        global tray_icon
        icon.stop()
        tray_icon = None
        os._exit(0)

    async def restore_window():
        app_page.window.visible = True
        app_page.update()

    menu = pystray.Menu(
        pystray.MenuItem("Открыть", show_window, default=True),
        pystray.MenuItem("Выход", exit_app),
    )

    tray_icon = pystray.Icon("flet_app", image, "Flet", menu)
    threading.Thread(target=tray_icon.run, daemon=True).start()


ft.app(target=main, assets_dir="assets")
