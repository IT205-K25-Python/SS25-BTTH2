class NetflixAccount:
    """
    Class NetflixAccount quản lý tài khoản Netflix.
    """

    # Class Attributes
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        """
        Chỉ hiển thị mật khẩu dưới dạng che giấu.
        """
        return "********"

    @password.setter
    def password(self, new_password):
        """
        Kiểm tra mật khẩu mới phải có ít nhất 6 ký tự.
        """
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    @property
    def plan(self):
        """
        Read-only property cho gói cước.
        """
        return self.__plan

    @staticmethod
    def validate_email(email):
        """
        Kiểm tra email hợp lệ.
        """
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        """
        Thêm profile mới nếu chưa vượt quá giới hạn.
        """
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print("Thêm Profile thành công!")

    def upgrade_plan(self, new_plan):
        """
        Nâng cấp gói cước.
        """
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return

        self.__plan = new_plan
        print("Nâng cấp gói cước thành công!")

    def display_info(self):
        """
        Hiển thị thông tin tài khoản.
        """
        print("\n===== ACCOUNT INFORMATION =====")
        print(f"Platform : {NetflixAccount.platform_name}")
        print(f"Email    : {self.email}")
        print(f"Password : {self.password}")
        print(f"Plan     : {self.plan}")

        if len(self.profiles) == 0:
            print("Profiles : []")
        else:
            print("Profiles :")
            for index, profile in enumerate(self.profiles, start=1):
                print(f"{index}. {profile}")


def menu():
    print("""
        ===== NETFLIX ACCOUNT MANAGER =====
            1. Đăng ký tài khoản mới
            2. Xem thông tin tài khoản
            3. Thêm người xem
            4. Nâng cấp gói cước
            5. Cập nhật chính sách Netflix
            6. Thoát chương trình
        ===================================
        Chọn chức năng (1-6): 
        """)


def main():
    current_account = None

    while True:
        menu()

        choice = input("Choose (1-6): ")

        match choice:
            case "1":
                while True:
                    email = input("Enter email: ")

                    if NetflixAccount.validate_email(email):
                        break

                    print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")

                while True:
                    password = input("Enter password: ")

                    try:
                        current_account = NetflixAccount(email)
                        current_account.password = password
                        break

                    except ValueError as e:
                        print(e)

                print("Register successfully!")

            case "2":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    current_account.display_info()

            case "3":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                    continue

                profile_name = input("Enter profile name: ")
                current_account.add_profile(profile_name)

            case "4":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                    continue

                print("""
                        1. Basic
                        2. Standard
                        3. Premium
                    """)

                plan_choice = input("Choose plan: ")

                match plan_choice:
                    case "1":
                        current_account.upgrade_plan("Basic")
                    case "2":
                        current_account.upgrade_plan("Standard")
                    case "3":
                        current_account.upgrade_plan("Premium")
                    case _:
                        print("Lựa chọn không hợp lệ")

            # Update policy
            case "5":
                try:
                    new_limit = int(
                        input("Enter new maximum number of profiles: "))

                    if new_limit <= 0:
                        print("Giới hạn phải lớn hơn 0")
                    else:
                        NetflixAccount.update_max_profiles(new_limit)

                        print(
                            f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}")

                except ValueError:
                    print("Dữ liệu không hợp lệ")

            # Exit
            case "6":
                print("Thank you for using Netflix Account Manager!")
                break

            case _:
                print("Invalid choice!")


main()