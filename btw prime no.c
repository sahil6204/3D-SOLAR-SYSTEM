#include <stdio.h>
int main(){
    int m,n;
    printf("Enter two numbers: ");
    scanf("%d%d",&m,&n);
    for(int i=m; i<n; i++){
        int factor=0;
        for(int j=2; j<i; j++){
            if(i%j==0){
                factor++;
                break;
            }
        }
        if(factor==0) printf("%d ",i);
    }
}