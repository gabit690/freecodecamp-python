from math import sqrt

class Rectangle:

    MAX_PICTURE_SIZE = 50

    def __init__(self, width: int, height: int) -> None:
        self._width = width
        self._height = height

    def set_width(self, width: int) -> None:
        self._width = width

    def set_height(self, height: int) -> None:
        self._height = height

    def get_area(self) -> int:
        return (self._width * self._height)

    def get_perimeter(self) -> int:
        return 2 * (self._width + self._height)

    def get_diagonal(self) -> float:
        return sqrt(pow(self._width, 2) + pow(self._height, 2))

    def get_picture(self) -> str:
        if self._width > self.MAX_PICTURE_SIZE or self._height > self.MAX_PICTURE_SIZE:
            return 'Too big for picture.'
        picture_lines = [("*" * self._width) + "\n" for _ in range(self._height)]
        return "".join(picture_lines)

    def get_amount_inside(self, rectangle: "Rectangle") -> int:
        fits_vertically = self._height // rectangle._height
        fits_horizontally = self._width // rectangle._width
        return fits_horizontally * fits_vertically

    def __repr__(self) -> str:
        return f"Rectangle(width={self._width}, height={self._height})"

class Square(Rectangle):
    def __init__(self, length: int) -> None:
        super().__init__(length, length)

    def set_width(self, length: int) -> None:
        super().set_width(length)
        super().set_height(length)

    def set_height(self, length: int) -> None:
        super().set_width(length)
        super().set_height(length)

    def set_side(self, length: int) -> None:
        super().set_width(length)
        super().set_height(length)

    def __repr__(self) -> str:
        return f"Square(side={self._width})"
