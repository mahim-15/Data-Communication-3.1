#include <bits/stdc++.h>
using namespace std;

int main()
{
    string data, gen;

    cout << "Enter data: ";
    cin >> data;

    cout << "Enter generator: ";
    cin >> gen;

    string temp = data + string(gen.size() - 1, '0');

    for (int i = 0; i <= temp.size() - gen.size(); i++)
    {
        if (temp[i] == '1')
        {
            for (int j = 0; j < gen.size(); j++)
            {
                temp[i + j] = (temp[i + j] == gen[j]) ? '0' : '1';
            }
        }
    }

    string crc = temp.substr(temp.size() - gen.size() + 1);
    string codeword = data + crc;

    cout << "CRC: " << crc << endl;
    cout << "Codeword: " << codeword << endl;

    return 0;
}