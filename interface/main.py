import flet as ft

avaliacao_enviada = 0


# ---------- Componente de estrelas ----------
class StarRating(ft.Row):
    def __init__(self, on_change):
        super().__init__()
        self.rating = 0
        self.on_change = on_change
        self.stars = []
        for i in range(0, 7):
            star = ft.IconButton(
                icon="star_outline",
                icon_color=ft.Colors.AMBER_400,
                icon_size=40,
                data=i,
                tooltip=f"{i} estrela{'s' if i > 1 else ''}",
                on_click=self.on_click_star,
                animate_scale=ft.Animation(200, "easeOut"),
            )
            self.stars.append(star)
            self.controls.append(star)

    def on_click_star(self, e):
        self.rating = e.control.data
        for star in self.stars:
            star.icon = "star" if star.data <= self.rating else "star_outline"
        self.on_change(self.rating)
        self.update()


# ---------- Tela de Suporte ----------
def feedback_view(page: ft.Page):
    global avaliacao_enviada

    # ---------- Configurações básicas ----------
    page.title = "Suporte"
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.DEEP_ORANGE)
    page.window.width = 500
    page.window.height = 800
    page.window.min_width = 500
    page.window.min_height = 800
    page.window.max_width = 500
    page.window.max_height = 800
    page.window.center()
    page.padding = 0
    page.scroll = "auto"

    # ---------- Funções auxiliares ----------
    def clicou_menu(e):
        print(f"Menu: {e.control.text}")

    def voltar_home(e=None):
        home_view(page)

    def on_rating_change(r):
        nota_text.value = f"{r} estrela{'s' if r > 1 else ''}"
        page.update()

    # ---------- Elementos ----------
    nota_text = ft.Text("", size=18, weight="bold", color=ft.Colors.AMBER_400)
    texto_avaliacao = ft.Text("Como você avalia nosso App", size=20, weight="bold")
    rating = StarRating(on_change=on_rating_change)
    comentario = ft.TextField(
        label="Conte-nos sua experiência (opcional)",
        multiline=True,
        min_lines=3,
        max_lines=5,
        width=360,
    )

    # ---------- Envio ----------
    def enviar_click(e=None):
        global avaliacao_enviada
        if rating.rating == 0:
            snack = ft.SnackBar(
                content=ft.Text("⚠️ Selecione uma avaliação!", color="white"),
                bgcolor=ft.Colors.RED_600,
            )
        else:
            avaliacao_enviada = rating.rating
            snack = ft.SnackBar(
                content=ft.Text(
                    f"✅ Avaliação {rating.rating} estrela{'s' if rating.rating > 1 else ''} enviada!",
                    color="white",
                ),
                bgcolor=ft.Colors.GREEN_600,
            )
            comentario.value = ""
            rating.rating = 0
            for star in rating.stars:
                star.icon = "star_outline"
            nota_text.value = ""

        page.snack_bar = snack
        page.snack_bar.open = True
        page.update()

    # ---------- Tema ----------
    def aplicar_tema():
        if page.theme_mode == ft.ThemeMode.DARK:
            page.bgcolor = ft.Colors.GREY_900
            appbar.bgcolor = ft.Colors.GREY_900
        else:
            page.bgcolor = ft.Colors.GREY_100
            appbar.bgcolor = ft.Colors.BLUE_100
        page.update()

    def mudar_tema(e=None):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
            page.theme = ft.Theme(color_scheme_seed=ft.Colors.BLUE)
        else:
            page.theme_mode = ft.ThemeMode.DARK
            page.theme = ft.Theme(color_scheme_seed=ft.Colors.CYAN)
        aplicar_tema()

    # ---------- AppBar ----------
    appbar = ft.AppBar(
        title=ft.Text("Feedback", size=20, weight=ft.FontWeight.BOLD, color="white"),
        center_title=True,
        bgcolor=ft.Colors.GREY_900,
        leading=ft.IconButton(
            ft.Icons.ARROW_BACK,
            icon_color="white",
            tooltip="Voltar",
            on_click=voltar_home,
        ),
        actions=[
            ft.IconButton(
                ft.Icons.WB_SUNNY_OUTLINED,
                icon_color="white",
                tooltip="Alternar tema",
                on_click=mudar_tema,
            ),
            ft.PopupMenuButton(
                items=[
                    ft.PopupMenuItem(text="ACESSIBILIDADE", icon="ACCESSIBILITY", on_click=clicou_menu),
                    ft.PopupMenuItem(text="CONFIGURAÇÕES", icon="SETTINGS_OUTLINED", on_click=clicou_menu),
                    ft.PopupMenuItem(text="SUPORTE", icon="HELP_OUTLINE_ROUNDED", on_click=clicou_menu),
                    ft.PopupMenuItem(),
                    ft.PopupMenuItem(text="SAIR", icon="CLOSE_ROUNDED", on_click=clicou_menu),
                ]
            ),
        ],
    )

    conteudo = ft.Column(
        [
            texto_avaliacao,
            rating,
            nota_text,
            comentario,
            ft.ElevatedButton(
                "Enviar",
                icon="send",
                on_click=enviar_click,
                bgcolor=ft.Colors.BLUE_600,
                color=ft.Colors.WHITE,
                width=180,
                height=50,
            ),
        ],
        spacing=20,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )

    page.views.clear()
    page.views.append(
        ft.View(
            route="/suporte",
            controls=[
                appbar,
                ft.Container(content=conteudo, expand=True, alignment=ft.alignment.center, padding=20),
            ],
        )
    )
    aplicar_tema()
    page.update()


# ---------- Tela Home ----------
def home_view(page: ft.Page):
    page.clean()
    texto_avaliacao = ft.Text(
        f"Avaliação enviada: {avaliacao_enviada} estrela{'s' if avaliacao_enviada > 1 else ''}",
        size=20,
        weight="bold",
        color=ft.Colors.WHITE,
    )

    container_avaliacao = ft.Container(
        texto_avaliacao, padding=20, bgcolor=ft.Colors.GREY_800, border_radius=10
    )

    botao = ft.ElevatedButton(
        "Avaliar novamente",
        on_click=lambda _: feedback_view(page),
        bgcolor=ft.Colors.BLUE_600,
        color=ft.Colors.WHITE,
        width=180,
        height=50,
    )

    header = ft.Container(
        ft.Text("🏠 Home", size=28, weight="bold", color=ft.Colors.WHITE),
        alignment=ft.alignment.center,
        padding=20,
    )

    def aplicar_tema():
        if page.theme_mode == ft.ThemeMode.DARK:
            page.bgcolor = ft.Colors.GREY_900
            header.bgcolor = ft.Colors.GREY_800
            texto_avaliacao.color = ft.Colors.WHITE
        else:
            page.bgcolor = ft.Colors.GREY_100
            header.bgcolor = ft.Colors.BLUE_100
            texto_avaliacao.color = ft.Colors.BLACK
        page.update()

    aplicar_tema()

    page.views.clear()
    page.views.append(
        ft.View(
            route="/",
            controls=[header, container_avaliacao, botao],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            vertical_alignment=ft.MainAxisAlignment.CENTER,
        )
    )
    page.update()


# ---------- Função principal ----------
def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.CYAN)
    home_view(page)


ft.app(target=main)
