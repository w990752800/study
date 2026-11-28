#include <iostream>
#include <string>


class Robot {
private:
    std::string name;
    bool enabled;
    double speed;

public:
    Robot(std::string robotName) {
        name = robotName;
        enabled = false;
        speed = 0;
    }

    void enable() {
        enabled = true;
        std::cout << name << "已使能" << std::endl;
    }

    void move(double value) {
        if(!enabled) {
            std::cout << "机器人未使能" << std::endl;
            return;
        }

        speed = value;
        std::cout << "移动速度为:" << speed << std::endl;
    }

    void stop() {
        speed = 0;
        std::cout << "机器人停止" << std::endl;
    }

};


int main() {

    Robot robot("JAKA");

    robot.move(0.5);

    robot.enable();

    robot.move(10.0);

    robot.stop();


    return 0;
}