#include <stdio.h>
int main(){
    int l,b,h,ld,bd,lw,bw,n;
    printf("Enter all dimesions in fit \n");
    printf("Enter length,width,height of room");
    scanf("%d %d %d ",&l,&b,&h);
    printf("\n");
    printf("Enter length and width of door");
    scanf("%d %d",&ld,&bd);
    printf("\n");
    printf("Enter length and width of door and number of door/windows");
    scanf("%d %d %d \n",&lw,&bw,&n);
    int Area=2*(l*b+b*h+h*l)-2*l*b-n*(ld*bd+lw*bw);
    printf("area to be painted is %d fit square",Area);
    int p=Area/120;
    int cost=p*450;
    printf("Amount of paint requires in litres is %d and total cost is %d",p,cost);
    return 0;}