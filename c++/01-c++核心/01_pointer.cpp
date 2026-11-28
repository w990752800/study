// 指针
#include <iostream>

int main() {
    int a = 10;
    int* p = &a;

    std::cout << a << std::endl;
    std::cout << p << std::endl;
    std::cout << *p << std::endl;

    *p = 20;

    std::cout << a << std::endl;

    return 0;
}