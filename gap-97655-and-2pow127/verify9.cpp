#include <bits/stdc++.h>
using namespace std;using U=__uint128_t;
int main(int argc,char**argv){
 bool div=argc>1;set<unsigned> targets={74587,82571,91639,94343,94409,96587};
 if(!div)targets={97655};
 string s;unsigned n=0;U K[9];
 while(getline(cin,s)){
  istringstream in(s);int l;in>>l;if(l!=8)continue;n++;
  for(int j=0;j<8;j++){string t;in>>t;K[j]=0;for(char c:t)K[j]=K[j]*10+c-48;}
  auto offer=[&](U v){
   if(v<=97655&&targets.count((unsigned)v)){cout<<"hit "<<(unsigned)v<<" via "<<s<<" with "<<(uint64_t)K[8]<<endl;targets.erase((unsigned)v);}
  };
  auto expand=[&](U x){
   if(!x)return;K[8]=x;offer(x);
   for(int j=0;j<9;j++){
     U a=K[j];offer(x+a);offer(x>a?x-a:a-x);if(x<=97655&&a<=97655)offer(x*a);
     if(div){U y=max(x,a),z=min(x,a);if(y%z==0)offer(y/z);}
   }
  };
  for(int i=0;i<8;i++)for(int j=i;j<8;j++){
   U a=K[i],b=K[j];expand(a+b);expand(b-a);if(a!=(U(1)<<64)||b!=(U(1)<<64))expand(a*b);if(div&&b%a==0)expand(b/a);
  }
 }
 cout<<"states "<<n<<" remaining ";for(auto x:targets)cout<<x<<" ";cout<<endl;
}
