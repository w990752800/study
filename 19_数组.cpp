#include <iostream>

int main()
{
    int arr[5];
    arr[0] = 1;
    arr[1] = 2;
    arr[2] = 3;
    arr[3] = 4;
    arr[4] = 5;

    // std::cout << arr << std::endl; // 输出数组首元素的地址
    // std::cout << *arr << std::endl; // 输出数组首元素的值
    // std::cout << arr[0] << std::endl; // 输出数组首元素的值

    int arr1[4] = {1, 2, 3, 4}; // 定义并初始化数组
    // std::cout << arr1[2] << std::endl; // 输出数组的第三个元素的值


    std::cout << "数组的长度为: " << sizeof(arr) << std::endl; // 输出数组的长度
    std::cout << "数组的长度为: " << sizeof(arr[0]) << std::endl; // 输出数组的长度
    std::cout << "数组的长度为: " << sizeof(arr) / sizeof(arr[0]) << std::endl; // 输出数组的长度


    // 循环
    for (int i = 0; i < sizeof(arr) / sizeof(arr[0]); ++i)
    {
        std::cout << arr[i] << std::endl;
    }

    return 0;
}