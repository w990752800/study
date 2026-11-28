#include <iostream>

int add(int a, int b) {
    return a + b;
}

void hello() {
    std::cout << "hello world" << std::endl;
}

int main() {

    int result = add(1, 2);
    std::cout << result << std::endl;

    hello();

    return 0;
}

