#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
constexpr int limit=97655;
bool seen[limit+1];int remaining=limit;
U K[12]={1};
int cost[limit+1];
int main(){
 string s;ifstream input("states7.txt");int n=0;
 ofstream out("pure10_witnesses.txt");
 while(getline(input,s)){
  istringstream in(s);int l;in>>l;for(int i=0;i<l;i++)in>>K[i];
  for(int i=0;i<l;i++)if(K[i]<=limit&&!seen[K[i]]){seen[K[i]]=true;remaining--;out<<K[i]<<" "<<l<<" ";for(int z=0;z<l;z++)out<<K[z]<<" ";out<<"\n";}
  if(l!=8)continue;
  n++;
  auto add=[&](U v){
    if(!v||v>limit||seen[v])return;
    seen[v]=true;remaining--;out<<v<<" 10 ";for(int z=0;z<10;z++)out<<K[z]<<" ";out<<"\n";
  };
  // For upper bounds use a capped subset and allow repeats.
  auto end=[&](U y){
    if(y==0||y>1000000000)return;
    K[9]=y;add(y);
    for(int j=0;j<10;j++){
      U b=K[j];add(y+b);add(y>b?y-b:b-y);if(b<=limit&&y<=limit)add(b*y);
    }
  };
  auto step=[&](U x){
    if(x==0||x>1000000000)return;K[8]=x;
    for(int j=0;j<9;j++){
      U a=K[j];end(x+a);end(x>a?x-a:a-x);end(x*a);
    }
  };
  for(int i=0;i<8;i++)for(int j=i;j<8;j++){
    U a=K[i],b=K[j];step(a+b);step(b-a);step(a*b);
  }
  if(n%20000==0)cerr<<n<<" remain "<<remaining<<"\n";
 }
 cout<<"missing "<<remaining<<"\n";int c=0;for(int i=1;i<=limit;i++)if(!seen[i]&&c++<50)cout<<i<<" ";cout<<"\n";
}
