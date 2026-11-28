#include <iostream>

enum class asset_type1 { a, b, c };
enum class asset_type2 { d, e, f };

int main() {

    asset_type2 abc;

    abc = asset_type2::f;

    std::cout << (int) abc << std::endl;

    return 0;
}