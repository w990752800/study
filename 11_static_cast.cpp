#include <iostream>


int main() {
    float target_x;
    int32_t spirt_x;
    uint32_t play_x;

    target_x = -123.345f;
    spirt_x = target_x;
    play_x = spirt_x;

    std::cout << target_x << std::endl;
    std::cout << spirt_x << std::endl;
    std::cout << static_cast<int32_t>(play_x) << std::endl;



    return 0;
}