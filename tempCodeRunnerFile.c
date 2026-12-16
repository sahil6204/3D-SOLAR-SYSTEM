#include <stdio.h>
int main() {
    int a1[3][3],a2[3][3],c;
    for(int i=0;i<3;i++){
        for(int j=0;j<3;j++){
            printf("Enter elements of 1st matrix of %d row and %d column:",i,j);
            scanf("%d",&a1[i][j]);
             printf("Enter elements of 2nd matrix of %d row and %d column:",i,j);
            scanf("%d",&a2[i][j]);
        }
        
    }
    printf("\n");
    printf("1.Addition \n");
    printf("2.Subtraction \n");
    printf("3.Multiplication \n");
    printf("4.Exit \n");
    printf("Enter the index number of operation to be done");
    scanf("%d",&c);
    if(c==1){
        for(int i=0;i<3;i++){
        for(int j=0;j<3;j++){
            printf("%d ",a1[i][j]+a2[i][j]);}
        printf("\n");}}
             if(c==2){
        for(int i=0;i<3;i++){
        for(int j=0;j<3;j++){
            printf("%d ",a1[i][j]-a2[i][j]);}
 printf("\n");}
    }
    if(c==3){
        int x;
        for(int i=0;i<3;i++){
        for(int j=0;j<3;j++){
            for(int k=0;k<3;k++){
                x=a1[i][k]+a2[k][j];}
                printf(" ");}
                printf("\n");}
            }
            if(c==4){
                printf("You exit from programme");
            if(c>4){
                printf("Invalid choice");
            }
        }
}
            

    
 