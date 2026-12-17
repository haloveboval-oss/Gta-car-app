import random
import os
import traceback
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.core.text import LabelBase

Window.clearcolor = (0.08, 0.08, 0.12, 1)

# ตรวจสอบและลงทะเบียนฟอนต์ภาษาไทยอัตโนมัติ (ถ้ามีไฟล์ฟอนต์ในเครื่องหรือโฟลเดอร์แอป)
FONT_NAME = 'Roboto'
for font_path in ['NotoSansThai-Regular.ttf', '/system/fonts/NotoSansThai-Regular.ttf', '/system/fonts/DroidSansThai.ttf']:
    if os.path.exists(font_path):
        LabelBase.register(name='ThaiFont', fn_regular=font_path)
        FONT_NAME = 'ThaiFont'
        break

class GTAScannerApp(App):
    def build(self):
        self.title = "GTA 6 Car Scanner"
        main_layout = BoxLayout(orientation='vertical', padding=15, spacing=10)

        header = Label(
            text="CAR DIAGNOSTIC & GTA 6 SCANNER",
            font_size='18sp',
            font_name=FONT_NAME,
            bold=True,
            size_hint=(1, 0.12),
            color=(0, 1, 0.8, 1)
        )
        main_layout.add_widget(header)

        scroll = ScrollView(size_hint=(1, 0.55))
        self.output_label = Label(
            text="ระบบพร้อมทำงาน...\nกรุณาเลือกคำสั่งด้านล่างเพื่อเริ่มการสแกน",
            font_size='16sp',
            font_name=FONT_NAME,
            halign='left',
            valign='top',
            size_hint_y=None,
            color=(1, 1, 1, 1)
        )
        self.output_label.bind(
            width=lambda *x: setattr(self.output_label, 'text_size', (self.output_label.width, None)),
            texture_size=lambda *x: setattr(self.output_label, 'height', self.output_label.texture_size[1])
        )
        scroll.add_widget(self.output_label)
        main_layout.add_widget(scroll)

        btn_scan = Button(
            text="[1] สแกนวิเคราะห์รถด้วยกล้อง (GTA 6 AI)",
            font_name=FONT_NAME,
            size_hint=(1, 0.11),
            background_color=(0.1, 0.6, 0.9, 1),
            bold=True
        )
        btn_scan.bind(on_press=self.run_scan_vehicle)
        main_layout.add_widget(btn_scan)

        btn_read = Button(
            text="[2] อ่านโค้ดผิดปกติเครื่องยนต์ (Read DTC)",
            font_name=FONT_NAME,
            size_hint=(1, 0.11),
            background_color=(0.9, 0.6, 0.1, 1),
            bold=True
        )
        btn_read.bind(on_press=self.obd_read_dtc)
        main_layout.add_widget(btn_read)

        btn_clear = Button(
            text="[3] ล้างโค้ดไฟโชว์เครื่องยนต์ (Clear DTC)",
            font_name=FONT_NAME,
            size_hint=(1, 0.11),
            background_color=(0.8, 0.2, 0.2, 1),
            bold=True
        )
        btn_clear.bind(on_press=self.obd_clear_dtc)
        main_layout.add_widget(btn_clear)

        return main_layout

    def run_scan_vehicle(self, instance):
        cars = [
            {"brand": "Grotti", "model": "Turismo Omaggio", "color": "Rosso Corsa Red", "lock": "Level 5 Biometric", "value": "$2,845,000", "status": "CLEAN / NO TRACKER"},
            {"brand": "Pegassi", "model": "Torero XO", "color": "Giallo Orion Yellow", "lock": "Level 4 Encrypted", "value": "$2,890,000", "status": "GPS TRACKER DETECTED"},
            {"brand": "Pfister", "model": "Comet S2 Cabrio", "color": "Vice City Teal", "lock": "Level 3 Digital", "value": "$1,797,000", "status": "CLEAN / READY"},
            {"brand": "Bravado", "model": "Banshee GTS", "color": "Midnight Blue", "lock": "Level 4 Smart Key", "value": "$1,989,500", "status": "ALARM ARMED"}
        ]
        car = random.choice(cars)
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
            "[!] พบโค้ดปัญหาจำนวน 1 รายการ:\n"
            "-> Code: P0117\n"
            "-> อาการ: Engine Coolant Temperature\n"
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
    try:
        GTAScannerApp().run()
    except Exception:
        from kivy.base import runTouchApp
        err_msg = "APP ERROR:\n" + traceback.format_exc()
        err_label = Label(text=err_msg, font_size='13sp', halign='left', valign='top', color=(1, 0.3, 0.3, 1))
        err_label.bind(width=lambda *x: setattr(err_label, 'text_size', (err_label.width, None)))
        runTouchApp(err_label)
