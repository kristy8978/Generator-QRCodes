from qrcode import *
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from time import *
from tkinter import *
from tkinter import messagebox as mb
from tkinter.ttk import Combobox as cb


root = Tk()

root.geometry("500x400+700+350")
root.resizable(False, False)
root["bg"] = "darkgreen"
root.title('QRCode generate')
root.iconbitmap("QR-Codes/Icon/icon.ico")


def qrGenerate(data, name, Img, Roll, vers, size):
    imgs = str(Img)
    if data == "Введите-URL!":
        mb.showerror(title = "Ошибка",
                     message = "Вы не ввели ссылку!\nВведите ссылку и повторите действие!")
    else:
        if name == "Введите-название-QR-кода!":
            mb.showerror(title = "Ошибка",
                         message = "Вы не ввели название!\nВведите название и повторите действие!")
        else:
            if Roll == 1:
                if imgs != "Введите-путь-к-изображению!":
                    qr = QRCode(version = vers,
                                error_correction = ERROR_CORRECT_H,
                                box_size = size)
                    qr.add_data(data)
                    qr.make(fit = True)
                    img = qr.make_image(image_factory = StyledPilImage, 
                                        embedded_image_path = imgs, 
                                        module_drawer = RoundedModuleDrawer(radius_ratio = 0.6)) #module_drawer=RoundedModuleDrawer() - закругленный
                    sleep(2)
                    img.show()
                    img.save(f'QR-Codes/{name}.png') #_internal/
                else:
                    qr = QRCode(version = vers,
                                error_correction = ERROR_CORRECT_H,
                                box_size = size)
                    qr.add_data(data)
                    qr.make(fit = True)
                    img = qr.make_image(image_factory = StyledPilImage,
                                        module_drawer = RoundedModuleDrawer(radius_ratio = 0.6))
                    sleep(2)
                    img.show()
                    img.save(f'QR-Codes/{name}.png')
            else:
                if imgs != "Введите-путь-к-изображению!":
                    qr = QRCode(version = vers,
                                error_correction = ERROR_CORRECT_H,
                                box_size = size)
                    qr.add_data(data)
                    qr.make(fit = True)
                    img = qr.make_image(image_factory = StyledPilImage,
                                        embedded_image_path = imgs)
                    sleep(2)
                    img.show()
                    img.save(f'QR-Codes/{name}.png') #_internal/
                else:
                    qr = QRCode(version = vers,
                                error_correction = ERROR_CORRECT_H,
                                box_size = size)
                    qr.add_data(data)
                    qr.make(fit = True)
                    img = qr.make_image()
                    sleep(2)
                    img.show()
                    img.save(f'QR-Codes/{name}.png')


URL = StringVar(value = "Введите-URL!")
FileImg = StringVar(value = "Введите-путь-к-изображению!")
Name = StringVar(value = "Введите-название-QR-кода!")
rbtn_value = IntVar(value = 0)


mb.showwarning(title = "Пояснение!",
               message = "* - обязательные поля")

Label(root,
      text = "Выберите кол-во пикселей",
      background = "darkgreen",
      foreground = "white").place(x = 255, y = 146)

Label(root,
      text = "Выберите размер QR-кода",
      background = "darkgreen",
      foreground = "white").place(x = 95, y = 146)

Radiobutton(root,
            activebackground = "darkgreen",
            background = "darkgreen",
            selectcolor = "darkgreen",
            text = "Закругленный",
            value = 1,
            variable = rbtn_value,
            fg = "white").place(x = 260, y = 100)

Radiobutton(root,
            activebackground = "darkgreen",
            background = "darkgreen",
            selectcolor = "darkgreen",
            text = "Квадратный",
            value = 0,
            variable = rbtn_value,
            fg = "white").place(x = 140, y = 100)

lable = Label(root,
              text = "QR-код сохраняется в папку программы!",
              bg = "darkgreen",
              font = ("Console", 12, "bold"),
              fg = "white")

box_size = cb(root,
              width = 20,
              state = "readonly",
              values = ([i for i in range(1, 21)]))


versions = cb(root,
              width = 20,
              state = "readonly",
              values = ([i for i in range(1, 41)]))

enter = Entry(root,
              width = 50,
              textvariable = URL,
              bg = "darkgreen",
              fg = "white")

name = Entry(root,
              width = 50,
              textvariable = Name,
              bg = "darkgreen",
              fg = "white")

img = Entry(root,
            width = 50,
            textvariable = FileImg,
            bg = "darkgreen",
            fg = "white")

btn = Button(root,
             width = 11,
             height = 1,
             text = "Сгенерировать",
             command = lambda: qrGenerate(enter.get(),
                                          name.get(),
                                          img.get(),
                                          rbtn_value.get(),
                                          versions.get(),
                                          box_size.get()),
             bg = "darkgreen",
             fg = "white")

Label(root,
      text = "*",
      background = "darkgreen",
      font = ("Console", 15, "bold"),
      foreground = "red").place(x = 85, y = 170)

Label(root,
      text = "*",
      background = "darkgreen",
      font = ("Console", 15, "bold"),
      foreground = "red").place(x = 245, y = 170)

Label(root,
      text = "*",
      background = "darkgreen",
      font = ("Console", 15, "bold"),
      foreground = "red").place(x = 85, y = 240)

Label(root,
      text = "*",
      background = "darkgreen",
      font = ("Console", 15, "bold"),
      foreground = "red").place(x = 85, y = 320)

versions.current(3)
box_size.current(7)

btn.place(x = 210, y = 365)
enter.place(x = 100, y = 320)
img.place(x = 100, y = 280)
name.place(x = 100, y = 240)
lable.place(x = 90, y = 30)
versions.place(x = 100, y = 170)
box_size.place(x = 260, y = 170)


root.mainloop()

