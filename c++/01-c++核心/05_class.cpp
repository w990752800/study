#include <iostream>

class Robot {
private:
    int speed = 10;
public:
    void setSpeed(int value) {
        speed = value;
    }

    void print() {
        std::cout << speed << std::endl;
    }

};


int main() {
    Robot robot;

    robot.setSpeed(88);

    robot.print();

    return 0;
}