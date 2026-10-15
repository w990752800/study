#include <iostream>

#define MAX_AMMO 100
#define DEBUG

int main() {

#ifdef DEBUG
std::cout << "xxx" << std::endl;
#endif

    int result = MAX_AMMO - 10;
    std::cout << result << std::endl;

    return 0;
}