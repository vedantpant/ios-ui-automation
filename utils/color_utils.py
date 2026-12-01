from io import BytesIO

from PIL import Image


def get_center_rgb(element):
    screenshot = element.screenshot_as_png

    image = Image.open(
        BytesIO(screenshot)
    ).convert("RGB")

    center_x = image.width // 2
    center_y = image.height // 2

    return image.getpixel(
        (center_x, center_y)
    )

def is_green(rgb):
    red, green, blue = rgb

    return (
        green > red
        and green > blue
        and green > 150
    )

def is_yellow(rgb):
    red, green, blue = rgb

    return (
        red > 150
        and green > 120
        and blue < 100
    )


def is_red(rgb):
    red, green, blue = rgb

    return (
        red > 180
        and red > green
        and red > blue
    )