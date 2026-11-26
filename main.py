
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.core.window import Window

Window.clearcolor = (0.035, 0.045, 0.065, 1)


class OmegaWiFi(App):

    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="[b]OMEGA WIFI SECURITY[/b]",
            markup=True,
            font_size=25,
            size_hint_y=0.18
        )

        subtitle = Label(
            text="Wireless Network Security Assistant",
            font_size=13,
            size_hint_y=0.10
        )

        root.add_widget(title)
        root.add_widget(subtitle)

        check_btn = Button(
            text="SECURITY CHECKLIST",
            size_hint_y=0.16,
            background_normal="",
            background_color=(0.75, 0.12, 0.16, 1)
        )
        check_btn.bind(on_press=self.show_checklist)

        guide_btn = Button(
            text="SECURITY GUIDE",
            size_hint_y=0.16
        )
        guide_btn.bind(on_press=self.show_guide)

        about_btn = Button(
            text="ABOUT OMEGA",
            size_hint_y=0.16
        )
        about_btn.bind(on_press=self.show_about)

        root.add_widget(check_btn)
        root.add_widget(guide_btn)
        root.add_widget(about_btn)

        root.add_widget(Label(
            text="OMEGA SECURITY PROJECT",
            font_size=11,
            size_hint_y=0.12
        ))

        return root

    def show_checklist(self, instance):
        self.popup(
            "Security Checklist",
            "Check your own router:\n\n"
            "- Use WPA2-AES or WPA3.\n"
            "- Set a strong Wi-Fi password.\n"
            "- Change the router admin password.\n"
            "- Update router firmware.\n"
            "- Disable WPS if not needed."
        )

    def show_guide(self, instance):
        self.popup(
            "Security Guide",
            "Omega helps you learn about "
            "wireless network security "
            "and protect your own network."
        )

    def show_about(self, instance):
        self.popup(
            "About Omega",
            "Omega WiFi Security\n"
            "Version 1.0\n\n"
            "Personal Wi-Fi security assistant."
        )

    def popup(self, title, message):
        content = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        content.add_widget(Label(text=message))

        close = Button(
            text="CLOSE",
            size_hint_y=0.25
        )

        popup = Popup(
            title=title,
            content=content,
            size_hint=(0.88, 0.65)
        )

        close.bind(on_press=popup.dismiss)
        content.add_widget(close)
        popup.open()


if __name__ == "__main__":
    OmegaWiFi().run()
  
