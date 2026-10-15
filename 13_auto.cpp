#include <iostream>

int main() {
    auto a = 1;
    auto b = 1.2;
    auto c = 1.3f;

    auto d = 'c';

    auto e = "xxx";
    auto f = true;


    std::cout << typeid(a).name() << std::endl;
    std::cout << typeid(b).name() << std::endl;
    std::cout << typeid(c).name() << std::endl;
    std::cout << typeid(d).name() << std::endl;
    std::cout << typeid(e).name() << std::endl;
    std::cout << typeid(f).name() << std::endl;


    return 0;
}