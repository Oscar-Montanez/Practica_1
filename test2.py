import qrcode
img = qrcode.make('youtube.com')
type(img)  # qrcode.image.pil.PilImage
img.save("Youtube.png")