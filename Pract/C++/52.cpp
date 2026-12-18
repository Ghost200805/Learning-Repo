#include <iostream>
#include <string>
using namespace std;

class Hotel {
    public:
        string* guests;

    Hotel(int rooms) {
        guests = new string[rooms];  // Get memory
        cout << "Rooms ready\n";
    }

    ~Hotel() { // Destructor is called to free the memory
        delete[] guests;
        cout << "Memory freed\n";
    }
};

int main() {
    Hotel myHotel(3);
    myHotel.guests[0] = "Liam";
    cout << "Guest: " << myHotel.guests[0] << "\n";
    return 0;
}
