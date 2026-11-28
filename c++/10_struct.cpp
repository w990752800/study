#include <iostream>

enum class asset_type {a, b, c};

struct xx {
    int age;
    bool is_active;
    asset_type asset;
};

int main() {

    xx cc;

    cc.age = 1;
    cc.is_active = true;
    cc.asset = asset_type::b;
    
    std::cout << cc.age << std::endl;
    std::cout << cc.is_active << std::endl;
    std::cout << (int) cc.asset << std::endl;

    return 0;
}