#include <iostream>

int main() {

    int i = 10;
    int& ref_i = i; // 引用必须初始化

    std::cout << "i= " << i << std::endl;

    ref_i = 20; // 通过引用修改原变量的值

    std::cout << "i= " << i << std::endl;



    return 0;
}