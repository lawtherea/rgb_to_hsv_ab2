# RGB to HSV Image Converter

![Preview GIF](./preview.gif)

This repository contains a Python program that receives an RGB image, converts it to the HSV color space, and allows the user to manipulate and visualize the generated image through a graphical interface.

The project was developed for educational purposes and as an extra-credit assignment for the AB2 assessment of the Computer Graphics course.

## 👥 Students:

- Leila Maria Biggi de Souza Cavalcante
- Wyvian Gabrielly Cavalcante Valenca

## HSV Color Space

HSV stands for:

| Channel | Meaning    | Description                                     |
| ------- | ---------- | ----------------------------------------------- |
| H       | Hue        | Represents the color tone                       |
| S       | Saturation | Represents the intensity or purity of the color |
| V       | Value      | Represents the brightness of the color          |

In OpenCV, the HSV values follow these ranges:

| Channel    | Range in OpenCV |
| ---------- | --------------: |
| Hue        |    `0` to `179` |
| Saturation |    `0` to `255` |
| Value      |    `0` to `255` |

This is different from the traditional HSV model, where Hue usually ranges from `0°` to `360°`.

In OpenCV, the Hue value is divided by 2, so the range becomes `0` to `179`.

## Explanation of the `0`, `2`, and `4` Parameters in Hue

In the manual transformation from **RGB to HSV**, the values of **R**, **G**, and **B** are first normalized between `0` and `1`.

Then, the following values are calculated:

```python
cmax = max(R, G, B)
cmin = min(R, G, B)
delta = cmax - cmin
```

The value of **Hue**, or **color tone**, depends on which channel has the highest value.

The classical formula is:

```python
if delta == 0:
    H = 0
elif cmax == R:
    H = 60 * (((G - B) / delta) % 6)
elif cmax == G:
    H = 60 * (((B - R) / delta) + 2)
elif cmax == B:
    H = 60 * (((R - G) / delta) + 4)
```

The values `0`, `2`, and `4` appear because the HSV color circle is divided into **6 sectors of 60 degrees**.

| Dominant channel | Offset | Base angle |
| ---------------- | -----: | ---------: |
| Red              |    `0` |       `0°` |
| Green            |    `2` |     `120°` |
| Blue             |    `4` |     `240°` |

In other words:

- When **red** is the dominant channel, the color is close to the sector that starts at `0°`.
- When **green** is the dominant channel, the formula adds `2`, because green starts around `120°`, which is `2 × 60`.
- When **blue** is the dominant channel, the formula adds `4`, because blue starts around `240°`, which is `4 × 60`.

After applying the formula, the result is multiplied by `60` to convert the sector value into degrees.

In the traditional HSV model, Hue ranges from `0°` to `360°`.

However, in OpenCV, Hue is stored in the range from `0` to `179`. Therefore, the value in degrees is divided by 2:

```python
H_opencv = H_degrees / 2
```

So:

| Hue in degrees | Hue in OpenCV |
| -------------: | ------------: |
|           `0°` |           `0` |
|         `120°` |          `60` |
|         `240°` |         `120` |
|         `360°` |           `0` |

Since Hue represents a color circle, `360°` returns to `0°`.

## File Description

### `main.py`

This file contains the image processing logic of the program.

### `gui.py`

This file contains the graphical interface of the program.

### `preview.gif`

This file is a gif of the program being used.

## Technologies Used

- Python
- OpenCV
- Pillow
- NumPy
- Tkinter

## Installation

Before running the project, install the required libraries:

```bash
pip install opencv-python pillow numpy
```

## How to Run

Make sure `main.py` and `gui.py` are in the same folder.

Then, run:

```bash
python gui.py
```
