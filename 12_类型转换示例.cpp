#include <iostream>

int main() {
    
    float weight = 10.99;

    std::cout << weight << std::endl;
    std::cout << static_cast<int>(weight) << std::endl;

    std::cout << (weight - (int)weight) * 10000 << std::endl;

    return 0;
}