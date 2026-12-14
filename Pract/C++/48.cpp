#include <iostream>
using namespace std;

class Car {
    public:
        int speed = 0;  // Attribute

    void accelerate(int amount) {  // Method with a parameter
        speed += amount;
    }
};

int main() {
    Car myCar;
    myCar.accelerate(50);
    myCar.accelerate(30);
    cout << myCar.speed;  // 80
    return 0;
}
