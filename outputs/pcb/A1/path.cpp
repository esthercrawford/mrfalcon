#include <queue>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
extern "C" int solve(int W,int H,unsigned char* occ,unsigned char* no,int s,int t,int*out){
 int N=W*H;
 vector<int>d(2*N,1e9),pr(2*N,-1);
 priority_queue<pair<int,int>>q;
 for(int a:{s,s+N})if(!occ[a])d[a]=0,q.push({0,a});
 while(!q.empty()){
 int u=q.top().second;q.pop();
 if(u%N==t){int n=0;while(u>=0){out[n++]=u;u=pr[u];}return n;}
 int x=u%W,y=(u%N)/W;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
 bool v=!i&&!j;
 if(v&&no[u%N])continue;
 int a=v?(u<N?u+N:u-N):u+i+j*W;
 if(a<0||a>=2*N||occ[a])continue;
 int cost=d[u]+(v?420:((i*j?14:10)+(pr[u]>=0&&u-pr[u]!=a-u?28:0)));
 if(cost>=d[a])continue;
 pr[a]=u;d[a]=cost;
 int dx=abs(x+i-t%W),dy=abs(y+j-t/W);q.push({-cost-10*max(dx,dy)-4*min(dx,dy),a});
 }}
 return 0;
}
