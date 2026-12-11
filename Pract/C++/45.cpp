#include <iostream>
using namespace std;

// Lambda with parameters

int main() {
    auto add = [](int a, int b) {
        return a + b;
    };

    cout << add(3, 4);
    return 0;
}
