#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;
int main(){
    int x;cin>>x;
    while (x--)
    {
        int a; cin>>a;
        vector<int> b(a);
        for (int &i : b) cin>>i;
        reverse(b.begin(),b.end());
        for (int x : b) cout << x << " ";
        cout<<endl;
    }
    return 0;
}