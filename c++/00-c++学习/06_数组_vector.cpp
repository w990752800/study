#include <iostream>
#include <vector>

int main() {
    // 固定长度
    int arr[3] = {1,2,3};
    std::cout << arr[0] << std::endl;

    // 动态数组
    std::vector<int> nums = {1,2,3};

    nums.push_back(1);

    for(int value : nums) {
        std::cout << value << std::endl;
    }

    return 0;
}