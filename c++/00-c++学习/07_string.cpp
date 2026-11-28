#include <iostream>
#include <string>

int main() {
    std::string name = "wnf";
    std::string type = "xxx";

    std::cout << name + " " + type << std::endl;

    std::cout << name.size() << std::endl;

    std::cout << name.substr(0, 1) << std::endl;

    std::cout << name << std::endl;

    return 0;
}