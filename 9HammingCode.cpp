#include <bits/stdc++.h>
using namespace std;

string hamming(string data) {
    reverse(data.begin(), data.end());

    int m = data.size(), r = 0;
    while ((1 << r) < m + r + 1) r++;

    int n = m + r;
    vector<char> h(n + 1);
    int j = 0;

    for (int i = 1; i <= n; i++)
        h[i] = (i & (i - 1)) ? data[j++] : '0';

    for (int i = 0; i < r; i++) {
        int p = 1 << i, c = 0;

        for (int j = 1; j <= n; j++)
            if ((j & p) && h[j] == '1')
                c++;

        h[p] = (c % 2) + '0';
    }

    string ans = "";
    for (int i = n; i >= 1; i--)
        ans += h[i];

    return ans;
}

void check(string s) {
    reverse(s.begin(), s.end());

    int n = s.size(), error = 0;

    for (int i = 0; (1 << i) <= n; i++) {
        int p = 1 << i, c = 0;

        for (int j = 1; j <= n; j++)
            if ((j & p) && s[j - 1] == '1')
                c++;

        if (c % 2)
            error += p;
    }

    if (error == 0) {
        cout << "No error detected\n";
    } else {
        cout << "Error at bit: " << error << endl;

        s[error - 1] = (s[error - 1] == '0') ? '1' : '0';

        reverse(s.begin(), s.end());
        cout << "Corrected code: " << s << endl;
    }
}

int main() {
    string data, received;

    cout << "Enter data: ";
    cin >> data;

    string code = hamming(data);

    cout << "Hamming Code: " << code << endl;

    cout << "Enter received code: ";
    cin >> received;

    check(received);

    return 0;
}