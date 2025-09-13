import qrcode
name = input("Enter your nmae: ")
img = qrcode.make(name)
type(img)  # qrcode.image.pil.PilImage
img.save(f"{name}.png")
