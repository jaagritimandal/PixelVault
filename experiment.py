from pixelvault.image_handler import load_image, get_pixel_channels

image = load_image("samples/test.png")
print("Dimensions:", image.size)
print("Mode:", image.mode)
print("First pixel:", get_pixel_channels(image, 0, 0))
