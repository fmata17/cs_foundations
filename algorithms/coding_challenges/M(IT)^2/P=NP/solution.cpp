#include <iostream>
#include <stack>
#include <string>
using namespace std;

int main()
{
    int T;
    cin >> T;
    for (int i = 0; i < T; i++)
    {
        string A;
        cin >> A;
        string B;
        cin >> B;
        // PNPN NPPN
        stack<char> AStack;
        stack<char> BStack;
        bool flag = true;
        for (int j = 0; j < A.length(); j++)
        {
            AStack.push(A[j]);
        }
        for (int j = 0; j < B.length(); j++)
        {
            BStack.push(B[j]);
        }
        while (!AStack.empty() && !BStack.empty())
        {
            cout << "A SIZE: " << AStack.size() << endl;
            cout << "B SIZE: " << BStack.size() << endl;
            if (AStack.top() == BStack.top())
            {
                AStack.pop();
                BStack.pop();
            }
            else if (AStack.top() == 'P' && BStack.top() == 'N')
            {
                AStack.pop();
                AStack.push('P');
                AStack.push('N');
            }
            else if (AStack.top() == 'N' && BStack.top() == 'P')
            {
                AStack.pop();
                if (AStack.top() == 'P')
                {
                    AStack.pop();
                    AStack.push('P');
                }
                else
                {
                    cout << "first No" << endl;
                    flag = false;
                    break;
                }
            }
        }
        if (AStack.empty() && BStack.empty())
        {
            cout << "Yes" << endl;
        }
        else if (flag)
        {
            // cout << AStack.size() << endl;
            // cout << BStack.size() << endl;
            // cout << BStack.top() << endl;
            cout << "second No" << endl;
        }
    }
}
