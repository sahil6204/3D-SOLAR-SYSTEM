#include <stdio.h>
int main(){
    int totalbill=0,billhighest;
    while(1){
        int rolln;
        printf("enter your roll number:");
        scanf("%d",&rolln);
        if(rolln>0){
            int d,bill=0;
            printf("Enter no of day of absent:");
            scanf("%d",&d);
            if(d>5){
                bill=30*120-10/100*(120*d);
            }
            else{
                bill=30*120;
            }
            totalbill+=bill;
            printf("roll number:%d \n",rolln);
            printf("you total payable bill is %d",bill);
        }
        else{
            break;
        } 
        printf("total mess bill is %d",totalbill);                
    }
}