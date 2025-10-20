import flet as ft

def suporte_view(page: ft.Page):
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
    page.scroll = "medio"

    # ---------- Cores ----------
    primary_color = ft.Colors.DEEP_ORANGE_300  # cor principal (laranja)
    card_color = ft.Colors.GREY_600            # fundo dos cards / appbar mais escuro

    # ===================================== FUNÇÕES DO MENU =====================================
    def clicou_menu(e):
        item = e.control.text.upper()
        if item == "SUPORTE":
            print("Abrir suporte...")
        elif item == "CONFIGURAÇÕES":
            print("Abrir configurações...")
        elif item == "TEMA":
            mudar_tema(None)
        elif item == "SAIR":
            print("Encerrar aplicação...")

    def mudar_tema(e):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
            page.theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)
        else:
            page.theme_mode = ft.ThemeMode.DARK
            page.theme = ft.Theme(color_scheme_seed=ft.Colors.CYAN)
        print(f"Tema alterado para: {page.theme_mode}")
        page.update()

    # ===================================== FUNÇÕES DOS ELEMENTOS =====================================
    def enviar_click(e):
        if nome.value.strip() and mensagem.value.strip():
            page.open(
                ft.SnackBar(
                    content=ft.Text("Enviado com sucesso!", color="white"),
                    bgcolor="green",
                    duration=2000
                )
            )
            nome.value = ""
            mensagem.value = ""
        else:
            page.open(
                ft.SnackBar(
                    content=ft.Text("Preencha todos os campos!", color="white"),
                    bgcolor="red",
                    duration=2000
                )
            )
        page.update()

    def voltar_home(e):
        page.go("/home")
        # ---------- Campos ----------
    nome = ft.TextField(
        label="Nome de usuário",
        width=350,
        border_color=primary_color,
        focused_border_color=primary_color,
    )
    mensagem = ft.TextField(
        label="Mensagem",
        multiline=True,
        min_lines=4,
        max_lines=8,
        width=350,
        border_color=primary_color,
        focused_border_color=primary_color,
    )
      # ---------- Conteúdo principal ----------
    conteudo = ft.Column(
        [
            ft.Icon(ft.Icons.HELP_OUTLINE_ROUNDED, size=60, color=primary_color),
            ft.Text(
                "feedback",
                size=24,
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "Envie sua dúvida ou solicitação abaixo",
                size=14,
                color=ft.Colors.GREY_400,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Container(height=20),
            nome,
            mensagem,
            ft.ElevatedButton(
                "Enviar",
                on_click=enviar_click,
                bgcolor=primary_color,
                color="black",
                width=200,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
            ),
        ],
        spacing=15,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
    )
    
    # ---------- Layout principal ----------
    return ft.View(
        route="/suporte",
        controls=[
            ft.AppBar(
                title=ft.Text("SUPORTE", size=20, weight=ft.FontWeight.BOLD, color="white"),
                bgcolor=card_color,
                center_title=True,
                leading=ft.IconButton(
                    ft.Icons.ARROW_BACK,
                    icon_color="white",
                    tooltip="Voltar",
                    on_click=voltar_home,
                ),
                actions=[
                    ft.PopupMenuButton(
                        items=[
                            ft.PopupMenuItem(text="TEMA", icon="WB_SUNNY_OUTLINED", on_click=mudar_tema),
                            ft.PopupMenuItem(text="ACESSIBILIDADE", icon="ACCESSIBILITY", on_click=clicou_menu),
                            ft.PopupMenuItem(text="CONFIGURAÇÕES", icon="SETTINGS_OUTLINED", on_click=clicou_menu),
                            ft.PopupMenuItem(text="SUPORTE", icon="HELP_OUTLINE_ROUNDED", on_click=clicou_menu),
                            ft.PopupMenuItem(),
                            ft.PopupMenuItem(text="SAIR", icon="CLOSE_ROUNDED", on_click=clicou_menu),
                        ]
                    ),
                ],
            ),
            ft.Container(
                content=conteudo,
                expand=True,
                alignment=ft.alignment.center,
                padding=20,
            ),
        ],
    )

# ---------- Componente de estrelas ----------
class StarRating(ft.Row):
    def __init__(self, on_change):
        super().__init__()
        self.rating = 0
        self.on_change = on_change
        self.stars = []
        for i in range(1, 6):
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
def suporte_view(page: ft.Page):
    avaliacao_enviada = False

    def clicou_menu(e):
        print(f"Menu: {e.control.text}")

    def voltar_home(e=None):
        page.go("/home")

    # Texto que exibirá a nota selecionada (inicializado para evitar NameError)
    nota_text = ft.Text("0 estrelas", size=16)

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
