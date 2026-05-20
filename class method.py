class Rectangle:
    # 类属性：所有实例共享
    count = 0

    def __init__(self, width, height):
        # 实例属性：每个对象自己的具体属性
        self.width = width
        self.height = height
        Rectangle.count += 1  # 每创建一个实例，类属性count+1

    # -------------------------- 1. 实例方法 --------------------------
    def get_area(self):
        """实例方法：访问对象自己的宽和高，计算面积"""
        return self.width * self.height

    def get_perimeter(self):
        """实例方法：访问对象自己的宽和高，计算周长"""
        return 2 * (self.width + self.height)

    # -------------------------- 2. 类方法 --------------------------
    @classmethod
    def create_square(cls, side):
        """类方法：创建正方形（宽高相等的矩形），只能访问类属性"""
        return cls(side, side)  # cls就是Rectangle类本身

    @classmethod
    def get_instance_count(cls):
        """类方法：获取已创建的实例总数"""
        return cls.count

    # -------------------------- 3. 静态方法 --------------------------
    @staticmethod
    def is_valid_size(width, height):
        """静态方法：工具函数，判断宽高是否为正数，不访问任何属性"""
        return width > 0 and height > 0


# ======================== 调用测试 ========================
if __name__ == "__main__":
    # 1. 实例方法调用
    rect = Rectangle(5, 3)
    print("=== 实例方法 ===")
    print(f"矩形面积: {rect.get_area()}")
    print(f"矩形周长: {rect.get_perimeter()}")

    # 2. 类方法调用（类/对象都能调用）
    print("\n=== 类方法 ===")
    square = Rectangle.create_square(4)  # 用类调用
    print(f"正方形面积: {square.get_area()}")
    print(f"已创建实例数: {Rectangle.get_instance_count()}")  # 用类调用

    # 3. 静态方法调用（类/对象都能调用）
    print("\n=== 静态方法 ===")
    print(f"宽高是否合法(5,3): {Rectangle.is_valid_size(5,3)}")  # 用类调用
    print(f"宽高是否合法(-1,3): {rect.is_valid_size(-1,3)}")      # 用对象调用