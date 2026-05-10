#include <bits/stdc++.h>
using namespace std;

bool valid(string s) {
    for (char c : s)
        if (c != '0' && c != '1') return false;
    return true;
}

int main() {
    string data, received;

    cout << "Enter binary data: ";
    cin >> data;

    if (!valid(data)) {
        cout << "Invalid input! Enter only 0 and 1.\n";
        return 0;
    }

    int count1 = count(data.begin(), data.end(), '1');
    char parity = (count1 % 2 == 0) ? '0' : '1';
    string codeword = data + parity;

    cout << "\nSender Side\n";
    cout << "Data: " << data << endl;
    cout << "Number of 1s: " << count1 << endl;
    cout << "Parity bit: " << parity << endl;
    cout << "Codeword: " << codeword << endl;

    cout << "\nEnter received codeword: ";
    cin >> received;

    if (!valid(received)) {
        cout << "Invalid received codeword!\n";
        return 0;
    }

    int rcount = count(received.begin(), received.end(), '1');

    cout << "\nReceiver Side\n";
    cout << "Received codeword: " << received << endl;
    cout << "Number of 1s: " << rcount << endl;

    if (rcount % 2 == 0)
        cout << "Accepted by receiver: No error detected\n";
    else
        cout << "Rejected by receiver: Error detected\n";

    return 0;
}