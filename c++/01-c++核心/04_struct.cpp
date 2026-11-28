#include <iostream>
#include <string>

struct Robot {
    std::string name;
    int battery;
    bool enabled;
};

int main() {
    Robot robot = { "jaka", 10, true };

    std::cout << robot.name << std::endl;
    std::cout << robot.battery << std::endl;
    std::cout << robot.enabled << std::endl;

    return 0;
}