#include<stdio.h>
#include<stdlib.h>
struct node{
    int data;
    struct node *left;
    struct node *right;
};
struct node *createnode();

int main(){
    struct node *root=NULL;
    root=createnode();
    return 0;
}
struct node *createnode(){
    int x;
    struct node *newnode;
    newnode=(struct node *)malloc(sizeof(struct node));
    printf("enter the data:");
    scanf("%d",&x);
    if(x==-1){
        return NULL;
    }
    newnode->data=x;
    printf("enter the left data %d\n",&x);
    newnode->left=createnode();
    printf("enter the right data %d\n",&x);
    newnode->right=createnode();
    return newnode;

}