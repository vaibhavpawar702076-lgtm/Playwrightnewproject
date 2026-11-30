from faker import Faker
import random
import string


class RandomDataUtil:

    def __init__(self):
        self.fake = Faker()

    def get_first_name(self) -> str:
        return self.fake.first_name()

    def get_last_name(self) -> str:
        return self.fake.last_name()

    def get_full_name(self) -> str:
        return self.fake.full_name()

    def get_email(self) -> str:
        return self.fake.email()

    def get_phone_number(self) -> str:
        return self.fake.phone_number()

    def get_username(self) -> str:
        return self.fake.user_name()

    def get_password(self,length:int = 10) -> str:
        return self.fake.password(length=length)

















