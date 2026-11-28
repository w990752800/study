#include <iostream>

class Robot {
public:
    Robot() {
        std::cout << "开始" << std::endl;
    }

    ~Robot() {
        std::cout << "结束" << std::endl;
    }
};

int main() {
    Robot robot;
    return 0;
}