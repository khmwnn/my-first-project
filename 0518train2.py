# 1. 定义父类 Shape
class Shape:
    def get_area(self):
        # 默认返回 0
        return 0


# 2. 定义子类 Square（继承 Shape）
class Square(Shape):
    def __init__(self, side):
        self.side = side  # 添加 side 属性

    def get_area(self):
        # 重写 get_area，实现正方形面积计算
        return self.side * self.side


# 3. 定义子类 Circle（继承 Shape）
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius  # 添加 radius 属性

    def get_area(self):
        # 重写 get_area，实现圆面积计算
        return 3.14 * self.radius * self.radius


# 4. 实现计算总面积的函数
def calculate_total_area(shapes):
    total = 0
    # 利用多态，统一调用不同对象的 get_area()
    for shape in shapes:
        total += shape.get_area()
    return total


# 5. 按题目示例创建对象并测试
if __name__ == "__main__":
    # 假设正方形边长为 4，圆半径为 2
    square = Square(4)
    circle = Circle(2)

    # 创建包含两个对象的列表
    shape_list = [square, circle]

    # 计算并打印总面积
    total_area = calculate_total_area(shape_list)
    print(f"总面积: {total_area:.2f}")