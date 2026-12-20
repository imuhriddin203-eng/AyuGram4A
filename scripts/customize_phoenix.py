import os
import re
from PIL import Image

# 1. ILOVA NOMINI "Phoenix" GA O'ZGARTIRISH (Barcha strings.xml fayllarda)
def rename_app():
    res_dir = "TMessagesProj/src/main/res"
    for root, dirs, files in os.walk(res_dir):
        for file in files:
            if file == "strings.xml":
                filepath = os.path.join(root, file)
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                
                # AppName va AyuGram yozuvlarini Phoenix ga almashtirish
                content = re.sub(r'(<string name="AppName[^"]*">)[^<]+(</string>)', r'\1Phoenix\2', content)
                content = content.replace("AyuGram4A", "Phoenix").replace("AyuGram", "Phoenix")
                
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)
    print("✅ Ilova nomlari Phoenix ga o'zgartirildi.")

# 2. IKONKANI BARCHA O'LCHAMLARGA MOSLAB JOYLASHTIRISH
def replace_icons():
    icon_path = "custom/icon.png"
    if not os.path.exists(icon_path):
        print("⚠️ custom/icon.png topilmadi, standart ikonka qoldirildi.")
        return

    sizes = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }

    img = Image.open(icon_path).convert("RGBA")
    res_base = "TMessagesProj/src/main/res"

    for folder, size in sizes.items():
        target_dir = os.path.join(res_base, folder)
        if os.path.exists(target_dir):
            resized = img.resize((size, size), Image.Resampling.LANCZOS)
            for name in ["ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"]:
                target_file = os.path.join(target_dir, name)
                if os.path.exists(target_file):
                    resized.save(target_file, "PNG")
    print("✅ Phoenix ikonkasi barcha mipmap papkalarga joylandi.")

# 3. LIQUID GLASS DIZAYNINI QO'LLASH
def apply_liquid_glass():
    theme_file = "TMessagesProj/src/main/java/org/telegram/ui/ActionBar/Theme.java"
    if os.path.exists(theme_file):
        with open(theme_file, "r", encoding="utf-8") as f:
            code = f.read()

        # Shaffof oyna va Liquid Glass rang palitrasi o'zgarishlari
        replacements = {
            "0xff1c2733": "0xcc0d1117",  # Chuqur shaffof tungi fon
            "0xff151e27": "0xb3161b22",  # Xabar pufakchalari shaffofligi
            "0xff222e3c": "0x9921262d",  # Yuqori panel (ActionBar) glass effekti
            "0xff64b5ef": "0xff00ff88",  # Asosiy urg'u rangi (Neon/Glass aksent)
        }
        for old_hex, new_hex in replacements.items():
            code = code.replace(old_hex, new_hex)

        with open(theme_file, "w", encoding="utf-8") as f:
            f.write(code)
        print("✅ Liquid Glass ranglar va shaffoflik Theme.java ga qo'llandi.")
    else:
        print("⚠️ Theme.java yo'li topilmadi, tekshirish kerak.")

if __name__ == "__main__":
    rename_app()
    replace_icons()
    apply_liquid_glass()
