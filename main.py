# from logic.timer import TimerMusic
# from logic.music_player import MusicPlayer
# from data.music import MusicHandler
#
#
# tim = TimerMusic(MusicPlayer().play_music, [MusicHandler().random_music(), 60])
# tim.start()
#
# while True:
#     pass
import flet as ft


def main(page: ft.Page):
    # --- Настройки страницы ---
    page.title = "ШколоЗВОН"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.bgcolor = ft.Colors.GREY_100
    page.window_width = 900
    page.window_height = 700
    page.window_min_width = 600
    page.window_min_height = 500

    # --- Данные (имитация базы данных) ---
    # В реальном приложении это будет список объектов из БД
    schedules = [
        {"id": 1, "name": "расписание 1", "selected": False},
        {"id": 2, "name": "расписание 2", "selected": False},
    ]

    # --- Компоненты ---

    # Контейнер для списка расписаний
    schedules_list = ft.Column(spacing=10, scroll=ft.ScrollMode.AUTO, expand=True)

    # Функция обновления списка на экране
    def update_ui():
        schedules_list.controls.clear()

        if not schedules:
            schedules_list.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.Icons.CALENDAR_MONTH, size=60, color=ft.Colors.GREY_400),
                        ft.Text("Нет созданных расписаний", size=18, color=ft.Colors.GREY_600),
                        ft.Text("Нажмите кнопку справа, чтобы добавить", size=14, color=ft.Colors.GREY_500),
                    ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    alignment=ft.alignment.center,
                    padding=40,
                    expand=True
                )
            )
        else:
            for item in schedules:
                # Создаем карточку для каждого расписания
                card = ft.Container(
                    content=ft.Row(
                        controls=[
                            # Чекбокс
                            ft.Checkbox(
                                value=item["selected"],
                                on_change=lambda e, i=item: toggle_select(e, i),
                                active_color=ft.Colors.BLUE_600
                            ),
                            # Название (растягивается)
                            ft.Text(
                                item["name"],
                                size=18,
                                weight=ft.FontWeight.W_500,
                                expand=True,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS
                            ),
                            # Кнопки действий
                            ft.IconButton(
                                icon=ft.Icons.EDIT_OUTLINED,
                                icon_color=ft.Colors.BLUE_600,
                                tooltip="Редактировать",
                                on_click=lambda e, i=item: edit_schedule(e, i)
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINE,
                                icon_color=ft.Colors.RED_400,
                                tooltip="Удалить",
                                on_click=lambda e, i=item: delete_schedule(e, i)
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.START,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    bgcolor=ft.Colors.WHITE,
                    border_radius=12,
                    padding=10,
                    shadow=ft.BoxShadow(
                        spread_radius=1,
                        blur_radius=5,
                        color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                        offset=ft.Offset(0, 2),
                    ),
                    animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                )
                schedules_list.controls.append(card)

        page.update()

    # --- Логика действий ---

    def toggle_select(e, item):
        item["selected"] = e.control.value
        # Здесь можно добавить логику "выбрать один звонок"
        print(f"Расписание '{item['name']}' выбрано: {item['selected']}")

    def delete_schedule(e, item):
        schedules.remove(item)
        update_ui()
        show_snackbar(f"Удалено: {item['name']}")

    def edit_schedule(e, item):
        # Создаем диалоговое окно для редактирования
        edit_field = ft.TextField(value=item["name"], autofocus=True, width=300)

        def save_edit(e):
            if edit_field.value.strip():
                item["name"] = edit_field.value.strip()
                page.close(dlg)
                update_ui()
                show_snackbar("Изменения сохранены")
            else:
                edit_field.error_text = "Название не может быть пустым"
                edit_field.update()

        def close_dlg(e):
            page.close(dlg)

        dlg = ft.AlertDialog(
            title=ft.Text("Редактировать расписание"),
            content=ft.Column([edit_field], tight=True),
            actions=[
                ft.TextButton("Отмена", on_click=close_dlg),
                ft.ElevatedButton("Сохранить", on_click=save_edit, bgcolor=ft.Colors.BLUE_600, color=ft.Colors.WHITE),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.open(dlg)

    def create_new_schedule(e):
        # Диалог создания нового расписания
        new_name_field = ft.TextField(label="Название расписания", autofocus=True, width=300,
                                      hint_text="Например: Понедельник")

        def save_new(e):
            if new_name_field.value.strip():
                new_id = max([s["id"] for s in schedules], default=0) + 1
                schedules.append({
                    "id": new_id,
                    "name": new_name_field.value.strip(),
                    "selected": False
                })
                page.close(dlg)
                update_ui()
                show_snackbar("Расписание создано")
            else:
                new_name_field.error_text = "Введите название"
                new_name_field.update()

        def close_dlg(e):
            page.close(dlg)

        dlg = ft.AlertDialog(
            title=ft.Text("Новое расписание"),
            content=ft.Column([new_name_field], tight=True),
            actions=[
                ft.TextButton("Отмена", on_click=close_dlg),
                ft.ElevatedButton("Создать", on_click=save_new, bgcolor=ft.Colors.BLUE_600, color=ft.Colors.WHITE),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.open(dlg)

    def show_snackbar(message: str):
        page.snack_bar = ft.SnackBar(ft.Text(message), bgcolor=ft.Colors.GREY_800)
        page.snack_bar.open = True
        page.update()

    # --- Верхняя панель (Хедер) ---
    header = ft.Container(
        content=ft.Row(
            controls=[
                ft.Row([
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
                    on_click=create_new_schedule,
                )
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.padding.only(bottom=20)
    )

    # --- Подвал (Футер) ---
    footer = ft.Container(
        content=ft.Text(
            "made by: ofikeku, urokа09",
            size=12,
            color=ft.Colors.GREY_500,
            text_align=ft.TextAlign.CENTER
        ),
        alignment=ft.alignment.center,
        padding=ft.padding.only(top=10)
    )

    # --- Сборка страницы ---
    page.add(
        header,
        ft.Divider(height=1, color=ft.Colors.GREY_300),
        ft.Container(content=schedules_list, expand=True, padding=ft.padding.only(top=20)),
        footer
    )

    # Первоначальная отрисовка
    update_ui()


if __name__ == "__main__":
    ft.app(target=main)


