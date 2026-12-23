// Independent exhaustive positive-integer value-set enumeration.
// For each bound (unbounded through 7 gates, or 100000) and operation set,
// retain all exact states through layer 7. No magnitude pruning in unbounded run.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using U=__uint128_t;
using State=std::vector<U>;
std::string dec(U n){if(!n)return "0";std::string s;while(n){s.push_back('0'+n%10);n/=10;}std::reverse(s.begin(),s.end());return s;}
struct Result {std::map<U,int> cost;std::array<size_t,8> frontier{},total{};};
Result sweep(bool division,U cap=0){
    std::set<State> states{{U(1)}};
    Result r;r.cost[1]=0;r.frontier[0]=1;r.total[0]=1;
    for(int d=1;d<=7;++d){
        std::set<State> next;
        for(auto const& K:states){
            // Full pair enumeration; duplicates in the arithmetic output set
            // are merged only after adding the result to the state.
            auto offer=[&](U v){
                if(!v||(cap&&v>cap)||std::binary_search(K.begin(),K.end(),v))return;
                State n=K;n.insert(std::lower_bound(n.begin(),n.end(),v),v);
                next.insert(n);r.cost.emplace(v,d);
            };
            for(auto a:K)for(auto b:K){
                offer(a+b);offer(a*b);
                if(a>b)offer(a-b);
                if(division&&a%b==0)offer(a/b);
            }
        }
        states=std::move(next);r.frontier[d]=states.size();r.total[d]=r.cost.size();
    }
    return r;
}
int main(){
 for(U cap:{U(100000),U(0)}){
    Result p=sweep(false,cap),q=sweep(true,cap);
    std::cout<<"CAP "<<(cap?dec(cap):"NONE")<<"\n";
    std::cout<<"d pure_states division_states pure_integers division_integers\n";
    for(int d=0;d<=7;d++)std::cout<<d<<" "<<p.frontier[d]<<" "<<q.frontier[d]<<" "<<p.total[d]<<" "<<q.total[d]<<"\n";
    size_t n=0;U first=0;
    for(auto [x,d]:q.cost){auto it=p.cost.find(x);if(it==p.cost.end()||it->second>d){
        std::cout<<"GAIN "<<dec(x)<<" "<<d<<" "<<(it==p.cost.end()?">7":std::to_string(it->second))<<"\n";
        assert(d==7);if(!first)first=x;++n;
    }}
    std::cout<<"GAIN_COUNT "<<n<<"\n";
    assert(first==311);
    for(U x=1;x<first;x++){assert(p.cost.count(x));assert(q.cost.at(x)==p.cost.at(x));}
    assert(!p.cost.count(311)&&q.cost.at(311)==7);
    std::cout<<"SMALLEST_GAIN "<<dec(first)<<"\n";
 }
}
