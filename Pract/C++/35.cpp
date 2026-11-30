#include <iostream>
#include <string>
using namespace std;

// Taking parameters in functions

void myFunction(string fname = "Robert") {
    cout << fname << " Ronaldo\n";
}

int main() {
    myFunction("Liam");
    myFunction("Jenny");
    myFunction("Anja");
    myFunction(); // Default parameter is used over here
    return 0;
}
