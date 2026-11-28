// const

#include <iostream>

void print(const int& value) {
    std::cout << value << std::endl;
}


int main() {
    const int maxSpeed = 100;
    int speed = 50;
    print(speed);

    // maxSpeed = 10;
    
    return 0;
}