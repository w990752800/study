// 引用


#include <iostream>

void change(int& value) {
    value = 100;
}

int main() {
    int a = 10;

    change(a);

    std::cout << a << std::endl;

    return 0;
}