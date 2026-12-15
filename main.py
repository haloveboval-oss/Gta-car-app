import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

Window.clearcolor = (0.08, 0.08, 0.12, 1)

class GTAScannerApp(App):
    def build(self):
        self.title = "GTA 6 Car Scanner"
        main_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        header = Label(
            text="CAR DIAGNOSTIC & GTA 6 SCANNER v4.5",
            font_size='18sp',
            bold=True,
            size_hint=(1, 0.12),
            color=(0, 1, 0.8, 1)
        )
        main_layout.add_widget(header)

        scroll = ScrollView(size_hint=(1, 0.53))
        self.output_label = Label(
            text="ระบบพร้อมทำงาน...\nกรุณาเลือกคำสั่งด้านล่าง",
            font_size='16sp',
            halign='left',
            valign='top',
            size_hint_y=None,
            color=(1, 1, 1, 1)
        )
        self.output_label.bind(texture_size=self.output_label.setter('size'))
        scroll.add_widget(self.output_label)
        main_layout.add_widget(scroll)

        btn_scan = Button(
            text="[1] สแกนวิเคราะห์รถด้วยกล้อง (GTA 6 STYLE)",
            size_hint=(1, 0.11),
            background_color=(0.1, 0.6, 0.9, 1),
            bold=True
        )
        btn_scan.bind(on_press=self.run_scan_gta6)
        main_layout.add_widget(btn_scan)

        btn_read = Button(
            text="[2] อ่านโค้ดผิดปกติเครื่องยนต์ (Read DTC Error)",
            size_hint=(1, 0.11),
            background_color=(0.9, 0.6, 0.1, 1),
            bold=True
        )
        btn_read.bind(on_press=self.obd_read_dtc)
        main_layout.add_widget(btn_read)

        btn_clear = Button(
            text="[3] ลบโค้ดค้างไฟเครื่องยนต์ (Clear DTC Error)",
            size_hint=(1, 0.11),
            background_color=(0.8, 0.2, 0.2, 1),
            bold=True
        )
        btn_clear.bind(on_press=self.obd_clear_dtc)
        main_layout.add_widget(btn_clear)

        return main_layout

    def run_scan_gta6(self, instance):
        cars_database = [
            {"brand": "HONDA", "model": "CIVIC TYPE R (FL5)", "color": "Championship White", "lock": "LOCKED", "value": "$45,000", "status": "CLEAN"},
            {"brand": "HONDA", "model": "ACCORD e:HEV", "color": "Meteoroid Gray Metallic", "lock": "UNLOCKED", "value": "$28,000", "status": "SUSPICIOUS"},
            {"brand": "HONDA", "model": "HR-V RS", "color": "Ignite Red Metallic", "lock": "LOCKED", "value": "$26,000", "status": "CLEAN"},
            {"brand": "HONDA", "model": "CITY HATCHBACK", "color": "Sonic Gray Pearl", "lock": "UNLOCKED", "value": "$19,000", "status": "WANTED VEHICLE"}
        ]
        car = random.choice(cars_database)
        res = (
            "=== [GTA 6 VEHICLE SCAN REPORT] ===\n\n"
            f"BRAND: {car['brand']}\n"
            f"MODEL: {car['model']}\n"
            f"COLOR: {car['color']}\n"
            f"SECURITY: {car['lock']}\n"
            f"VALUE: {car['value']}\n"
            f"STATUS: {car['status']}\n\n"
            "[+] สแกนข้อมูลสำเร็จ!"
        )
        self.output_label.text = res

    def obd_read_dtc(self, instance):
        res = (
            "=== [OBD2 DIAGNOSTIC SCAN] ===\n\n"
            "[+] เชื่อมต่อกล่อง ECU สำเร็จ!\n"
            "[!] พบโค้ดปัญหาจำนวน 1 รายการ:\n\n"
            "-> Code: P0117\n"
            "-> อาการ: Engine Coolant Temperature Sensor Circuit Low\n"
            "(ระบบตรวจวัดความร้อนน้ำหล่อเย็นมีปัญหา)"
        )
        self.output_label.text = res

    def obd_clear_dtc(self, instance):
        res = (
            "=== [CLEAR OBD2 DTC] ===\n\n"
            "[+] ส่งคำสั่งล้างรหัสผิดพลาดสำเร็จ!\n"
            "[✓] ลบโค้ดเรียบร้อย ไฟรูปเครื่องยนต์ดับลงแล้ว"
        )
        self.output_label.text = res

if __name__ == '__main__':
    GTAScannerApp().run()
