

from manajemen_kas import ManajemenKas
from menu import Menu


def main():
    manajemen_kas = ManajemenKas()
    menu = Menu(manajemen_kas)
    menu.jalankan()


if __name__ == "__main__":
    main()
