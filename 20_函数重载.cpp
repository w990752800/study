#include <iostream>

// 第一个 add 函数：接收两个 int 参数
int add(int a, int b)
{
    return a + b;
}

// 第二个 add 函数：接收两个 double 参数
double add(double a, double b)
{
    return a + b;
}

int main()
{
    std::cout << "add(1, 2) = " << add(1, 2) << std::endl;
    std::cout << "add(1.5, 2.5) = " << add(1.5, 2.5) << std::endl;

    return 0;
}