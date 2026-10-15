#include <iostream>

int main() {

    auto a = 10;
    auto b = 3;

    std::cout << a++ << std::endl;
    std::cout << ++a << std::endl;

    std::cout << b-- << std::endl;
    std::cout << --b << std::endl;

    return 0;
}