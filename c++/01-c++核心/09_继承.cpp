#include <iostream>
#include <string>

class Robot {
private:
    std::string name;

public:
    Robot(std::string n) {
        name = n;
    }

    void powerOn() {
        std::cout << "上电成功" << std::endl;
    }

};

class ArmRobot: public Robot {
public:
    ArmRobot(std::string n): Robot(n) {
        
    }
};

int main() {


    return 0;
}