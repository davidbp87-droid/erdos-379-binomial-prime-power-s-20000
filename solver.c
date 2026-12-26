
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){int N=argc>1?atoi(argv[1]):20000;
int *spf=calloc(N+1,sizeof(int));
for(int i=2;i<=N;i++){if(!spf[i]){spf[i]=i;if((long long)i*i<=N)for(long long j=1LL*i;j<=N;j+=i)if(!spf[j])spf[j]=i;}}
spf[1]=1;
static int fp[200001][6];static signed char fe[200001][6];static signed char fc[200001];
for(int m=2;m<=N;m++){int x=m,c=0;while(x>1){int p=spf[x],e=0;while(x%p==0){x/=p;e++;}fp[m][c]=p;fe[m][c]=e;c++;}fc[m]=c;}
int *expv=calloc(N+1,sizeof(int));int *touched=malloc((N+1)*sizeof(int));int *seen=calloc(N+1,sizeof(int));
printf("n,S,first_k,argmin_count_half\n");
for(int n=2;n<=N;n++){int tc=0;int freq[64]={0};freq[0]=1000000;int curmax=0;int best=99,firstk=0,cnt=0;
 for(int k=1;k<=n/2;k++){int a=n-k+1,b=k;
  for(int s=0;s<2;s++){int m=s?b:a;int sign=s?-1:1;
   for(int i=0;i<fc[m];i++){int p=fp[m][i];if(seen[p]!=n){seen[p]=n;touched[tc++]=p;}
    freq[expv[p]]--;expv[p]+=sign*fe[m][i];freq[expv[p]]++;if(expv[p]>curmax)curmax=expv[p];}}
  while(curmax>0&&freq[curmax]==0)curmax--;
  if(curmax<best){best=curmax;firstk=k;cnt=1;}else if(curmax==best)cnt++;}
 printf("%d,%d,%d,%d\n",n,best,firstk,cnt);
 for(int i=0;i<tc;i++)expv[touched[i]]=0;}
return 0;}
