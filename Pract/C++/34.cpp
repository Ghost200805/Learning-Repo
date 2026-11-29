#include <iostream>
using namespace std;


void myFunction(); // Function declaration


int main() { // The main method
    myFunction();  // call the function
    return 0;
}


void myFunction() { // Function definition
    cout << "I just got executed!";
}
