#include <iostream>
using namespace std;

int x = 5; // Global variable

void myFunction() {
    int x = 22; // Local variable with same name as global one..
  
    cout << x << "\n";  // Refers to the local variable x
}

int main() {
    myFunction();
  
    cout << x;  // Refers to the global variable x
    return 0;
}
