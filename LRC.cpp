#include <bits/stdc++.h>
using namespace std;

// Function to calculate LRC
void LRC(vector<string> data)
{
    int rows = data.size();
    int cols = data[0].size();

    string lrc = "";

    // Column-wise parity check
    for (int j = 0; j < cols; j++)
    {
        int count1 = 0;

        for (int i = 0; i < rows; i++)
            if (data[i][j] == '1')
                count1++;

        if (count1 % 2 == 0)
            lrc += '0';
        else
            lrc += '1';
    }

    cout << "Data Blocks: ";
    for (string row : data)
        cout << row << " ";

    cout << "(" << lrc << ") " << endl;
}

int main()
{
    int n;

    cout << "Enter number of data blocks: ";
    cin >> n;

    vector<string> data(n);

    cout << "Enter binary data blocks: ";
    for (int i = 0; i < n; i++)
        cin >> data[i];

    LRC(data);

    return 0;
}