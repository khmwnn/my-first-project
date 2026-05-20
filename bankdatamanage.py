# 构造方法：初始化账户信息，包含密码
class BankAccount:
    def __init__(self, account_id, name, password, balance=0):
        self.account_id = account_id  # 账号(公开)
        self.name = name  # 姓名(公开)
        self.__balance = balance  # 余额(私有)
        self.__password = password  # 密码(私有)

    def show_balance(self, input_pwd):
        if input_pwd == self.__password:
            print(f"余额: {self.__balance}")  # 验证通过
        else:
            print("密码错误，拒绝访问")

    # 方法：存款
    def deposit(self, money):
        if money > 0:
            self.__balance += money
            print(f"存款成功！存入{money}元")
        else:
            print("存款金额必须大于0")

    # 方法：取款，需要验证密码
    def withdraw(self, password, money):
        if password != self.__password:
            print("密码错误，取款失败")
            return
        elif money <= 0 or money > self.__balance:
            print("金额异常或余额不足")
        else:
            self.__balance -= money
            print(f"取款{money}元成功")

    # 方法：修改密码
    def change_password(self, old_pwd, new_pwd):
        if old_pwd == self.__password:
            self.__password = new_pwd
            print("密码修改成功")
        else:
            print("原密码错误，修改失败")

    # 静态方法：验证密码复杂度（示例）
    @staticmethod
    def is_strong_password(pwd):
        if len(pwd) >= 6 and any(c.isdigit() for c in pwd) :
            print("当前密码强度强")
        else:
            print("当前密码强度较弱，建议修改")



# 主程序入口，执行功能测试
if __name__ == "__main__":
    # 1. 初始化账户，余额1000元，密码"123456"
    acc = BankAccount("6223001", "张三", "123456", 1000)

    # 2-5. 核心功能测试：查余额 / 存500 / 取300 / 再查余额
    acc.show_balance("123456")
    acc.deposit(500)
    acc.withdraw("123456", 300)
    acc.show_balance("123456")

    # 6-7. 边界测试：错误密码取款 / 修改密码
    acc.withdraw("654321", 100)
    acc.change_password("123456", "654321")
    BankAccount.is_strong_password('12345')