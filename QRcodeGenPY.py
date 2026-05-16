import qrcode
import qrcode.image.svg
import re

# Make By TunaMeow!(TunaRT44 on github) And Gemini AI 

while True:
    # รับคำสั่ง
    raw_input = input("Enter Command -->> t=text type=png/svg c=color // t=text type=png tr=y/n(tr= transparent only PNG): ")

    if not raw_input.strip() or "=" not in raw_input:
        print("ERROR: Try t=text")
        print("<<---------->>")
        continue
    
    try:
        # แก้บัค 1:คำสั่งเอ๋อ
        allowed_keys = {"t", "type", "c", "tr"}

        params = {}
        pattern = r'(\b\w+)=(.*?)(?=\s+\b\w+=|$)'
        matchs = re.findall(pattern, raw_input)

        for key, value in matchs:
                key = key.strip()
                value = value.strip()
                if key in allowed_keys and value:
                    params[key] = value
                else:
                    print(f"ERROR: Invalid or empty parameter '{key}={value}'")

        if "t" not in params:
            print("ERROR: Missing required parameter 't'") # อย่าลืมใส่ t="text" !!! ใส่มั่วไม่ได้!
            print("<<---------->>")
            continue
        # ง่ะ! งง comment ตัวเองง่ะ
        # ดึงค่าจาก dictionary มาใช้ // ไม่มี ให้ใช้ Default เพราะผู้ใช้ไม่ได้ใส่ให้ง่ะ ทำไงได้ เนอะๆ
        text_data = params.get("t", "No Text")
        file_type = params.get("type", "png").lower()
        color_name = params.get("c", "#000000") # ใช้ "สีดำ" เพราะคนทั่วไปคุ่นกับสีนี้ เผื่อเขาลืมใส่ c="color" #c41b3d

        # พื้นหลังใส (แบบพิมพ์เอง)
        transparent_input = params.get("tr", "n").lower()
        #bgC = None if transparent_input == "y" else "white"

        # ตั้งค่า QR Code
        qr = qrcode.QRCode(border=4)
        qr.add_data(text_data)
        qr.make(fit=True)
    
        # สร้าง QR แย้ว!!
        #if file_type == "png":
        #    if transparent_input == "y":
        #        bgCF = (255, 255, 255, 0) # RGBA
        #    else:
        #        bgCF = "white"
        #    
        #    img = qr.make_image(fill_color=color_name, back_color="transparent")
        #     img= img.convert('RGBA')
        #     img.save("QRcode-PNG.png")
        #    status_bg = "Transparent" if transparent_input == "y" else "White"
        #    print(f"QRcode-PNG.png | PNG Color: {color_name} | Background: {status_bg})")
        # ปล่อยไว้! อยากไปยุ่งกับมัน เพราะจำไม่ได้แย้ว ว่ามันทำงานยังไง

        if file_type == "png":
            if transparent_input == "y":
                img = qr.make_image(fill_color=color_name, back_color=(255, 255, 255, 0)).convert('RGBA')
                datas = img.getdata()
                newData = []
                for item in datas:
                    if item[0] == 255 and item[1] == 255 and item[2] == 255:
                        newData.append((255, 255, 255, 0))
                    else:
                        newData.append(item)
                img.putdata(newData)
            else:
                img = qr.make_image(fill_color=color_name, back_color="white")

            img.save("QRcode-PNG.png")
            status_bg = "Transparent" if transparent_input == "y" else "White"
            print(f"Saved QRcode-PNG.png | PNG Color: {color_name} | Background: {status_bg})")
        # เมี้ยว!
        elif file_type == "svg":
            factory = qrcode.image.svg.SvgPathImage 
            img = qr.make_image(image_factory=factory)
            svg_data = img.to_string().decode('utf-8')
            fixed_svg = svg_data.replace('fill="#000000"', f'fill="{color_name}"')

            with open("QRcode-SVG.svg", "w") as f:
                f.write(fixed_svg)

            #img.save("QRcode-SVG.svg")
            print(f"Saved QRcode-SVG.svg | SVG Color: {color_name})")

        else:
            print("ERROR: Please save as png or svg or don't enter 'type='")


    except Exception as e:
        print(f"ERROR: {e} \nTip: Make sure to use format t=text type=png c=red")
    
    print("<<---------->>")